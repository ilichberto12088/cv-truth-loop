# AGENTS.md — CV-Truth-Loop Governance

This repository implements the **CV-Truth-Loop** (`TRUTH > ATS RISK > STYLE`) across AI assistants, editors, and document generators.

## Non-Negotiable Core Rules
1. **Zero Fabrication (`E1–E3` Only):** Never invent employers, job titles, start/end dates, metrics, certifications, software tools, or populations served. Any unverified or missing data must be flagged verbatim as `[VALIDAR METRICA]`, `[VALIDAR DATO]`, `[VALIDAR TECNOLOGIA]`, or `[VALIDAR ALCANCE]`.
2. **Evidence Classification:**
   - `E1`: Direct verified document (master CV, official license/certificate).
   - `E2`: Corroborated across 2+ candidate documents.
   - `E3`: Single-source fact explicitly confirmed by candidate.
   - `E4–E6`: Plausible/unverified, contradicted, or unsupported -> **STOP at Human Gate**; never ship in final deliverables.
3. **ATS Single-Column Standard & Master Visual System:**
   - Standard headings only (`Professional Summary`, `Core Competencies`, `Professional Experience`, `Medical Internship` when applicable, `Education`, `Licenses, Certifications, Languages, Technology & Clinical Skills`).
   - Single-column layout, reverse chronological order, consistent `MM/YYYY – MM/YYYY` (or `Month YYYY`) dates, and right-aligned tab stops (never 2-column tables) for `Location | Dates`.
   - Palette: `#1F3A5F` (Name), `#2F5D62` (Headings), `#000000` (Body), `#D9D9D9` (Heading bottom border).
   - Forbidden layout elements: tables, text boxes, multi-column sidebars, skill bars, icons, emojis, watermarks, headers/footers containing contact info, and resume photos (unless strictly required in a specific local market).
   - Never fabricate `/100` predictive ATS scores; report objective requirement coverage (`X/Y`) and qualitative ATS risk (`Low | Medium | High`).
4. **Anti-Slop & Authenticity:**
   - Ban generic clichés (`results-oriented`, `team player`, `hardworking`, `synergy`, `delve`, `tapestry`).
   - Do not use detector-evasion tricks (typos, artificial slang, forced noise).
   - Use Google XYZ logic in bullets and reserve natural narrative rhythm strictly for the Cover Letter (`250–350` words).
5. **Bounded Loop & Stagnation Guard:**
   - Maximum revision loops: `3`.
   - If the same `[VALIDAR ...]` item repeats across 2 consecutive loops, halt immediately and request human confirmation.
6. **Privacy / HIPAA Boundary:**
   - Never output or request patient-identifiable data (PHI), SSNs, or confidential third-party credentials. Always sanitize examples before storing files in this repository.
