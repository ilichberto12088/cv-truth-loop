---
name: 03-audit-qc
description: Run Authenticity, 8-layer ATS Parsing, Integrity E1-E6 audits, and the 17-point Final QC Gate before .docx export.
agent: ask
---
Execute **Triad Audit + Final QC Gate** (`prompts/03`, `04`, `05`, `06`) on the tailored resume and cover letter:

1. **Authenticity & Anti-Slop Audit (`03`):** Check 0% semantic drift vs `FACT_DATABASE`, flag generic filler or >2 identical syntactic bullet patterns, rate each major claim (`STRONG | ACCEPTABLE | VERIFY | REMOVE`), and never suggest detector-evasion tricks.
2. **8-Layer ATS Audit (`04`):** Audit Document Parsing, Entity Extraction, Mandatory vs Preferred requirements (`X/Y`), Keyword Integrity (Groups A/B/C), Knockout consistency, and Plain-Text Simulation (`PASS | MINOR RISK | MAJOR PARSING RISK`).
3. **Integrity Audit (`05`):** Cross-check dates, titles, licenses, and scope vs LinkedIn/application answers; rate bullets (`INTERVIEW READY | REVIEW BEFORE INTERVIEW | VERIFY | REMOVE`).
4. **17-Point Final QC Gate (`06`):** Check all 17 binary criteria (`max_iterations = 3`). Emit `VERDICT = FINAL QC PASSED | FAIL_RETRY | FAIL_NEEDS_HUMAN_INPUT | STAGNATION_STOP`. Only output final clean Markdown + Post-Upload Checklist if `FINAL QC PASSED`.
