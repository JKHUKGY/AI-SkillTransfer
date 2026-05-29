# Conversion report: `codebase-reporter`

- Mode: offline (no LLM body rewrite)
- Body rewritten by LLM: no
- Output layout:

```
result/
  .agents/
    skills/
      code-review-teacher/
        SKILL.md
      codebase-reporter/
        SKILL.md
      project-auditor/
        SKILL.md
      session-manager/
        SKILL.md
  .codex/
    agents/
      audit_worker.toml
      code_analyst.toml
      code_fixer.toml
      doc_researcher.toml
      test_runner.toml
  CONVERSION_REPORT.md
  conversion_report.json
  detector/
    code-review-teacher/
      equivalence_report.json
      equivalence_report.md
  skills/
    cc-add-ref/
      SKILL.md
    cc-add-ref-cn/
      SKILL.md
    cc-chunk-pdf/
      SKILL.md
      scripts/
        index_pdf.py
        split_pdf.py
    cc-chunk-pdf-cn/
      SKILL.md
      scripts/
        index_pdf.py
        split_pdf.py
    cc-email/
      SKILL.md
    cc-extract-to-md/
      SKILL.md
      agents/
        openai.yaml
    cc-find/
      SKILL.md
    cc-find-assignments/
      SKILL.md
    cc-find-assignments-cn/
      SKILL.md
    cc-find-cn/
      SKILL.md
    cc-find-communication/
      SKILL.md
    cc-find-communication-cn/
      SKILL.md
    cc-find-notes/
      SKILL.md
    cc-find-notes-cn/
      SKILL.md
    cc-find-references/
      SKILL.md
    cc-find-references-cn/
      SKILL.md
    cc-office-hour/
      SKILL.md
    cc-phone/
      SKILL.md
    cc-rebuild-index/
      SKILL.md
      agents/
        openai.yaml
    cc-study/
      SKILL.md
    cc-study-back/
      SKILL.md
      agents/
        openai.yaml
    cc-study-back-cn/
      SKILL.md
      agents/
        openai.yaml
    cc-study-cn/
      SKILL.md
    cc-study-example/
      SKILL.md
      agents/
        openai.yaml
    cc-study-example-cn/
      SKILL.md
      agents/
        openai.yaml
    cc-study-next/
      SKILL.md
      agents/
        openai.yaml
    cc-study-next-cn/
      SKILL.md
      agents/
        openai.yaml
    cc-study-note/
      SKILL.md
      agents/
        openai.yaml
    cc-study-note-cn/
      SKILL.md
      agents/
        openai.yaml
    cc-study-quiz/
      SKILL.md
      agents/
        openai.yaml
    cc-study-quiz-cn/
      SKILL.md
      agents/
        openai.yaml
    cc-study-source/
      SKILL.md
      agents/
        openai.yaml
    cc-study-source-cn/
      SKILL.md
      agents/
        openai.yaml
    cc-translate-to-cn/
      SKILL.md
      agents/
        openai.yaml
    cc-translate-to-es/
      SKILL.md
      agents/
        openai.yaml
    cc-update-course-info/
      SKILL.md
    cc-update-course-info-cn/
      SKILL.md
    docx/
      LICENSE.txt
      SKILL.md
      scripts/
        __init__.py
        accept_changes.py
        comment.py
        office/
          helpers/
            __init__.py
            merge_runs.py
            simplify_redlines.py
          pack.py
          schemas/
            ISO-IEC29500-4_2016/
              dml-chart.xsd
              dml-chartDrawing.xsd
              dml-diagram.xsd
              dml-lockedCanvas.xsd
              dml-main.xsd
              dml-picture.xsd
              dml-spreadsheetDrawing.xsd
              dml-wordprocessingDrawing.xsd
              pml.xsd
              shared-additionalCharacteristics.xsd
              shared-bibliography.xsd
              shared-commonSimpleTypes.xsd
              shared-customXmlDataProperties.xsd
              shared-customXmlSchemaProperties.xsd
              shared-documentPropertiesCustom.xsd
              shared-documentPropertiesExtended.xsd
              shared-documentPropertiesVariantTypes.xsd
              shared-math.xsd
              shared-relationshipReference.xsd
              sml.xsd
              vml-main.xsd
              vml-officeDrawing.xsd
              vml-presentationDrawing.xsd
              vml-spreadsheetDrawing.xsd
              vml-wordprocessingDrawing.xsd
              wml.xsd
              xml.xsd
            ecma/
              fouth-edition/
                opc-contentTypes.xsd
                opc-coreProperties.xsd
                opc-digSig.xsd
                opc-relationships.xsd
            mce/
              mc.xsd
            microsoft/
              wml-2010.xsd
              wml-2012.xsd
              wml-2018.xsd
              wml-cex-2018.xsd
              wml-cid-2016.xsd
              wml-sdtdatahash-2020.xsd
              wml-symex-2015.xsd
          soffice.py
          unpack.py
          validate.py
          validators/
            __init__.py
            base.py
            docx.py
            pptx.py
            redlining.py
        templates/
          comments.xml
          commentsExtended.xml
          commentsExtensible.xml
          commentsIds.xml
          people.xml
    pdf/
      LICENSE.txt
      SKILL.md
      forms.md
      reference.md
      scripts/
        check_bounding_boxes.py
        check_fillable_fields.py
        convert_pdf_to_images.py
        create_validation_image.py
        extract_form_field_info.py
        extract_form_structure.py
        fill_fillable_fields.py
        fill_pdf_form_with_annotations.py
    pptx/
      LICENSE.txt
      SKILL.md
      editing.md
      pptxgenjs.md
      scripts/
        __init__.py
        add_slide.py
        clean.py
        office/
          helpers/
            __init__.py
            merge_runs.py
            simplify_redlines.py
          pack.py
          schemas/
            ISO-IEC29500-4_2016/
              dml-chart.xsd
              dml-chartDrawing.xsd
              dml-diagram.xsd
              dml-lockedCanvas.xsd
              dml-main.xsd
              dml-picture.xsd
              dml-spreadsheetDrawing.xsd
              dml-wordprocessingDrawing.xsd
              pml.xsd
              shared-additionalCharacteristics.xsd
              shared-bibliography.xsd
              shared-commonSimpleTypes.xsd
              shared-customXmlDataProperties.xsd
              shared-customXmlSchemaProperties.xsd
              shared-documentPropertiesCustom.xsd
              shared-documentPropertiesExtended.xsd
              shared-documentPropertiesVariantTypes.xsd
              shared-math.xsd
              shared-relationshipReference.xsd
              sml.xsd
              vml-main.xsd
              vml-officeDrawing.xsd
              vml-presentationDrawing.xsd
              vml-spreadsheetDrawing.xsd
              vml-wordprocessingDrawing.xsd
              wml.xsd
              xml.xsd
            ecma/
              fouth-edition/
                opc-contentTypes.xsd
                opc-coreProperties.xsd
                opc-digSig.xsd
                opc-relationships.xsd
            mce/
              mc.xsd
            microsoft/
              wml-2010.xsd
              wml-2012.xsd
              wml-2018.xsd
              wml-cex-2018.xsd
              wml-cid-2016.xsd
              wml-sdtdatahash-2020.xsd
              wml-symex-2015.xsd
          soffice.py
          unpack.py
          validate.py
          validators/
            __init__.py
            base.py
            docx.py
            pptx.py
            redlining.py
        thumbnail.py
    write-subagent/
      SKILL.md
      references/
        create-custom-subagents.md
```

