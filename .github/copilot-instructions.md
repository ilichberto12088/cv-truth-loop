# GitHub Copilot Instructions — CV-Truth-Loop

Follow `AGENTS.md` at all times when assisting in this repository.

## Copilot-Specific Guidelines
1. Prioritize `TRUTH > ATS RISK > STYLE`: never invent resume facts, metrics, dates, or software tools. Only `E1–E3` facts from the candidate's verified context may appear in generated CVs or cover letters.
2. When editing or generating `.md`, `.docx` scripts, or `.prompt.md` files:
   - Preserve standard single-column ATS headings (`Professional Summary`, `Core Skills`, `Professional Experience`, `Education`, `Certifications`, `Languages`).
   - Flag missing data strictly with `[VALIDAR METRICA]`, `[VALIDAR DATO]`, `[VALIDAR TECNOLOGIA]`, or `[VALIDAR ALCANCE]`.
   - Enforce `max_iterations = 3` and halt cleanly if human verification is required (`HUMAN_GATE_REQUIRED`).
3. Use reusable prompt workflows located in `.github/prompts/*.prompt.md` when asked to run specific pipeline stages (`#prompt:01-fact-lock`, `#prompt:02-tailor-resume`, `#prompt:03-audit-qc`, `#prompt:04-interview-feynman`, `#prompt:05-visual-format`).
4. When modifying `scripts/md_to_ats_docx.py` or templates, verify that the generated `.docx` contains zero tables, zero text boxes, and parses cleanly as plain text via `markitdown`.
