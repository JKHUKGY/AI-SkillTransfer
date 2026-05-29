---
name: cc-translate-to-cn
description: 将文件翻译/重写为中文版本。支持 PDF、Markdown、文本等各种格式。翻译后生成同目录下的 -cn.md 文件。Use when user wants to translate documents to Chinese for easier reading.
argument-hint: "[file1 file2 ...] or leave empty to be prompted"
disable-model-invocation: true
---

# 翻译为中文 (Translate to Chinese)

将文件翻译/重写为中文，生成易于阅读的中文版本。

## 使用方式

```
/cc-translate-to-cn                     # 无参数，询问用户输入文件或目录
/cc-translate-to-cn file1.pdf file2.md  # 翻译指定文件
```

## 执行流程

### Step 1: 确定要翻译的文件

**如果有参数 ($ARGUMENTS)**:
- 参数就是要翻译的文件列表
- 验证每个文件是否存在

**如果没有参数**:
- 使用 AskUserQuestion 工具询问用户：
  - 问题: "请输入要翻译的文件路径或目录路径"
  - 选项可以包括: "输入文件路径", "输入目录路径", "取消"
- 如果是目录，扫描目录下所有非中文文件（排除已有 -cn.md 后缀的文件）

### Step 2: 逐个翻译文件

对于每个文件:

1. **读取源文件内容**
   - 使用 Read 工具读取文件
   - PDF 文件会自动被解析为文本

2. **生成翻译后的 Markdown 文件**
   - 输出路径: 将源文件路径的扩展名替换为 `-cn.md`
   - 例如: `/path/to/document.pdf` → `/path/to/document-cn.md`
   - 例如: `/path/to/notes.txt` → `/path/to/notes-cn.md`

3. **翻译规则** (非常重要):

   **本质是"重写"而非逐字翻译**:
   - 用中文的逻辑、表达方式、生活中常见的场景来重写
   - 以段落为单位，保持原文结构不变
   - 目标是让中文读者更容易理解

   **保留原文的内容**:
   - 所有技术术语、专业术语保留英文原文
   - Chapter 标题、Section 标题保留原文（因为是重要锚点）
   - 人名、地名保留原文
   - 代码、公式、变量名保留原文

   **关于例子和场景**:
   - 如果原文是具体的案例/例题，保留原文场景，只翻译描述
   - 只有不痛不痒的小比喻（帮助理解的类比）可以用中文场景替换

   **非文本内容处理**:
   - 图片: 用 `[图片: 描述]` 或 `[Image: description]` 占位
   - 图表: 用 `[图表: 描述]` 或 `[Figure: description]` 占位
   - 表格: 尽量用 Markdown 表格重建，复杂的用占位符

4. **输出格式**:
   ```markdown
   # [原文标题]

   [翻译后的中文内容...]

   ## [原文 Section 标题]

   [翻译后的中文内容...]

   [图片: 原文图片描述]

   [翻译后的中文内容继续...]
   ```

### Step 3: 报告完成情况

翻译完成后，报告:
- 成功翻译的文件列表及其输出路径
- 如有失败，说明原因

## 示例

用户输入: `/cc-translate-to-cn /path/to/lecture1.pdf /path/to/notes.md`

执行:
1. 读取 lecture1.pdf
2. 生成 /path/to/lecture1-cn.md（中文翻译版）
3. 读取 notes.md
4. 生成 /path/to/notes-cn.md（中文翻译版）
5. 报告完成

---

**开始执行**: $ARGUMENTS
