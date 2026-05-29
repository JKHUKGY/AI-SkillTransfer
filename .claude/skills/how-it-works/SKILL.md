---
name: how-it-works
description: Explain how the AI-SkillTransfer conversion pipeline works. Use when someone asks "how does the conversion work", "what steps does it take", or "explain the pipeline".
---

# 转换流水线

`/skill-transfer` 调用后按以下顺序执行：

```
Claude skill
    │
    ▼
1. Scaffold（确定性）
   • 解析 frontmatter，映射/剥离 Claude 私有字段
   • 生成 agents/openai.yaml（工具权限）
   • 把 .claude/agents/*.md 转换成 .codex/agents/*.toml
   • 输出"检测到的私有语法"清单

    │
    ▼
2. Body Rewrite（LLM 辅助）
   • $ARGUMENTS/$N → 自然语言 Inputs 描述
   • bang-injection !`cmd` → 显式 Bash 指令
   • ${CLAUDE_SKILL_DIR/SESSION_ID} → 移除或替换为相对路径
   • ultrathink → 移除

    │
    ▼
2b. Behavioral Divergence Fix（4 个模式）
   • P1 工作目录依赖 → 加 Working Context guard
   • P2 状态依赖 → 加 state fallback（"不存在就停止"）
   • P3 被动写法 → 改为命令式（"Write X to Y:"）
   • P4 Slash-cmd refs → /skill → skill（去掉斜杠）

    │
    ▼
3. Sub-agent 处理
   • .claude/agents/*.md → .codex/agents/*.toml
   • model 映射：opus/sonnet/haiku → gpt-5.5
   • permissionMode → sandbox_mode
   • 为每个 agent 生成 wrapper skill（可 /name 调用）

    │
    ▼
4. Self-check → 4b. Auto-install
   • 检查 .codex/ 是否存在，没有就创建
   • 把转换结果直接装进 .agents/skills/ 和 .codex/agents/

    │
    ▼
Codex skill（可直接调用）
```

---

## 为什么拆成确定性 + LLM 两步？

- **Frontmatter 映射是确定性规则**，机器做更可靠
- **Body 语义翻译需要理解上下文**，LLM 做更准确
- 两者分离，`--offline` 可跳过 LLM 步骤，方便 CI 和调试

---

## 检测器怎么验证？

运行双边对比：原始 skill 交给 `claude -p`，转换后 skill 交给 `codex exec`，同一批 prompt，用 LLM-as-judge 打分：

```
score = 0.4 × content_similarity + 0.6 × function_preserved
```

`function_preserved` 权重更高——换了说法但功能相同，不算失败。

用 `/quickstart` 立刻转换第一个 skill。
