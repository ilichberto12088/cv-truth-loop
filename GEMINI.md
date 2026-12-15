# GEMINI.md — Antigravity & Gemini Adapter

@[AGENTS.md](AGENTS.md)

## Gemini & Antigravity Execution Rules
1. Activate `.agents/skills/cv-truth-loop/SKILL.md` whenever the user requests tailoring, auditing, converting, or interview-prepping a resume/CV.
2. Wrap distinct prompt blocks in clear XML tags (`<ROLE>`, `<PARAMETERS>`, `<CONTEXT>`, `<CONSTRAINTS>`, `<STOP_CONDITIONS>`, `<OUTPUT_FORMAT>`) and place core directives at the top (*front-loading*).
3. When generating `.docx` files or verifying ATS readability, run `python3 scripts/md_to_ats_docx.py <input.md> --output <out.docx> --verify-ats` instead of manually inventing binary styles.
