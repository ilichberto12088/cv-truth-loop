---
name: 02-tailor-resume
description: Generate a single-column ATS-safe tailored resume (Google XYZ) and 250-350 word cover letter strictly from verified E1-E3 facts.
agent: edit
---
Execute **Generation** of `CV-Truth-Loop` following `AGENTS.md` and `prompts/02_ats_generator_xyz.md`:

Inputs needed:
- Verified `FACT_DATABASE` (`CAN_USE = YES` only) and `VOICE_PROFILE`
- Target job description, target language (`ES | EN`), tone (`CORPORATE | CLINICAL | EXECUTIVE`), and length (`1 page | max 2 pages`)

Rules:
1. Apply Google XYZ structure using only `E1–E3` facts. Tag unverified metrics `[VALIDAR METRICA]` instead of inventing numbers.
2. Perform Senior Recruiter `<10s` triage: identify the Top 5 missing JD keywords (strictly split Verified `E1–E3` integrated naturally vs Unverified listed separately) and 3 hiring-manager `<10s` red flags with fixes.
3. Enforce single-column ATS Markdown compatible with `scripts/md_to_ats_docx.py` (`# Name`, `## Standard Heading`, `### Organization | Location | Dates` + next-line `**Job Title**`, `- bullet`). Zero tables, zero skill bars, zero emojis.
4. Ban clichés (`results-oriented`, `team player`, `synergy`, `delve`, `tapestry`).
5. Deliver in order: Senior `<10s` Diagnosis + Objective Coverage (`X/Y`) + ATS Risk (`Low | Medium | High`) + Top 5 Missing Keywords + 3 Red Flags, Alignment Map, Rewritten XYZ Experience + Unconfirmed Keywords list, 3 Headline Options, Clean ATS Markdown Draft, and Cover Letter (`250–350` words).
