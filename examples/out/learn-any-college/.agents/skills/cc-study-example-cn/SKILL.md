---
name: cc-study-example-cn
description: 生成可执行的小例子。在 /cc-study-cn 会话中使用，创建代码、数据或计算示例帮助理解。
metadata:
  claude_argument_hint: '[主题（可选）]'
---

# 生成例子

在 `cc-study-cn` 学习会话中使用。创建一个小而聚焦的可执行例子，帮助学生通过实践理解概念。

## Inputs

The user may optionally provide a concept name:

- **No input provided**: Generate an example for the concept currently being discussed in the session. If there is no active discussion context, ask the user: "Which concept would you like an example for?" and wait for their response before continuing.
- **Concept name provided**: Generate an example for that specific concept.

## Working Context

This skill is intended to run within an active `cc-study-cn` study session. It will write example files to `tmp/examples/`. If this directory does not exist and cannot be created (e.g., you are not in the correct working directory), tell the user which directory to run the skill from and stop. Do not attempt to generate or save files.

## 适用场景

生成例子适合以下类型的概念：

| 学科领域 | 例子类型 |
|---------|---------|
| 计算机科学 | 代码片段、算法演示 |
| 数学 | 计算步骤、公式应用 |
| 物理 | 数值计算、模拟 |
| 经济学 | 模型计算、数据分析 |
| 统计学 | 数据处理、可视化 |
| 商科 | 案例计算、财务分析 |

## 例子原则

1. **小而聚焦**：一个例子只展示一个概念
2. **可执行**：学生可以实际运行/计算
3. **有输入有输出**：清晰展示过程
4. **循序渐进**：从最简单的情况开始

## 输出格式

```
================================================================================
💡 例子：[概念名称]
================================================================================

目标：通过这个例子理解 [核心概念]

--------------------------------------------------------------------------------

[例子内容：代码/计算步骤/数据]

--------------------------------------------------------------------------------

运行结果 / 计算结果：
[输出]

--------------------------------------------------------------------------------

📝 关键点：
  • [要点1]
  • [要点2]

💡 试一试：
  • [建议学生尝试的变化]
```

## 保存文件

Create the `tmp/examples/` directory if it does not exist. Write the example content to `tmp/examples/[概念名称].[扩展名]`. After saving, tell the student the exact file path where the example was saved.
