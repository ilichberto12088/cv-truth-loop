---
name: 01-fact-lock
description: Run Stage 0 Fact-Lock (E1-E6) and extract a 6-line VOICE_PROFILE from the candidate's master documents and 3 human writing samples.
agent: ask
---
Execute **Stage 0** of `CV-Truth-Loop` following `AGENTS.md` and `prompts/01_fact_lock_and_voice.md`:

1. Read the master resume, verified credentials, and 3 human-written writing samples supplied via `#file:` or chat.
2. Build `FACT_DATABASE` classifying every job, title, employer, date, city, license, tool, and metric with Evidence (`E1–E6`), Status (`VERIFIED | SUPPORTED | NEEDS_VERIFICATION | CONFLICT | DO_NOT_USE`), and `CAN_USE (YES | NO)`.
3. Extract a 6-line `VOICE_PROFILE` from the human writing samples (without copying content).
4. Never infer missing months, certifications, or numbers; tag any gap strictly with `[VALIDAR METRICA]`, `[VALIDAR DATO]`, `[VALIDAR TECNOLOGIA]`, or `[VALIDAR ALCANCE]`.
5. Output `FACT_DATABASE`, `VOICE_PROFILE`, and `HUMAN_GATE_REQUIRED (TRUE | FALSE)` with exact closed questions if `TRUE`.
