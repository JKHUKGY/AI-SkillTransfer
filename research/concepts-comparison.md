# 概念对比：Claude Skill vs Codex Skill

> 依据 `docs/claude/` 与 `docs/codex/` 下载的官方文档（抓取于 2026-05-27）。本文是转换器与检测器设计的事实基础。

## 0. 一句话结论

**两个平台的 Skill 都实现同一个 [`agentskills.io`](https://agentskills.io/specification) 开放标准**：一个 Skill 就是一个目录，入口是 `SKILL.md`（YAML frontmatter + Markdown 正文），可选携带 `scripts/`、`references/`、`assets/`。因此 Claude→Codex 转换是**高保真**的：核心工作是 *frontmatter 映射 + 文件重定位 + 处理两边私有扩展/语法*，而不是重写工作流本身。

## 1. 共同的开放标准（可移植的部分）

| 维度 | 标准内容（两边一致） |
|---|---|
| 目录结构 | `skill-name/SKILL.md` (+ 可选 `scripts/ references/ assets/`) |
| 入口文件 | `SKILL.md` = YAML frontmatter + Markdown 正文 |
| 必需字段 | `name`（≤64 字符，小写字母/数字/连字符，不以连字符开头结尾，须与目录名一致）、`description`（≤1024 字符，说明"做什么 + 何时用"） |
| 标准可选字段 | `license`、`compatibility`（≤500）、`metadata`（string→string）、`allowed-tools`（空格分隔，实验性） |
| 渐进式披露 | L1 名称+描述（~100 tokens，启动即加载）→ L2 SKILL.md 正文（建议 <5k tokens，激活时加载）→ L3 `scripts/references/assets`（按需加载/执行） |
| 文件引用 | 相对路径，建议只引用一层深 |
| 正文 | 自由 Markdown，建议 <500 行 |

> 含义：Skill 的"工作流知识"本身天然可移植。两边都用相同的 `name`/`description`，所以最重要的触发元数据无需改写。

## 2. 存放位置（关键差异之一）

| 范围 | Claude | Codex |
|---|---|---|
| 个人 | `~/.claude/skills/<name>/` | `~/.agents/skills/<name>/` |
| 项目/仓库 | `.claude/skills/<name>/`（含父目录、嵌套 monorepo 发现） | `.agents/skills/`（`$CWD`、`$CWD/..`、`$REPO_ROOT`） |
| 组织/管理 | 企业 managed settings | `/etc/codex/skills`（admin）、bundled（system） |
| 插件 | `<plugin>/skills/<name>/`，命名空间 `plugin:skill` | 打包为 **plugin** 分发（含多 skill + MCP） |

→ 转换器需把目标输出落到 `.agents/skills/<name>/`（或让用户选 user/repo 范围）。**SKILL.md 与目录格式不变，只是父目录变了。**

## 3. 调用方式

| | Claude | Codex |
|---|---|---|
| 显式 | `/skill-name` | `/skills` 或 `$skill-name` 提及 |
| 隐式（模型自动选） | 基于 `description` 自动触发 | 基于 `description` 自动匹配 |
| 关闭隐式 | frontmatter `disable-model-invocation: true` | `agents/openai.yaml` 中 `policy.allow_implicit_invocation: false` |
| 描述预算 | 列表中 desc+when_to_use 截断到 1536 字符（约 1% 上下文） | 名称+描述总量上限 ~8000 字符（约 2% 上下文） |

## 4. Claude 私有 frontmatter 扩展（转换时必须处理）

标准只定义 `name/description/license/compatibility/metadata/allowed-tools`。Claude Code 在此之上扩展了以下字段——它们**不会被 Codex 理解**，是转换器的主要工作面：

| Claude 字段 | 作用 | Codex 转换策略 |
|---|---|---|
| `when_to_use` | 触发提示，追加到 description | **合并进 `description`** |
| `argument-hint` | 自动补全提示 | 标准无对应 → 移入 `metadata` 或正文说明，告警 |
| `arguments` | 命名位置参数（供 `$name` 替换） | 改为正文中显式说明输入；Codex 无同名机制 → 告警 |
| `disable-model-invocation: true` | 仅用户可调用 | → `openai.yaml: policy.allow_implicit_invocation: false` |
| `user-invocable: false` | 仅模型可调用（背景知识） | 标准无直接对应 → `metadata`/正文说明，告警 |
| `model` | 该 skill 期间切换模型 | Skill 层无对应；可写入 `openai.yaml` 注释/或转为子代理 `model` |
| `effort` | 推理强度覆盖 | 对应子代理 `model_reasoning_effort`；Skill 层无直接对应 → 告警 |
| `context: fork` | 在 fork 出的子代理上下文运行 | **触发 sub-agent 转换**（见 §7） |
| `agent` | `context: fork` 时用哪种子代理 | **触发 sub-agent 转换**（见 §7） |
| `hooks` | 该 skill 生命周期 hooks | Codex 用 `config.toml`/不同机制 → 剥离 + 告警 |
| `paths` | glob 限定何时激活 | 标准无对应 → `metadata`/正文说明，告警 |
| `shell` | `!`cmd`` 用的 shell | 与动态注入一并处理（见 §5） |

## 5. 提示词语法差异（正文层面，转换时必须改写）

| Claude 语法 | 含义 | Codex 转换策略 |
|---|---|---|
| `` !`command` ``（行内）/ ```` ```! ````（多行块） | **预处理期**执行 shell，把输出替换进 prompt（不是模型执行） | Codex Skill 无此预处理。改写为：让 Codex 在运行时执行等价命令的显式指令，或在 `scripts/` 提供脚本并指示运行。**LLM 重写的关键场景。** |
| `$ARGUMENTS` / `$ARGUMENTS[N]` / `$N` | 调用时传入的参数替换 | Codex 无同名占位符 → 改为"接受如下输入"的自然语言说明 |
| `$name` | 命名参数替换（配合 `arguments`） | 同上，正文显式说明 |
| `${CLAUDE_SESSION_ID}` / `${CLAUDE_EFFORT}` / `${CLAUDE_SKILL_DIR}` | Claude 运行时环境变量 | 无对应；`${CLAUDE_SKILL_DIR}` 这类路径引用需改为 Codex 等价或相对路径，告警 |
| `ultrathink` 关键词 | 请求更深推理 | 移除或改为 `openai.yaml`/子代理的 reasoning effort，告警 |

## 6. 工具与权限语义

| | Claude | Codex |
|---|---|---|
| 工具授权 | frontmatter `allowed-tools`（如 `Bash(git:*) Read`），active 期间免提示 | 由 `config.toml` 的 sandbox / approval / permission profile + MCP 控制，**不在 skill frontmatter** |
| MCP 依赖 | 由会话/设置管理 | 可在 `agents/openai.yaml` 的 `dependencies.tools`（type=mcp）声明，可自动安装 |

→ `allowed-tools` 无法 1:1 落到 Codex skill frontmatter。策略：保留为 `metadata` 记录 + 在报告中告警"请在 Codex `config.toml`/`openai.yaml` 配置等价权限"。涉及 MCP 工具的，尽量映射到 `openai.yaml: dependencies.tools`。

## 7. Sub-agent 机制（最大的概念错位）

这是用户特别点名要解决的问题。两边的子代理是**不同构**的：

| | Claude Subagent | Codex Subagent |
|---|---|---|
| 定义文件 | Markdown + frontmatter，位于 `.claude/agents/<name>.md` | **TOML**，位于 `~/.codex/agents/` 或 `.codex/agents/<name>.toml` |
| 字段 | `name`、`description`、`tools`/`disallowedTools`、`model`(sonnet/opus/haiku/inherit)、`permissionMode`、`skills` | `name`、`description`、`developer_instructions`（= 正文/系统提示）、`model`、`model_reasoning_effort`、`sandbox_mode`、`mcp_servers`、`skills.config`、`nickname_candidates` |
| 调用 | Agent/Task 工具；可被 skill 的 `context: fork`+`agent` 选中 | 仅在**用户显式要求**时 spawn（"spawn one agent per point"）；`/agent` 管理线程；`[agents]` 控 `max_threads`/`max_depth` |
| 内置 | `Explore`、`Plan`、`general-purpose` | `default`、`worker`、`explorer` |
| 自动触发 | 可由模型经 Task 工具发起 | **不自动 spawn**，需用户指令 |

**Skill 内 `context: fork` 的两种来源 → 转换策略：**

1. **`context: fork` + 内置 `agent`（Explore/Plan/general-purpose）**：Codex 无"skill 自动 fork 子代理"机制。策略：把该 Skill 转为**普通 Codex Skill**（正文照常），并在报告与 `SKILL.md` 顶部加一段说明："本工作流在 Claude 中以隔离子代理运行；在 Codex 中如需隔离/并行，请显式让 Codex spawn 一个 `explorer`/`worker` 子代理执行本 skill。" 内置 agent 映射：`Explore→explorer`、`general-purpose→default/worker`、`Plan→explorer(read-only)`。
2. **`context: fork` + 自定义 `agent`（引用 `.claude/agents/<x>.md`）**：把该 `.claude/agents/<x>.md` 转换为 `.codex/agents/<x>.toml`：
   - `description`→`description`
   - Markdown 正文 → `developer_instructions`
   - `model`(opus/sonnet/haiku/inherit) → Codex `model`（按映射表，见 conversion-strategy）
   - Claude `effort` → `model_reasoning_effort`
   - `tools`/`permissionMode` → `sandbox_mode` + 报告告警（语义不完全等价）
   - `skills` 预加载 → `skills.config`

**独立的 `.claude/agents/*.md`（不被 skill 引用，但同处一仓）**：转换器提供可选的 `--convert-agents` 开关，按上面规则批量转 TOML，并在报告中标注权限/模型语义差异。

## 8. 与 Skill 相邻、但不是 Skill 的概念（避免转换目标选错）

- **CLAUDE.md / AGENTS.md**：始终加载的"事实/规则"，不是按需工作流。Claude 的 CLAUDE.md ↔ Codex 的 `AGENTS.md`。**不是本项目的转换目标**（除非用户明确要转）。
- **Codex "custom prompts"（`~/.codex/prompts/*.md`，`/prompts:name`，`$1`/`$ARGUMENTS`）**：已**弃用**，被 Codex Skills 取代。**不要**把 Claude Skill 转成 custom prompt——那是退化目标。正确目标是 Codex **Skill**。
- **Slash commands**：Claude 已把 custom commands 合并进 skills；Codex 的 slash 命令是内置集合。无需单独处理。

## 9. 对转换器/检测器的设计启示

1. 转换"骨架"是确定性的（解析、字段映射、文件重定位、生成 `openai.yaml`），可离线完成与单测。
2. 真正需要"理解+改写"的是 **§5 的私有提示词语法**（尤其 `` !`cmd` `` 动态注入）与把参数机制改写成自然语言——这正是 **LLM 辅助重写**发挥价值之处。
3. **Sub-agent 不是平滑映射**：必须显式识别、分类处理（§7），并在报告中告警，绝不能静默丢弃。
4. 因为工作流语义可移植，"功能等价"是可检验的——检测器对同一任务跑两边模型、比对输出语义/功能保真度即可（见 detector 设计）。
