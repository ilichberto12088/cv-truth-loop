# Total Document Ecosystem: Microsoft Word (Copilot), Google Docs, Pandoc & `python-docx`

This guide standardizes editing and rendering workflows so resumes never lose **single-column ATS integrity** when moving between Markdown, Microsoft Word, Google Docs, and PDF.

---

## 1. Microsoft Word with Microsoft 365 Copilot (`Task + Context + Constraints + Grounding Source`)

Copilot in Word performs reliably when given explicit structural boundaries and a grounding document (`/[Filename.docx]` or pasted text), preventing it from introducing multi-column layouts or decorative tables.

### Word Prompt A — Tailor Selected Sections While Preserving Single-Column Structure
> Paste into the **Copilot in Word** pane:

```text
TASK: Rewrite ONLY the selected Professional Summary and Experience bullets in this Word document to align with the job description pasted below.
CONTEXT: I am applying for [JOB TITLE] at [COMPANY]. Base every claim exclusively on /[Master_Resume.docx] (or the facts already verified in this document).
CONSTRAINTS:
- Maintain a strict single-column layout. Do NOT insert tables, text boxes, icons, columns, emojis, or floating shapes.
- Keep all contact details inside the main document body (never move them into the Word Header or Footer).
- Use Word's built-in "Heading 1" or "Heading 2" styles for standard section titles (Professional Summary, Core Competencies, Professional Experience, Education, Licenses & Certifications, Languages).
- Apply Google XYZ impact structure without inventing numbers; if a metric is missing from the grounding file, insert [VALIDATE METRIC].
- Preserve exact employment dates, job titles, employers, and degree years.
JOB DESCRIPTION:
[PASTE TARGET JOB DESCRIPTION HERE]
```

### Word Prompt B — Fast Anti-Slop & Fact Audit (`Review Mode`)
```text
TASK: Review the active document and list any generic clichés (e.g., "results-oriented", "team player", "synergy"), unsupported metrics, or inconsistent date formats.
CONSTRAINTS: Do NOT edit the document yet. Output a table in chat with columns: [Section | Issue Found | Exact Fix Suggestion | Verification Needed]. Wait for my confirmation before modifying text.
```

---

## 2. Google Docs (+ Gemini in Workspace)

1. Use **native Google Docs styles** (`Heading 1` for Section Headers, `Normal text` and standard bullets for content).
2. **Never use "Insert -> Table" to place dates or skills into two columns** (many ATS parsers flatten left and right columns out of chronological order). Put organization, location, and dates on one linear line (`Organization | Location | MM/YYYY – MM/YYYY`) or use a single right-aligned tab stop.
3. To test how an ATS reads your Google Doc:
   - Export as **Plain Text (`.txt`)** or **Microsoft Word (`.docx`)**.
   - Run `markitdown my_resume.docx` and verify that your name, contact details, roles, dates, and bullets appear in exact top-to-bottom order.

---

## 3. Pandoc with Corporate Style Template (`--reference-doc`)

If you maintain a clean corporate `.docx` reference template (standard fonts, `0.6–0.75 in` margins, zero tables/shapes), apply it deterministically:

```bash
# 1. Convert clean ATS Markdown into Word inheriting styles from reference.docx
pandoc templates/resume_ats_template.md -o output_cv.docx --reference-doc=reference.docx

# 2. Inspect plain-text parsing output with Microsoft MarkItDown
markitdown output_cv.docx > output_cv_plaintext.txt
```

---

## 4. Built-In Deterministic Pipeline (`python-docx` + `markitdown`)

```bash
python3 scripts/md_to_ats_docx.py templates/resume_ats_template.md --output output_cv.docx --theme executive --verify-ats
```

This script guarantees `0` tables, `0` text boxes, `0` floating shapes, `0` header/footer contact traps, right-aligned tab stops for `Location | Dates`, and automated `MarkItDown` plain-text validation.
