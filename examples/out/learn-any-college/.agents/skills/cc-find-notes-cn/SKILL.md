---
name: cc-find-notes-cn
description: 在 notes/ 目录中搜索个人学习笔记。按日期、主题、关键词查找笔记。用当用户想找之前记录的笔记时。
metadata:
  claude_argument_hint: '[日期或主题] 或不填让AI询问'
---

## 搜索笔记

在 `notes/` 目录中搜索个人学习笔记。按日期、主题或关键词快速定位你之前的笔记。

**使用 `cc-find-cn` 核心搜索能力，但限制范围在 `notes/` 目录。**

## Inputs

The user may provide a search term, date string (e.g. `2026-03`, `3月`, `上周`), or topic keyword. If no input is provided, ask the user what they are looking for before proceeding.

## Working Context

This skill must be run from within a project directory that contains:
- `notes/` — personal learning notes, typically organized by date (e.g. `2026-03-05-topic.md`)

If the `notes/` directory is not present, tell the user which directory to run the skill from and stop. Do not attempt to search or read files.

## 用法

```
cc-find-notes-cn 二叉树            # 按主题搜索
cc-find-notes-cn 2026-03           # 按日期搜索（3月的笔记）
cc-find-notes-cn                    # 不带参数，AI 询问你想找什么
```

## 搜索范围

- `notes/` 目录下的所有学习笔记
- 通常按日期组织（如 `2026-03-05-topic.md`）

## 执行方式

Use the core search logic of the `cc-find-cn` skill, but:
1. Restrict the search scope to the `notes/` directory
2. Support date-based search terms ("3月", "上周", "2026-03", etc.)
3. Display results in reverse modification-time order (newest first)
4. Show a brief summary (first few lines) of each note to aid quick identification
