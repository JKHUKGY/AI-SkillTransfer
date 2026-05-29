---
name: cc-find-references-cn
description: 在 references/ 目录中搜索课程教材、讲义、参考资料。用当用户找教材或课程资源时。
metadata:
  claude_argument_hint: '[搜索描述] 或不填让AI询问'
---

## Inputs

The user may provide an optional search term or topic (e.g., "Week 3 lecture notes"). If no input is provided, ask the user what they are looking for before proceeding.

## Working Context

This skill must be run from within a course project directory that contains:
- `references/` — course resource files, organized into subdirectories

If this structure is not present, tell the user which course project directory to run the skill from and stop. Do not attempt to search or read files.

# 搜索参考资料

在 `references/` 目录中搜索教材、讲义、阅读材料、幻灯片等课程资源。

**使用 `cc-find-cn` 核心搜索能力，但限制范围在 `references/` 目录。**

## 用法

示例调用场景：
- 用户提供搜索词（如"第3周讲义"）：直接在 `references/` 中搜索该内容
- 用户未提供搜索词：询问用户想找什么，然后在 `references/` 中搜索

## 搜索范围

- `references/textbooks/` — 教科书
- `references/lectures/` — 讲义和课程笔记
- `references/readings/` — 阅读材料
- `references/slides/` — 幻灯片
- `references/supplementary/` — 补充资料

## 执行方式

调用 `cc-find-cn` 的核心搜索逻辑，但：
1. 如果用户提供了搜索词，将搜索范围限制在 `references/` 目录下
2. 如果用户未提供搜索词，先询问用户想找什么，然后在 `references/` 中搜索
3. 遇到 PDF 文件时，提示用户可使用 `cc-extract-to-md` 技能提取文本
4. 搜索结果展示文件名、类型、匹配原因
