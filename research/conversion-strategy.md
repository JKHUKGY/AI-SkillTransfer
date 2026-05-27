# 方案调研与比较：转换策略 & 检测策略

> 在 [concepts-comparison.md](concepts-comparison.md) 的事实基础上，调研可行方案、比较取舍，给出选定方案与理由。

---

## A. 转换器方案

### A.1 候选方案

| 方案 | 描述 | 优点 | 缺点 |
|---|---|---|---|
| **R 纯规则映射** | 完全用确定性代码做 frontmatter 映射、文件重定位、语法替换 | 确定、可复现、零 API 成本、易测 | 无法"理解"语义；`` !`cmd` `` 动态注入、参数→自然语言这类需要意译的场景只能机械替换或留 TODO，质量差 |
| **L 纯 LLM 重写** | 把整个 SKILL.md 丢给模型按 Codex 习惯重写 | 灵活、能意译私有语法、产出地道 | 非确定、可能漂移/丢字段、可能改坏稳定的工作流、成本高、难测 |
| **H 混合（规则骨架 + LLM 重写正文）** | 确定性代码负责解析/字段映射/文件重定位/生成 `openai.yaml`/子代理；LLM 只负责正文中"需意译"的部分 | 兼顾确定性与灵活性；私有语法由 LLM 意译，结构由规则保证不丢字段 | 实现更复杂；仍需 API |

### A.2 选定：**H（混合），以 LLM 辅助重写为主**

理由：
- 用户明确选择"LLM 辅助重写为主"。
- 但若**纯** LLM，会丢失结构保证（必需字段、目录布局、子代理产物）。所以采用 H：**确定性代码托底结构，LLM 负责正文意译**，二者职责清晰。
- 因为两边遵循同一开放标准，"骨架"高度可确定化，把 LLM 的不确定性收敛到真正需要它的地方（§5 私有语法），既地道又可控。

### A.3 选定方案的流水线

```
Claude Skill 目录
  │
  ├─[1] 解析 (确定性)
  │     parse SKILL.md → frontmatter dict + body；枚举 scripts/references/assets；
  │     检测私有字段、私有语法、context:fork/agent、引用的 .claude/agents/*.md
  │
  ├─[2] frontmatter 映射 (确定性)
  │     name 透传(校验)；when_to_use 合并进 description；
  │     disable-model-invocation → openai.yaml policy；其余私有字段 → metadata/告警
  │
  ├─[3] 正文重写 (LLM 为主，可 --offline 跳过)
  │     输入: 原正文 + 转换规则说明(§5) + 私有语法清单
  │     输出: Codex 习惯的正文 —— !`cmd` 意译为显式执行指令或脚本调用；
  │            $ARGUMENTS/$name 改为"接受如下输入"的自然语言；移除 ${CLAUDE_*}
  │     约束: 不改变工作流步骤与意图；保留 references/scripts 的相对路径引用
  │
  ├─[4] sub-agent 处理 (确定性 + 可选 LLM)
  │     context:fork+内置agent → 普通 skill + 顶部说明 + 报告告警
  │     context:fork+自定义agent / --convert-agents → 生成 .codex/agents/<x>.toml
  │
  ├─[5] 生成 Codex 产物 (确定性)
  │     写 .agents/skills/<name>/SKILL.md (+ 重定位 scripts/references/assets)
  │     写 agents/openai.yaml (policy / interface / dependencies.tools<-MCP)
  │     写 .codex/agents/*.toml (若有)
  │
  └─[6] 转换报告 (确定性)
        mapped[] / stripped[] / warnings[] / subagents[]，JSON + Markdown
```

### A.4 模型与 provider
- 默认 provider = **OpenAI**（目标是 Codex/OpenAI 生态），模型可配（如 `gpt-5.x`）。
- LLM 调用集中在 `converter/llm.py` 一个边界；`--offline` 跳过 [3]（其余步骤仍完整执行，便于离线复现与测试）。

### A.5 sub-agent 处理决策表（对应需求里点名的难点）

| 输入情形 | 处理 |
|---|---|
| Skill 无 `context: fork` | 普通转换，无子代理产物 |
| `context: fork` + `Explore` | 普通 Codex skill；正文顶部加"如需隔离请让 Codex spawn `explorer` 执行本 skill"；报告告警 |
| `context: fork` + `general-purpose` | 同上，建议 `worker`/`default` |
| `context: fork` + 自定义 `agent: X`（存在 `.claude/agents/X.md`） | 转 `.codex/agents/X.toml`（正文→`developer_instructions`，model/effort/tools 按映射），skill 正文加引用说明 |
| 仓库内其它 `.claude/agents/*.md`（`--convert-agents`） | 批量转 TOML + 报告告警权限语义差异 |

