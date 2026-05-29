---
name: cc-update-course-info
description: Update COURSE_INFO.md with course metadata extracted from URLs, pasted text, or file paths.
argument-hint: "[url/text/file-path]"
---

# Update Course Information

Extract course information from various sources and update the `COURSE_INFO.md` quick reference file.

## Usage

```
/cc-update-course-info                    - Show help and prompt for input
/cc-update-course-info <url>              - Extract from URL
/cc-update-course-info <text-content>     - Extract from pasted text
/cc-update-course-info <file-path>        - Extract from local file
```

Supports multiple input combinations. AI will automatically identify input types and extract relevant information.

## No-argument Mode

When user runs `/cc-update-course-info` without arguments, display the following guidance:

```
I can help you update the course information quick reference (COURSE_INFO.md).

Please provide course information sources in any of the following ways (can be combined):

1. **URL** - Course homepage, Syllabus page, Canvas/Blackboard links
2. **Pasted text** - Directly paste Syllabus content, course descriptions, etc.
3. **File path** - Local PDF, Word, or text file paths

Examples:
- /cc-update-course-info https://canvas.edu/courses/12345
- Paste Syllabus text first, then run this command
- /cc-update-course-info ~/Downloads/syllabus.pdf

How would you like to provide the course information?
```

## COURSE_INFO.md Structure

This file is a **course information quick reference**, always loaded in AI context. Requirements:
- Information should be concise but comprehensive
- Format uses lists consistently (not tables)
- Dynamic information should be timestamped

### Section Structure (ordered by importance)

#### 1. Basic Info
- Course code + name
- Semester/academic year
- Credits
- Delivery format (online/in-person/hybrid)
- Class times
- Class location

#### 2. Course Outline
- Total number of weeks
- Weekly topic list (format: `Week N: Topic name`)
- Important milestone markers (midterm exams, project deadlines, etc.)

#### 3. Teaching Team
- Professor
  - Name
  - Email
  - Office
  - Office Hours (time, location, appointment method)
- Teaching Assistants (can be multiple)
  - Name
  - Email
  - Area of responsibility
  - Office Hours

#### 4. Communication
- Preferred contact method
- Expected response time
- Email subject line format requirements
- Discussion platform (Piazza/Ed/Slack/Discord)

#### 5. Platforms
- LMS (Canvas/Blackboard/Moodle) link
- Course website
- Code submission (Gradescope/GitHub Classroom)
- Other tools (Repl.it/Jupyter, etc.)

#### 6. Grading
- Grade breakdown percentages
  - Assignments X%
  - Projects X%
  - Midterm X%
  - Final X%
  - Other
- Grading scale (A/B/C cutoffs)
- Late submission policy
- Extra credit opportunities

#### 7. Key Dates
- Last updated: YYYY-MM-DD
- Midterm exam date
- Final exam date
- Major assignment deadlines
- Drop/Withdraw deadlines
- Holidays/No class dates

#### 8. Overview
- Course description (1-2 sentences)
- Learning objectives
- Prerequisites
- Corequisites

#### 9. Materials
- Required textbooks
  - Title
  - Author
  - ISBN (if available)
  - Required to purchase
- Recommended readings
- Online resources

#### 10. Assignments
- Assignment types
- Submission frequency
- Collaboration policy (individual/group)
- Submission method
- Resubmission/makeup policy

#### 11. Exams
- Exam format (online/in-person)
- Open/closed book
- Allowed tools (calculator, cheat sheet, etc.)
- Makeup exam policy

#### 12. Policies
- Attendance requirements
- Academic integrity policy summary
- Recording/audio policy
- Disability services/special accommodations

## URL Processing Strategy

### First Layer (direct fetch)
1. Use `WebFetch` to get the main page
2. Extract all course-related information

### Second Layer (selective deep dive)
Analyze page links, only dive into the following types:
- Syllabus detail pages
- Schedule/Calendar pages
- Staff/Instructor pages
- Office Hours pages
- Grading Policy pages

**Do NOT dive into**:
- PDF slides/textbooks
- Assignment details
- External resource links
- Video links

### Criteria for Deep Dive
Conditions for following a URL:
- Link text contains: syllabus, schedule, calendar, staff, instructor, TA, office hour, grading, policy
- Same domain page
- Not a file download link

## Information Extraction Workflow

1. **Read existing COURSE_INFO.md**
   - Understand existing information
   - Identify [TODO] items that need to be filled

2. **Get input content**
   - URL → WebFetch (may require multiple layers)
   - File → Read tool
   - Text → Direct analysis

3. **Extract information**
   - Identify content relevant to each section
   - Convert to unified format
   - Preserve key details

4. **Update COURSE_INFO.md**
   - Merge new and old information
   - Preserve existing valid content
   - Fill [TODO] placeholders
   - Update timestamps for dynamic sections

5. **Report summary**
   - List updated sections
   - List still-missing information
   - Suggest next steps

## Example Output

```
Updated COURSE_INFO.md:

✓ Basic Info - course code, name, semester, credits
✓ Course Outline - 12-week teaching plan
✓ Teaching Team - 1 professor + 3 TAs
✓ Grading - Assignments 40% / Midterm 25% / Final 35%
✓ Key Dates - Midterm 10/15, Final 12/10

Still need to supplement:
- TA Office Hour times
- Late policy details
- Textbook ISBN

Suggestion: Check the "Syllabus" page on Canvas for complete information.
```

## Notes

- **Concise is key** - This is a quick reference, not a complete document
- **Maintain format** - Use lists, not tables
- **Timestamp** - Dynamic information (dates, OH times) should be timestamped
- **Preserve [TODO]** - Keep placeholders for information not found
- **Incremental updates** - Don't overwrite existing valid information

## Arguments

$ARGUMENTS
