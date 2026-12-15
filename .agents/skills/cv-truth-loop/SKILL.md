---
name: cv-truth-loop
description: >-
  Executes the Zero-Fabrication CV-Truth-Loop (Truth > ATS Risk > Style): extracts
  E1-E6 verified facts and human voice profile, tailors an ATS-safe resume and
  cover letter using Google XYZ bullets, runs 3 parallel audits (Authenticity,
  8-layer ATS Parsing, Integrity E1-E6), gates final quality before .docx export,
  and delivers a 1-page interview study sheet plus Feynman simulation.
---

# CV-Truth-Loop Skill

## Workflow Steps (Bounded: `max_iterations = 3`)
1. **Stage 0 (`prompts/01_fact_lock_and_voice.md`):** Build `FACT_DATABASE` (`E1–E6`) and `VOICE_PROFILE` from 3 real human writing samples. If any `E4–E6`, `NEEDS_VERIFICATION`, or `CONFLICT` exists, stop at `HUMAN_GATE` before drafting.
2. **Generate (`prompts/02_ats_generator_xyz.md`):** Draft tailored CV (ES or EN, 1–2 pages max, Google XYZ, zero clichés) + Cover Letter (`250–350` words) + requirement alignment map (`X/Y`).
3. **Audit (`prompts/03`, `04`, `05`):** Run Authenticity/Anti-Slop audit, 8-layer ATS Parsing audit (`Low | Medium | High` risk + Plain-Text simulation), and Cross-Source Integrity audit (`E1–E6`).
4. **QC Gate & Export (`prompts/06_final_qc_gate_and_export.md`):** Verify all 17 error checks. Never ship `[VALIDAR ...]` tags in the final deliverable. Only on `FINAL QC PASSED`, generate clean Markdown and convert via `python3 scripts/md_to_ats_docx.py <resume.md> --output <CV.docx> --verify-ats`.
5. **Interview Prep (`prompts/07_interview_onepager_and_feynman.md`):** Create the 5-minute 1-page study sheet and run the inverted-role Feynman defensibility loop (`[MASTERED]` gate).
