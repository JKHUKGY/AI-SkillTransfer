# 需求调研 (Requirements Specification)

> 来源：`需求文档.md`。本文件将其拆解为可验证的工程需求，作为后续方案设计与实现的依据。

## 1. 背景与目标

把一个 **Claude Skill** 转换成等价的 **OpenAI Codex Skill**，并提供一个**独立**的检测器来验证转换是否成功（功能是否等价）。整体按工程流程推进：需求调研 → 方案调研 → 方案比较 → 实现 → 文档。

关键发现（详见 [concepts-comparison.md](concepts-comparison.md)）：Claude 与 Codex 的 Skill **都遵循同一个 `agentskills.io` 开放标准**，因此转换是"高保真"的——核心是 frontmatter 映射、文件重定位、以及处理两边各自的私有扩展与提示词语法，而非从零重写。

## 2. 干系人与使用方式

- **用户（你）**：编写 / 拥有 Claude Skill，希望在 Codex 中复用；会**自行调用检测器**来验收转换结果。
- **转换器**：由用户调用，输入 Claude Skill 目录，输出 Codex Skill 目录 + 转换报告。
- **检测器**：由用户**独立**调用，输入"原 Skill + 转换后 Skill"，输出功能等价性判定（PASS/FAIL）+ 报告。**不得与转换器耦合**。

## 3. 功能需求

### FR-1 转换器 (Converter)
- FR-1.1 输入一个 Claude Skill（`SKILL.md` + 可选 `scripts/ references/ assets/`），输出一个 Codex Skill 目录。
- FR-1.2 保留必需 frontmatter（`name`、`description`）；映射或剥离 Claude 私有扩展字段（`when_to_use`、`argument-hint`、`arguments`、`disable-model-invocation`、`user-invocable`、`model`、`effort`、`context`、`agent`、`hooks`、`paths`、`shell`）。
- FR-1.3 处理 Claude 私有提示词语法：动态注入 `` !`cmd` `` / ```` ```! ````、参数占位符 `$ARGUMENTS`/`$N`/`$name`、环境变量 `${CLAUDE_*}`。
- FR-1.4 生成 Codex 私有产物 `agents/openai.yaml`（如 `policy.allow_implicit_invocation`、UI 元数据、MCP 依赖）。
- FR-1.5 处理 **sub-agent** 问题：当 Skill 使用 `context: fork` + `agent`，或引用了 `.claude/agents/*.md` 自定义子代理时，转换为 Codex 子代理（`.codex/agents/*.toml`）或给出明确处理建议。
- FR-1.6 采用 **LLM 辅助重写**为主（用模型理解原意图并按 Codex 习惯重写），需要 `OPENAI_API_KEY`。
- FR-1.7 输出一份**转换报告**，列出：映射了什么、剥离了什么、需要人工关注的告警项。
- FR-1.8 提供 `--offline`/`--dry-run` 模式：仅做确定性骨架转换（解析、字段映射、文件重定位、报告），不调用 LLM，便于离线测试。

### FR-2 检测器 (Detector)
- FR-2.1 输入"原 Claude Skill 目录 + 转换后 Codex Skill 目录"。
- FR-2.2 **行为对比**：对同一组测试 prompt，分别用 Anthropic 模型执行原 Skill、用 OpenAI 模型执行转换后 Skill，捕获各自输出。
- FR-2.3 判定输出是否"生成相近内容 + 主要功能未变"：用 LLM-as-judge 给出语义相似度与功能保真度评分（可叠加 embedding 余弦相似度作为辅助信号）。
- FR-2.4 支持用户提供测试 prompt（YAML），也支持基于 `description` 自动生成测试 prompt。
- FR-2.5 输出 PASS/FAIL（基于阈值）+ JSON + Markdown 报告。
- FR-2.6 **独立性（硬性约束）**：检测器是独立包，**不得 import 转换器**、不得包含转换逻辑；拥有自己的最小 Skill 加载器。需要 `ANTHROPIC_API_KEY` + `OPENAI_API_KEY`。

### FR-3 文档
- FR-3.1 方法论介绍文档：方法、为什么这么做、转换原理、检测原理、使用方式。
- FR-3.2 研究产物：需求调研、概念对比、方案比较。

## 4. 非功能需求
- NFR-1 确定性部分（解析/映射/文件重定位/报告渲染/评分聚合）必须可离线单测，不依赖网络。
- NFR-2 LLM 边界清晰隔离（client 层），便于替换 provider / 模型、便于 mock 测试。
- NFR-3 转换器与检测器零交叉依赖（满足 FR-2.6）。
- NFR-4 失败可诊断：报告需指出具体差异点与告警，而非仅给分数。

## 5. 约束与边界（不做什么）
- 不在本环境真实跑收费 API（无 key、无网络）；端到端的真实模型调用由用户自行执行。本仓库保证：代码正确、结构清晰、确定性部分有测试、文档完备。
- 检测器对"运行 Skill"的还原是**近似**：通过把 Skill 指令注入到 system/instructions 中并跑一个代表性任务 prompt 来模拟调用，无法 100% 复刻 Claude Code / Codex 运行时（工具、文件系统、子代理编排）。这对"内容是否相近、主要功能是否保留"是足够的工程近似。

## 6. 验收标准
- AC-1 转换器能把示例 Claude Skill 转成结构合法的 Codex Skill（`--offline` 下可复现），并产出报告。
- AC-2 sub-agent 场景能被识别并给出 Codex 子代理产物或告警。
- AC-3 检测器能独立运行（不 import 转换器），产出 PASS/FAIL + 报告；确定性部分（场景加载、评分聚合、报告渲染）有通过的单测。
- AC-4 方法论文档解释清楚"为什么行为对比 + LLM 辅助重写"的取舍。
