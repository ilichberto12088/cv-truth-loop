---
name: 04-interview-feynman
description: Generate a 1-page 5-minute interview study sheet and run an interactive inverted-role Feynman defensibility drill.
agent: ask
---
Execute **Interview Readiness** (`prompts/07_interview_onepager_and_feynman.md`) strictly grounded in the `FINAL QC PASSED` resume and `FACT_DATABASE`:

1. Deliver a concise `<= 1 page` (5-minute) study sheet containing:
   - 30-second role positioning pitch (`E1–E3` only)
   - 4 verified achievements formatted as `Context -> Individual Action -> Tools/Standards -> Verified Outcome`
   - 3 expected hard questions tied to real alignment gaps + honest mitigation strategies
2. Begin **Phase B (Feynman Loop):** Ask me to explain ONE verified achievement in plain words without reading the resume, then WAIT for my answer.
3. Audit my reply for vague filler, jargon, or overclaiming vs `FACT_DATABASE`, ask one edge-case pushback question, and emit `[MASTERED]` only when all 3 accuracy criteria pass.
