---
name: cc-find-references-cn
description: 在 references/ 目录中搜索课程教材、讲义、参考资料。用当用户找教材或课程资源时。
argument-hint: "[搜索描述] 或不填让AI询问"
---

# 搜索参考资料

在 `references/` 目录中搜索教材、讲义、阅读材料、幻灯片等课程资源。

**使用 cc-find-cn 核心搜索能力，但限制范围在 references/ 目录。**

## 用法

```
/cc-find-references-cn 第3周讲义          # 查找相关文件
/cc-find-references-cn                    # 不带参数，AI 询问你想找什么
```

## 搜索范围

- `references/textbooks/` - 教科书
- `references/lectures/` - 讲义和课程笔记
- `references/readings/` - 阅读材料
- `references/slides/` - 幻灯片
- `references/supplementary/` - 补充资料

## 执行方式

调用 `/cc-find-cn` 的核心搜索逻辑，但：
1. 如果用户提供了参数，限制搜索范围在 references/ 目录下
2. 如果用户没有参数，询问用户想找什么，然后在 references/ 中搜索
3. PDF 文件提示用 `/cc-extract-to-md` 提取文本
4. 搜索结果展示文件名、类型、匹配原因

## 参数

$ARGUMENTS
