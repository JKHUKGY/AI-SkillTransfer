---
name: what-is-this
description: Explain what AI-SkillTransfer is. Use when someone asks "what is this project", "what does this do", or "explain this repo".
---

# AI-SkillTransfer — 一句话

**把 Claude Code 的 skill 转换成 OpenAI Codex 的 skill，并用独立检测器验证转换后行为是否等价。**

---

## 解决什么问题

Claude Code 和 Codex 都支持 [agentskills.io](https://agentskills.io/specification) 开放标准——skill 就是一个带 `SKILL.md` 的目录。两个平台的标准字段完全兼容，但 Claude 额外引入了一批私有扩展（`$ARGUMENTS`、bang-injection、`${CLAUDE_*}`、`ultrathink`、子 Agent 等），这些在 Codex 里不可用。

这个项目的工作就是：**把 Claude 私有的部分精确映射或翻译掉，让 skill 在 Codex 里能跑起来，功能不变。**

---

## 三个主要组件

| 组件 | 位置 | 作用 |
|---|---|---|
| **转换 Skill** | `.claude/skills/skill-transfer/` | 主交付物。`/skill-transfer` 调用，自动完成转换全流程 |
| **转换器 CLI** | `converter/` | Skill 背后的引擎，也可单独用 `python -m converter convert` |
| **检测器** | `detector/` | 独立验证工具，用真实模型跑双边对比，输出 PASS/FAIL |

---

## 用 `/how-it-works` 了解转换流程，用 `/quickstart` 立刻上手。