## Mapped fields

| From (Claude) | To (Codex) | Note |
|---|---|---|
| `name` | SKILL.md name | normalized to `codebase-reporter` |
| `description` | SKILL.md description | kept |
| `user-invocable` | SKILL.md metadata | Codex has no hide-from-menu flag; recorded in metadata |

## Stripped / not directly portable

- `shell` — only relevant to Claude !`cmd` preprocessing; handled in body rewrite.

## Detected Claude-only prompt syntax

- **dynamic_injection_inline**: 3 occurrence(s): `!`git log --oneline -10 2>/dev/null || ech``, `!`find . -name "*.py" -o -name "*.ts" -o -``, `!`grep -rn "TODO\|FIXME\|HACK\|XXX" --incl``

## Sub-agents

- **audit_worker** (.claude/agents/audit-worker.md) — written to .codex/agents/audit_worker.toml
- **code_analyst** (.claude/agents/code-analyst.md) — written to .codex/agents/code_analyst.toml
- **code_fixer** (.claude/agents/code-fixer.md) — written to .codex/agents/code_fixer.toml
- **doc_researcher** (.claude/agents/doc-researcher.md) — written to .codex/agents/doc_researcher.toml
- **test_runner** (.claude/agents/test-runner.md) — written to .codex/agents/test_runner.toml

## Warnings (review these manually)

- `paths` (glob auto-activation) has no Codex equivalent; recorded in metadata.
- Offline mode: body left verbatim. Claude-only syntax was detected (see report) and NOT rewritten — run without --offline to translate it.
- agent `audit-worker` model `sonnet` mapped to `gpt-5.5` (adjust to your available Codex models).
- agent `audit-worker` tool/permission settings (tools/disallowedTools/permissionMode=readonly) don't map 1:1; review sandbox_mode and Codex config.toml approval/sandbox policy.
- agent `code-analyst` model `sonnet` mapped to `gpt-5.5` (adjust to your available Codex models).
- agent `code-analyst` tool/permission settings (tools/disallowedTools/permissionMode=readonly) don't map 1:1; review sandbox_mode and Codex config.toml approval/sandbox policy.
- agent `code-fixer` model `opus` mapped to `gpt-5.5` (adjust to your available Codex models).
- agent `code-fixer` tool/permission settings (tools/disallowedTools/permissionMode=n/a) don't map 1:1; review sandbox_mode and Codex config.toml approval/sandbox policy.
- agent `doc-researcher` model `haiku` mapped to `gpt-5.5` (adjust to your available Codex models).
- agent `doc-researcher` tool/permission settings (tools/disallowedTools/permissionMode=readonly) don't map 1:1; review sandbox_mode and Codex config.toml approval/sandbox policy.
- agent `test-runner` model `sonnet` mapped to `gpt-5.5` (adjust to your available Codex models).
- agent `test-runner` tool/permission settings (tools/disallowedTools/permissionMode=bypasspermissions) don't map 1:1; review sandbox_mode and Codex config.toml approval/sandbox policy.
