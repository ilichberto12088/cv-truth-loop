---
name: 05-visual-format
description: Apply the Master Visual Formatting Standard (Formatting Pass Only — #1F3A5F/#2F5D62/#000000/#D9D9D9, right-aligned tab stops, zero tables) to approved resumes without changing content.
agent: ask
---
Execute **Master Visual Formatting Standard (`prompts/09_master_visual_formatting_standard.md`)** strictly as a **formatting and design pass only**:

1. **Zero Content Change:** Do NOT rewrite, summarize, remove, add, or invent any fact, date, metric, or bullet in `<approved_resume_content>`.
2. **Enforce Palette & Typography:**
   - Name: Centered, `28 pt`, `#1F3A5F` (`Snell Roundhand` in `executive` mode; `Georgia` in `universal` ATS upload mode).
   - Contact/Title: Centered under Name in document body (NEVER Header/Footer), `11 pt`, `#000000`, zero icons/tables.
   - Major Section Headings (`PROFESSIONAL SUMMARY`, `CORE COMPETENCIES`, `PROFESSIONAL EXPERIENCE`, `MEDICAL INTERNSHIP` if applicable, `EDUCATION`, `LICENSES, CERTIFICATIONS, LANGUAGES, TECHNOLOGY & CLINICAL SKILLS`): `14.5 pt Bold`, `#2F5D62`, subtle `#D9D9D9` paragraph bottom border (`w:pBdr`).
   - Body & Bullets: `11 pt`, `#000000`, clean left alignment, consistent standard circular bullets.
3. **Experience Hierarchy Without Tables:** `### Organization | Location | Dates` followed next line by `**Job Title**` (rendered via Right-Aligned Tab Stop in `scripts/md_to_ats_docx.py`).
4. **Verify & Export:** Run `python3 scripts/md_to_ats_docx.py <clean.md> --output <CV.docx> --theme executive --verify-ats` (or `--theme universal`) and report the 10-point Visual QC checklist.
