# Script File Format Reference

This document defines the standard format for all `-script` files (phone scripts, office hour scripts, meeting scripts).

## Language Rules

Check `CLAUDE.md` for the user's `Second Language` setting:
- If set to `English`: Generate English only
- If set to another language: Generate bilingual content (English primary + second language in markdown quote)

## Script File Structure

```markdown
# [Topic] Script

[100 words max intro: purpose, background, expected outcome]

---

## Background

[Brief context: why this communication is needed]

## Questions to Ask

- [ ] Question 1
- [ ] Question 2
- [ ] ...

## Information to Convey

- [ ] Point 1
- [ ] Point 2
- [ ] ...

## Script

### English (Primary)

[English script content - conversational, natural language]

### [Second Language] (If configured)

> [Second language translation in markdown quote format]
> [Line by line correspondence with English version]
```

## File Naming

Format: `YYYY-MM-DD-topic-[suffix].md`

Suffixes:
- `-phone-script` - Phone call preparation
- `-phone-call` - Actual phone call record
- `-office-hour-script` - Office hour preparation
- `-office-hour` - Actual office hour record
- `-meeting-script` - Meeting preparation
- `-meeting` - Actual meeting record

## Example

File: `communication/2024-03-15-hw-extension-phone-script.md`

```markdown
# Homework Extension Request Script

Preparing to call Professor Smith about requesting a 3-day extension for HW3 due to illness. Goal: get approval and understand any late penalty implications.

---

## Background

Missed 2 days of class due to flu. HW3 is due tomorrow but need more time to complete it properly.

## Questions to Ask

- [ ] Can I get a 3-day extension for HW3?
- [ ] Will there be any late penalty?
- [ ] Should I provide a doctor's note?

## Information to Convey

- [ ] I was sick with flu for 2 days
- [ ] I've completed about 60% of the homework
- [ ] I can submit by Friday if extension is granted

## Script

### English (Primary)

Hi Professor Smith, this is [Name] from your CS101 class.

I'm calling because I've been sick with the flu for the past two days and I'm behind on Homework 3. I've completed about 60% of it, but I won't be able to finish it properly by tomorrow's deadline.

Would it be possible to get a 3-day extension? I can definitely submit by Friday.

Also, I wanted to ask if there would be any late penalty, and whether you'd need me to provide a doctor's note?

Thank you so much for your understanding.

### 中文

> 您好 Smith 教授，我是您 CS101 课上的 [姓名]。
>
> 我打电话是因为过去两天我得了流感，作业3进度落后了。我已经完成了大约60%，但明天截止前无法按时完成。
>
> 请问可以延期3天吗？我周五之前一定能交。
>
> 另外想问一下，会有迟交扣分吗？需要我提供医生证明吗？
>
> 非常感谢您的理解。
```