模型名映射（Claude→Codex，可在配置覆盖）：`opus→gpt-5.x(high)`、`sonnet→gpt-5.x`、`haiku→gpt-5.x-mini`、`inherit→省略(继承)`；effort `low/medium/high/xhigh/max → model_reasoning_effort low/medium/high`。

---

## B. 检测器方案（独立模块）

### B.1 候选方案

| 方案 | 描述 | 优点 | 缺点 |
|---|---|---|---|
| **静态/语义对比** | 比对两个 SKILL.md 的字段/结构/正文相似度 | 离线、确定、零运行成本 | 只看"文本像不像"，不验证"跑起来是否等价"；对 LLM 重写后的合法改写会误判为"不同" |
| **行为对比（选定）** | 同一组 prompt 分别跑两边模型，比对输出 | 直接验证"功能/内容是否等价"，正对需求"是否生成相近内容、主要功能未变" | 需双方 API key、有成本、非确定（需多次/阈值/judge 稳定化） |

### B.2 选定：**行为对比**（用户选择）

需求原文是"检测转换前后是否**生成了相近的内容**，并且**主要功能没有改变**"——这本质是**行为/输出**层面的问题，静态文本相似度无法回答（LLM 重写后文本必然不同但功能可等价）。故选行为对比。

### B.3 检测流水线

```
原 Claude Skill 目录 + 转换后 Codex Skill 目录
  │
  ├─[1] 加载两个 skill (检测器自带的最小 loader，不依赖转换器)
  │
  ├─[2] 获取测试场景
  │     用户提供 tests.yaml(若有) 或 由 description 自动生成 N 个代表性任务 prompt
  │
  ├─[3] 双跑 (行为)
  │     对每个场景:
  │       runner_anthropic: 把"原 skill 正文"作为指令注入 system，跑 Claude → 输出A
  │       runner_openai:    把"转换后 skill 正文"作为指令注入 system，跑 OpenAI → 输出B
  │
  ├─[4] 等价性判定
  │     judge (LLM-as-judge): 对 (任务, A, B) 打分 ——
  │        content_similarity (内容相近度 0-1)
  │        function_preserved (主要功能保留 0-1, 含"是否执行了相同步骤/产出相同类型结果")
  │     可选 embedding 余弦相似度作为辅助/交叉验证信号
  │
  └─[5] 聚合 + 报告
        per-scenario 分数 → 加权聚合 → 与阈值比较 → PASS/FAIL
        JSON + Markdown：逐场景对比、低分项高亮、差异说明
```

### B.4 关键设计：为什么这样"跑 skill"是有效近似
- 真实 Claude Code / Codex 运行时包含工具、文件系统、子代理编排，检测器无法完全复刻。
- 但 Skill 的本质是"注入到上下文中的指令/工作流知识"。把 SKILL.md 正文注入 system prompt + 给一个代表性任务 prompt，能复现 Skill 对模型**行为的塑形**，足以判断"内容是否相近、主要功能是否保留"。
- 为降低非确定性：每场景可多次采样取中位、judge 用低温度、阈值可配、报告保留原始输出便于人工复核。

### B.5 独立性（硬性约束的落地）
- `detector/` 是独立 Python 包，**零 import `converter/`**。
- 自带最小 skill loader（`detector/skill_loader.py`），不复用转换器的解析器。
- 自带 CLI；自带依赖说明。CI/测试中用 `--mock` 注入假 runner/judge，离线验证场景加载、聚合、报告渲染。

---

## C. 风险与缓解

| 风险 | 缓解 |
|---|---|
| LLM 重写漂移、丢步骤 | 规则托底结构；重写 prompt 强约束"保持步骤与意图"；转换报告 + 检测器双重把关 |
| 检测非确定导致 PASS/FAIL 抖动 | 多次采样 + 阈值 + 低温度 judge + 保留原始输出供复核 |
| sub-agent 静默丢失 | 决策表强制分类处理 + 报告必含 `subagents[]`/`warnings[]` |
| 本环境无 key/无网 | 确定性部分离线可跑可测；LLM 部分由用户用自己的 key 执行；提供 `--offline`/`--mock` |
| provider/模型演进（模型名变化） | 模型映射、模型名、provider 全部可配置，不硬编码业务 |
