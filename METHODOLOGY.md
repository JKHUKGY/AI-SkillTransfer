# 方法论：Claude Skill → Codex Skill 的转换与验证

本文介绍这套工具背后的**方法论**与**取舍理由**：我们解决的是什么问题、为什么这样设计转换器与检测器、以及它的边界在哪里。实现细节见各模块代码，事实依据见 `docs/` 与 `research/`。

---

## 1. 问题

一个团队在 Claude Code 里写了不少 **Skill**（可复用的工作流：审查 PR、生成提交信息、迁移组件……）。现在想在 **OpenAI Codex** 里复用同样的能力。手工搬运既慢又容易出错——两个平台的字段、提示词语法、子代理机制都不同。我们要：

1. **转换器**：把一个 Claude Skill 自动转成等价的 Codex Skill。
2. **检测器**：独立验证"转换后是否还干同一件事"。

## 2. 关键洞察：先调研，再动手

按工程流程，我们先把两边官方文档全部抓下来（`docs/claude/`、`docs/codex/`）逐一研读，得到一个**决定性的发现**：

> **Claude Skill 与 Codex Skill 都实现同一个 [`agentskills.io`](https://agentskills.io/specification) 开放标准。**

一个 Skill 就是一个目录，入口 `SKILL.md`（YAML frontmatter `name`+`description` + Markdown 正文），可选 `scripts/ references/ assets/`。这把问题从"跨平台重写"降级为"**高保真映射**"：

- **可移植的**：工作流知识本身、`name`/`description`、目录结构、渐进式披露模型。
- **需要处理的**：① 安装路径（`.claude/skills/` → `.agents/skills/`）；② Claude 私有 frontmatter 扩展；③ Claude 私有提示词语法（`` !`cmd` `` 动态注入、`$ARGUMENTS`/`$N`/`$name`、`${CLAUDE_*}`）；④ 工具/权限语义；⑤ **子代理**（两边不同构）。

完整对比见 [`research/concepts-comparison.md`](research/concepts-comparison.md)。

## 3. 转换器方法论：规则托底 + LLM 意译

我们比较了三种路线（详见 [`research/conversion-strategy.md`](research/conversion-strategy.md)）：纯规则、纯 LLM、混合。**选定混合，以 LLM 辅助重写为主**：

| 职责 | 谁来做 | 为什么 |
|---|---|---|
| 解析、frontmatter 映射、文件重定位、生成 `openai.yaml`/子代理 TOML、报告 | **确定性代码** | 结构正确性不能赌在模型上：必需字段、目录、产物必须 100% 可复现、可单测 |
| 正文里"需要意译"的部分（把 `` !`cmd` `` 改成显式执行指令、把 `$ARGUMENTS` 改成自然语言输入说明、去掉 `${CLAUDE_*}`） | **LLM** | 这些是语义改写，规则只能机械替换、质量差；模型能在"保持步骤与意图不变"的约束下产出地道的 Codex 正文 |

**为什么不是纯 LLM？** 纯 LLM 会漂移、丢字段、改坏稳定工作流，且难测。我们把 LLM 的不确定性**收敛到真正需要它的地方**，其余用代码托底。

**为什么不是纯规则？** 纯规则无法意译动态注入这类语义结构，只能留 TODO，产出不可用。

转换器永远输出一份**转换报告**（`CONVERSION_REPORT.md` + JSON），列出映射了什么、剥离了什么、哪些需要人工关注——**绝不静默丢东西**。

### 3.1 子代理：被点名的难点

两边子代理不同构（Claude 是 `.claude/agents/*.md` Markdown+frontmatter；Codex 是 `.codex/agents/*.toml`，字段也不同），且 Claude 的 `context: fork` 让 Skill 自动跑在子代理里——Codex 没有这个机制。我们的处理（决策表见策略文档 §A.5）：

- `context: fork` + 内置 agent（Explore/Plan/general-purpose）→ 转成普通 Codex Skill，并在正文顶部加一段**转换说明**："本工作流在 Claude 中隔离运行；在 Codex 中如需隔离/并行，请显式让 Codex spawn 一个 `explorer`/`worker` 子代理执行本 skill。"
- `context: fork` + 自定义 agent → 把对应的 `.claude/agents/<x>.md` 转成 `.codex/agents/<x>.toml`（正文→`developer_instructions`，模型/effort/权限按映射表，权限差异在报告告警）。
- `--convert-agents` 可批量转换仓库内所有 `.claude/agents/*.md`。

核心原则：**子代理永远显式分类处理 + 报告告警，不静默丢失。**

## 4. 检测器方法论：行为对比，而非文本对比

需求是检测"转换前后是否**生成相近内容**、**主要功能未变**"。我们对比了两条路线：

- **静态/语义文本对比**：比 SKILL.md 文本像不像。问题：LLM 重写后文本**必然不同**，但功能可能完全等价——静态对比会大量误判。
- **行为对比（选定）**：对**同一组任务 prompt**，分别用真实模型执行两个 Skill，比较**输出**。这才是"是否还干同一件事"的直接证据。

检测流程：
1. 用检测器**自带的**最小加载器读入两个 Skill（不依赖转换器）。
2. 取测试场景：用户提供的 `tests.yaml`，或由 `description` 自动生成。
3. **双跑**：原 Skill 注入 system → 跑 Anthropic（Claude）；转换后 Skill 注入 system → 跑 OpenAI（Codex 模型）。
4. **LLM-as-judge** 对每个场景给两个分数：`content_similarity`（内容相近度）与 `function_preserved`（主要功能是否保留，权重更高），可叠加 embedding 余弦相似度做交叉验证。
5. 聚合 → 与阈值比较 → **PASS/FAIL** + 逐场景报告（含原始输出，便于人工复核）。

**为什么"注入 system 跑一个 prompt"是有效近似？** Skill 的本质就是"激活后注入上下文的指令/工作流知识"。把正文注入 system + 给代表性任务，就复现了 Skill 对模型行为的塑形，足以判断内容与主要功能是否保留。它**不**复刻完整运行时（工具、文件系统、子代理编排）——这是有意的工程近似（见 §6 局限）。

### 4.1 为什么检测器必须独立

需求明确："检测器不要和前面的方法放在一块，不要包含相关的内容，我会自己调用去检测。" 这不仅是组织上的洁癖，而是**方法论上的必要**：

> 验证者若依赖被验证者，就不再是独立证据。

如果检测器复用转换器的解析/映射代码，那么"转换器的 bug"和"检测器看待 Skill 的方式"会**共享同一套假设**，可能一起出错却互相掩盖。所以 `detector/` 是独立包、**零 import `converter/`**、自带最小加载器。代码层面用 `grep` 即可证伪这条约束。

## 5. 整体取舍小结

| 决策 | 选择 | 一句话理由 |
|---|---|---|
| 先调研后实现 | 是 | 调研发现"同一开放标准"，直接改变了整个方案 |
| 转换策略 | 规则托底 + LLM 意译 | 结构靠代码保正确，语义靠模型保地道 |
| 子代理 | 显式分类 + 报告告警 | 不同构、不能静默丢 |
| 检测策略 | 行为对比 | 文本对比对 LLM 重写会误判 |
| 检测独立性 | 零耦合 | 独立验证才有证据力 |
| 离线可用性 | `--offline` / `--mock` | 确定性部分可离线复现、可单测、不烧钱 |

## 6. 局限与诚实声明

- 检测器对"运行 Skill"是**近似**：不复刻完整 Claude Code / Codex 运行时（工具执行、文件系统、子代理编排）。它回答的是"内容与主要功能是否保留"，不是"逐字节一致"。
- 行为对比有**非确定性**：缓解手段是低温度 judge、可配阈值、保留原始输出供人工复核（必要时多次采样）。
- LLM 重写可能漂移：用规则托底结构 + 强约束 prompt + 转换报告 + 检测器**双重把关**。
- 模型名会演进：模型映射、模型名、provider 全部可配置，不硬编码。
- 本仓库未在 CI 真跑收费 API（无 key/无网）；端到端真实模型调用由用户用自己的 key 执行。确定性部分（解析/映射/聚合/报告）已离线单测通过。

## 7. 怎么用

见 [`README.md`](README.md) 的快速开始。一句话：

```bash
# 转换（地道重写，需 OPENAI_API_KEY）
python -m converter convert <claude_skill_dir> out/ --convert-agents
# 或离线骨架转换（不调模型）
python -m converter convert <claude_skill_dir> out/ --offline

# 独立验证（需 ANTHROPIC_API_KEY + OPENAI_API_KEY）
python -m detector check <claude_skill_dir> out/.agents/skills/<name> --prompts tests.yaml
# 或离线连通性自检
python -m detector check <claude_skill_dir> out/.agents/skills/<name> --mock
```
