---
name: quickstart
description: Guide the user through converting their first Claude skill to Codex. Use when someone says "how do I start", "I want to try this", "convert my skill", or "get started".
---

# 5 分钟上手

## 前提

```bash
pip install -r requirements.txt
```

只需要 `pyyaml`。LLM 重写功能不需要 API key——用 Claude Code 自身的认证即可。

---

## Step 1：安装 skill-transfer

```bash
# 复制到项目级（只在这个 repo 生效）
cp -r .claude/skills/skill-transfer .claude/skills/

# 或复制到全局（任何项目都可用）
cp -r .claude/skills/skill-transfer ~/.claude/skills/
```

---

## Step 2：选一个你的 Claude skill

```
你的 skill 通常在：
  .claude/skills/<name>/SKILL.md     ← 项目级
  ~/.claude/skills/<name>/SKILL.md   ← 全局
```

---

## Step 3：转换

在 Claude Code 里直接说：

```
/skill-transfer .claude/skills/my-skill
```

或者指定输出目录：

```
/skill-transfer .claude/skills/my-skill codex-out/
```

转换器会：
1. 自动检测 `.codex/` 是否存在
2. 没有就创建，有就 merge 进去
3. 转换完直接可以用 `/my-skill` 在 Codex 里调用

---

## Step 4（可选）：验证等价性

```bash
python -m detector check \
  .claude/skills/my-skill \
  .agents/skills/my-skill \
  --cli --n-auto 3
```

输出 PASS/FAIL + 每个场景的分数。

---

## 常见问题

**Q: 转换后 Codex 里调用不了？**
检查 `.agents/skills/<name>/SKILL.md` 是否存在，以及 `name` 字段是否与目录名一致。

**Q: Sub-agent 报 model validation error？**
打开 `.codex/agents/<name>.toml`，把 `model` 改为 `"gpt-5.5"`。

**Q: 检测分数低但功能看起来正常？**
如果 skill 涉及文件读写，Codex 会真正执行而 `claude -p` 只描述，这是测试方法的局限，不是转换问题。参见 `METHODOLOGY.md` §6。

---

用 `/what-is-this` 了解项目背景，用 `/how-it-works` 了解转换细节。
