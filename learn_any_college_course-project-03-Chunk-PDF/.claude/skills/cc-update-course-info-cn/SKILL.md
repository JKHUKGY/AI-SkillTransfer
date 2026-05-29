---
name: cc-update-course-info-cn
description: 更新 COURSE_INFO.md 课程信息速查表。从 URL、粘贴文本或文件路径提取课程元数据。
argument-hint: "[url/文本/文件路径]"
---

# 更新课程信息

从各种来源提取课程信息，更新 `COURSE_INFO.md` 速查文件。

## 使用方法

```
/cc-update-course-info-cn                    - 显示帮助，引导输入
/cc-update-course-info-cn <url>              - 从 URL 提取信息
/cc-update-course-info-cn <文本内容>          - 从粘贴文本提取
/cc-update-course-info-cn <文件路径>          - 从本地文件提取
```

支持多种输入组合，AI 会自动识别输入类型并提取相关信息。

## 无参数模式

当用户只输入 `/cc-update-course-info-cn` 时，显示以下引导：

```
我可以帮你更新课程信息速查表 (COURSE_INFO.md)。

请提供课程信息来源，支持以下方式（可组合）：

1. **URL** - 课程主页、Syllabus 页面、Canvas/Blackboard 链接
2. **粘贴文本** - 直接粘贴 Syllabus 内容、课程描述等
3. **文件路径** - 本地 PDF、Word、文本文件路径

示例：
- /cc-update-course-info-cn https://canvas.edu/courses/12345
- 直接粘贴 Syllabus 文本后运行此命令
- /cc-update-course-info-cn ~/Downloads/syllabus.pdf

请问你想如何提供课程信息？
```

## COURSE_INFO.md 结构

该文件是**课程信息速查表**，始终加载在 AI context 中，需要：
- 信息精炼但全面
- 格式统一使用列表（不用表格）
- 动态信息标注更新时间

### Section 结构（按重要性排序）

#### 1. 基本信息 (Basic Info)
- 课程代码 + 名称
- 学期/学年
- 学分
- 授课形式（线上/线下/混合）
- 上课时间
- 上课地点

#### 2. 课程大纲 (Course Outline)
- 课程总周数
- 每周主题列表（格式：`Week N: 主题名称`）
- 重要里程碑标记（期中考、项目截止等）

#### 3. 教学团队 (Teaching Team)
- 教授
  - 姓名
  - 邮箱
  - 办公室
  - Office Hour（时间、地点、预约方式）
- 助教（可多个）
  - 姓名
  - 邮箱
  - 负责范围
  - Office Hour

#### 4. 沟通渠道 (Communication)
- 首选联系方式
- 预期响应时间
- 邮件标题格式要求
- 讨论区平台（Piazza/Ed/Slack/Discord）

#### 5. 课程平台 (Platforms)
- LMS（Canvas/Blackboard/Moodle）链接
- 课程官网
- 代码提交（Gradescope/GitHub Classroom）
- 其他工具（Repl.it/Jupyter 等）

#### 6. 评分结构 (Grading)
- 成绩组成比例
  - 作业 X%
  - 项目 X%
  - 期中 X%
  - 期末 X%
  - 其他
- 评分标准（A/B/C 分界线）
- 迟交政策
- Extra credit 机会

#### 7. 重要日期 (Key Dates)
- 最后更新时间: YYYY-MM-DD
- 期中考试日期
- 期末考试日期
- 大作业截止日期
- Drop/Withdraw 截止日
- 假期/无课日

#### 8. 课程概述 (Overview)
- 课程描述（1-2句）
- 学习目标
- 先修课程要求
- 并修课程

#### 9. 教材 (Materials)
- 必修教材
  - 书名
  - 作者
  - ISBN（如有）
  - 是否必须购买
- 推荐阅读
- 在线资源

#### 10. 作业政策 (Assignments)
- 作业类型
- 提交频率
- 合作政策（独立/小组）
- 提交方式
- 重做/补交政策

#### 11. 考试政策 (Exams)
- 考试形式（线上/线下）
- 开卷/闭卷
- 允许的工具（计算器、cheat sheet 等）
- 补考政策

#### 12. 课程政策 (Policies)
- 出勤要求
- 学术诚信政策摘要
- 录像/录音政策
- 残障服务/特殊需求

## URL 处理策略

### 第一层（直接获取）
1. 使用 `WebFetch` 获取主页面
2. 提取所有课程相关信息

### 第二层（选择性深入）
分析页面链接，只深入以下类型：
- Syllabus 详情页
- Schedule/Calendar 页面
- Staff/Instructor 页面
- Office Hours 页面
- Grading Policy 页面

**不深入**的链接：
- PDF 课件/教材
- Assignment 详情
- 外部资源链接
- 视频链接

### 判断标准
深入 URL 的条件：
- 链接文字包含：syllabus, schedule, calendar, staff, instructor, TA, office hour, grading, policy
- 同一域名下的页面
- 不是文件下载链接

## 信息提取工作流

1. **读取现有 COURSE_INFO.md**
   - 了解已有信息
   - 识别需要填充的 [TODO] 项

2. **获取输入内容**
   - URL → WebFetch（可能需要多层）
   - 文件 → Read 工具
   - 文本 → 直接分析

3. **提取信息**
   - 识别各 section 相关内容
   - 转换为统一格式
   - 保留关键细节

4. **更新 COURSE_INFO.md**
   - 合并新旧信息
   - 保留已有有效内容
   - 填充 [TODO] 占位符
   - 更新动态 section 的时间戳

5. **报告摘要**
   - 列出更新的 section
   - 列出仍缺失的信息
   - 建议下一步行动

## 输出示例

```
已更新 COURSE_INFO.md：

✓ 基本信息 - 课程代码、名称、学期、学分
✓ 课程大纲 - 12 周教学计划
✓ 教学团队 - 1 位教授 + 3 位助教
✓ 评分结构 - 作业 40% / 期中 25% / 期末 35%
✓ 重要日期 - 期中 10/15, 期末 12/10

仍需补充：
- 助教 Office Hour 时间
- 迟交政策详情
- 教材 ISBN

建议：查看 Canvas 的 "Syllabus" 页面获取完整信息。
```

## 注意事项

- **精炼为主** - 这是速查表，不是完整文档
- **保持格式** - 使用列表，不用表格
- **标注时间** - 动态信息（日期、OH 时间）标注更新时间
- **保留 [TODO]** - 未找到的信息保留占位符
- **增量更新** - 不覆盖已有有效信息

## Arguments

$ARGUMENTS
