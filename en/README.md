# CV-Truth-Loop (`Truth > ATS Risk > Style`)

[![Multi-AI Compatible](https://img.shields.io/badge/AI-ChatGPT%20%7C%20Copilot%20%7C%20Gemini%20%7C%20Claude-blue)](#cross-platform-compatibility)
[![ATS Safe](https://img.shields.io/badge/ATS-Single%20Column%20%26%20Verified-success)](#document-generation--editing-ecosystem)
[![Zero Fabrication](https://img.shields.io/badge/Policy-Zero%20Fabrication%20(E1--E3)-critical)](#governing-hierarchy--evidence-levels)

> **Language:** **English Edition** | [Edición en Español](../README.md)

A modular, measurable, **zero-fabrication** agentic workflow for tailoring, auditing, formatting, and exporting resumes (CVs), cover letters, and active interview preparation with strict factual verification (`E1–E6`), native compatibility across major Applicant Tracking Systems (Workday, Greenhouse, Lever, iCIMS, Oracle Recruiting, SAP SuccessFactors, and Eightfold), and full cross-platform support for **ChatGPT**, **GitHub Copilot**, **Microsoft 365 Copilot (Word)**, **Google Docs / Gemini**, **Antigravity**, and **Claude**.

> [!IMPORTANT]
> **Privacy & Security Boundary (HIPAA / PII):** Never paste protected health information (PHI), Social Security numbers (SSNs), financial credentials, or confidential third-party records into public chat interfaces or models without an active Enterprise/BAA agreement. Redact sensitive identifiers as `[REDACTED]` before starting the loop.

---

## Governing Hierarchy & Evidence Levels

Every decision in this ecosystem follows an immutable priority order:

$$
\text{TRUTH (Accuracy)} \;>\; \text{ATS RISK (Parsing Integrity)} \;>\; \text{STYLE (Writing Polish)}
$$

No prompt or AI assistant may invent job titles, employers, dates, metrics, software tools, or credentials. Every material claim must be classified before drafting:

| Level | Definition | Permitted in Final Resume? |
| :--- | :--- | :--- |
| **`E1`** | Backed by a direct official source (verified master resume, license, degree, or employment record) | Yes |
| **`E2`** | Consistently corroborated across two or more candidate-supplied documents | Yes |
| **`E3`** | Single-source fact explicitly confirmed by the candidate | Yes |
| **`E4`** | Plausible or inferred, but lacking direct documentation | No — flagged as `[VALIDATE DATA]` |
| **`E5`** | Contradiction across sources (e.g., conflicting dates, titles, or locations) | No — halts at `HUMAN_GATE` |
| **`E6`** | Unsupported metric or claim with zero evidentiary basis | No — removed or flagged `[VALIDATE METRIC]` |

---

## Loop Architecture (`max_iterations = 3`)

```mermaid
flowchart LR
    A["01 Fact-Lock & Voice Profile"] --> B{"Human Gate: E4-E6?"}
    B -- "Yes" --> H["Candidate Confirms Real Facts"]
    H --> A
    B -- "No (100% E1-E3)" --> C["02 ATS Generator (XYZ + Anti-Slop)"]
    C --> D1["03 Authenticity Auditor"]
    C --> D2["04 ATS Auditor (8 Layers)"]
    C --> D3["05 Integrity Auditor E1-E6"]
    D1 & D2 & D3 --> G{"06 Final QC Gate (max 3 loops)"}
    G -- "FAIL_RETRY (iter < 3)" --> C
    G -- "FAIL_HUMAN_GATE" --> H
    G -- "FINAL QC PASSED" --> OUT["Render 1-Column .docx + MarkItDown Check + 07 Feynman"]
```

---

## Modular Prompts & Measurable KPIs

Each stage is isolated into a standalone prompt structured with a 6+2 anatomy (`ROLE`, `PARAMETERS`, `CONTEXT`, `CONSTRAINTS`, `STOP_CONDITIONS`, `OUTPUT_FORMAT`) and binary pass/fail gates:

| # | File | Purpose | Measurable KPI / Stop Condition |
| :---: | :--- | :--- | :--- |
| `00` | [00_orchestrator_loop.md](prompts/00_orchestrator_loop.md) | State machine & loop controller | `max_iterations <= 3`; stagnation detector (halts after 2 identical cycles) |
| `01` | [01_fact_lock_and_voice.md](prompts/01_fact_lock_and_voice.md) | Extracts `FACT_DATABASE` & `VOICE_PROFILE` | `100%` of claims classified `E1–E6`; `0` invented metrics; `3` human writing samples analyzed |
| `02` | [02_ats_generator_xyz.md](prompts/02_ats_generator_xyz.md) | Senior triage (<10s), Google XYZ resume & cover letter | Top 5 missing keywords split `E1–E3` vs unverified; 3 `<10s` red flags; `250–350` word letter; objective `X/Y` coverage |
| `03` | [03_authenticity_and_antislop_auditor.md](prompts/03_authenticity_and_antislop_auditor.md) | Audits semantic drift & false-positive risk | `0%` semantic drift; `0` detector-evasion tricks; `STRONG/ACCEPTABLE/VERIFY/REMOVE` matrix |
| `04` | [04_ats_parsing_and_matching_auditor.md](prompts/04_ats_parsing_and_matching_auditor.md) | 8-layer ATS parsing & Plain-Text check | ATS Risk (`Low \| Medium \| High`); `0` tables/text boxes; strict Keyword Groups A/B/C |
| `05` | [05_integrity_e1_e6_auditor.md](prompts/05_integrity_e1_e6_auditor.md) | Cross-source coherence (Resume / LinkedIn / Form) | `0` unresolved date/title conflicts; `INTERVIEW READY` rating per bullet |
| `06` | [06_final_qc_gate_and_export.md](prompts/06_final_qc_gate_and_export.md) | 17-point quality gate before `.docx` export | `0` `[VALIDATE ...]` markers remaining; binary `FINAL QC PASSED`; 6-step Post-Upload Checklist |
| `07` | [07_interview_onepager_and_feynman.md](prompts/07_interview_onepager_and_feynman.md) | 5-min 1-page study sheet + Feynman drill | Emits `[MASTERED]` only on `100%` factual accuracy and solid edge-case defense |
| `08` | [08_portrait_prompt_4_10.md](prompts/08_portrait_prompt_4_10.md) | Realistic corporate headshot (`0–10` scale) | Strict `4/10` retouching cap; preserves real skin texture & identity; unified negative prompt |
| `09` | [09_master_visual_formatting_standard.md](prompts/09_master_visual_formatting_standard.md) | Executive visual formatting pass (`#1F3A5F` / `#2F5D62`) | `0` content changes; `0` tables/shapes; ATS-safe right-aligned tab stops; 10-point Visual QC |

---

## Cross-Platform Compatibility

### 1. ChatGPT (Web / Desktop / Projects)
ChatGPT enforces strict character ceilings (`5,000` characters for Global Custom Instructions and approximately `8,000` characters for ChatGPT Project Instructions). Pre-trimmed adapters are ready to paste cleanly:
- **Global Custom Instructions:** [chatgpt/CUSTOM_INSTRUCTIONS.md](chatgpt/CUSTOM_INSTRUCTIONS.md) (`< 4,500` chars).
- **Project Instructions:** [chatgpt/PROJECT_INSTRUCTIONS.md](chatgpt/PROJECT_INSTRUCTIONS.md) (`< 7,500` chars).
- Upload your master resume and credentials to **Project Files**, then run prompts `01` through `09` turn by turn.

### 2. GitHub Copilot (VS Code / JetBrains / GitHub.com)
- **Repository-wide instructions:** [.github/copilot-instructions.md](../.github/copilot-instructions.md).
- **Reusable `.prompt.md` files (invoke via `#prompt:`):**
  - [01-fact-lock.prompt.md](../.github/prompts/01-fact-lock.prompt.md)
  - [02-tailor-resume.prompt.md](../.github/prompts/02-tailor-resume.prompt.md)
  - [03-audit-qc.prompt.md](../.github/prompts/03-audit-qc.prompt.md)
  - [04-interview-feynman.prompt.md](../.github/prompts/04-interview-feynman.prompt.md)
  - [05-visual-format.prompt.md](../.github/prompts/05-visual-format.prompt.md)

### 3. Google Antigravity, Gemini & Claude
- **Universal agent rules:** [AGENTS.md](../AGENTS.md) and [GEMINI.md](../GEMINI.md).
- **Native progressive-disclosure skill:** [.agents/skills/cv-truth-loop/SKILL.md](../.agents/skills/cv-truth-loop/SKILL.md).

---

## Document Generation & Editing Ecosystem

Follow [docs_ecosystem/WORD_COPILOT_AND_GOOGLE_DOCS_GUIDE.md](docs_ecosystem/WORD_COPILOT_AND_GOOGLE_DOCS_GUIDE.md) and [docs_ecosystem/MASTER_VISUAL_FORMATTING_STANDARD.md](docs_ecosystem/MASTER_VISUAL_FORMATTING_STANDARD.md), or run the deterministic CLI pipeline from the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Executive Serif theme (Snell Roundhand 28pt Name + Goudy Old Style 11pt/14.5pt) + MarkItDown ATS check
python3 scripts/md_to_ats_docx.py templates/resume_ats_template.md --output output_cv.docx --theme executive --verify-ats

# Cross-OS Universal theme (Georgia + Calibri — recommended when uploading editable .docx files to corporate ATS)
python3 scripts/md_to_ats_docx.py templates/resume_ats_template.md --output output_cv_universal.docx --theme universal --verify-ats
```

Or render via **Pandoc** with a clean single-column corporate template:

```bash
pandoc templates/resume_ats_template.md -o output_cv.docx --reference-doc=reference.docx
markitdown output_cv.docx > output_cv_plaintext.txt
```
