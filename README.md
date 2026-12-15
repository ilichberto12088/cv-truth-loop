# CV-Truth-Loop (`Truth > ATS Risk > Style`)

[![Multi-AI Compatible](https://img.shields.io/badge/AI-ChatGPT%20%7C%20Copilot%20%7C%20Gemini%20%7C%20Claude-blue)](#compatibilidad-multi-plataforma)
[![ATS Safe](https://img.shields.io/badge/ATS-Single%20Column%20%26%20Verified-success)](#ecosistema-de-edici%C3%B3n-y-generaci%C3%B3n-de-documentos)
[![Zero Fabrication](https://img.shields.io/badge/Policy-Zero%20Fabrication%20(E1--E3)-critical)](#regla-rectora-y-niveles-de-evidencia)

> **Idioma / Language:** **Edición en Español** | [English Edition](en/README.md)

Sistema agéntico modular, medible y **Zero-Fabrication** para adaptar, auditar y exportar currículums (CV), cartas de presentación y preparación activa de entrevistas con verificación estricta de hechos (`E1–E6`), compatibilidad nativa con parsers ATS (Workday, Greenhouse, Lever, iCIMS, Oracle, SAP, Eightfold) y soporte completo para **ChatGPT**, **GitHub Copilot**, **Microsoft 365 Copilot (Word)**, **Google Docs / Gemini**, **Antigravity** y **Claude**.

> [!IMPORTANT]
> **Privacidad y Seguridad (HIPAA / PII Boundary):** Nunca pegues información médica protegida de pacientes (PHI), números de seguro social (SSN), identificadores bancarios ni datos confidenciales de empleadores en chats públicos o modelos sin acuerdo BAA/Enterprise. Sustituye datos sensibles por marcadores (`[REDACTED]`) antes de iniciar el bucle.

---

## Regla Rectora y Niveles de Evidencia

La jerarquía de decisión del ecosistema es innegociable:

$$
\text{TRUTH (Veracidad)} \;>\; \text{ATS RISK (Riesgo de Parsing)} \;>\; \text{STYLE (Estilo)}
$$

Ningún agente o prompt puede inventar cargos, fechas, empleadores, métricas, herramientas ni certificaciones. Cada afirmación se clasifica antes de redactar:

| Nivel | Significado | ¿Permitido en el CV final? |
| :--- | :--- | :--- |
| **`E1`** | Respaldado por documento directo (CV maestro verificado, certificado oficial, carta laboral) | Sí |
| **`E2`** | Confirmado de forma consistente en múltiples fuentes del candidato | Sí |
| **`E3`** | Fuente única directa declarada explícitamente por el candidato | Sí |
| **`E4`** | Plausible o inferido, pero sin confirmación documental | No — pasa a `[VALIDAR DATO]` |
| **`E5`** | Contradicción entre fechas, títulos, ubicación o alcance entre fuentes | No — bloquea en `HUMAN_GATE` |
| **`E6`** | Métrica o afirmación sin respaldo alguno | No — se elimina o se marca `[VALIDAR METRICA]` |

---

## Arquitectura del Bucle (`max_iterations = 3`)

```mermaid
flowchart LR
    A["01 Fact-Lock & Voice Profile"] --> B{"Human Gate: E4-E6?"}
    B -- "Sí" --> H["Candidato confirma datos reales"]
    H --> A
    B -- "No (100% E1-E3)" --> C["02 Generador ATS (XYZ + Anti-Slop)"]
    C --> D1["03 Auditor Autenticidad"]
    C --> D2["04 Auditor ATS (8 Capas)"]
    C --> D3["05 Auditor Integridad E1-E6"]
    D1 & D2 & D3 --> G{"06 Final QC Gate (max 3 ciclos)"}
    G -- "FAIL_RETRY (iter < 3)" --> C
    G -- "FAIL_HUMAN_GATE" --> H
    G -- "FINAL QC PASSED" --> OUT["Render .docx 1-Columna + MarkItDown Check + 07 Feynman"]
```

---

## Sub-Prompts Modulares y KPIs Medibles

Cada etapa está separada en un prompt independiente bajo anatomía **6+2** (`ROLE`, `PARAMETERS`, `CONTEXT`, `CONSTRAINTS`, `STOP_CONDITIONS`, `OUTPUT_FORMAT`) con criterios binarios de aceptación:

| # | Archivo | Propósito | KPI Medible / Condición de Parada |
| :---: | :--- | :--- | :--- |
| `00` | [00_orchestrator_loop.md](prompts/00_orchestrator_loop.md) | Máquina de estados y control de iteraciones | `max_iterations <= 3`, detector de estancamiento (2 ciclos repetidos = STOP) |
| `01` | [01_fact_lock_and_voice.md](prompts/01_fact_lock_and_voice.md) | Extrae `FACT_DATABASE` y `VOICE_PROFILE` | `100%` de hechos etiquetados `E1–E6`; `0` métricas inventadas; `3` muestras humanas analizadas |
| `02` | [02_ats_generator_xyz.md](prompts/02_ats_generator_xyz.md) | Redacta CV (ES/EN) + Carta (`250–350` pal.) | Fórmula Google XYZ; `0` clichés de lista negra; `1–2` págs; cobertura objetiva `X/Y` |
| `03` | [03_authenticity_and_antislop_auditor.md](prompts/03_authenticity_and_antislop_auditor.md) | Audita *semantic drift* y falsos positivos | `0%` deriva semántica; `0` tácticas de evasión; tabla `STRONG/ACCEPTABLE/VERIFY/REMOVE` |
| `04` | [04_ats_parsing_and_matching_auditor.md](prompts/04_ats_parsing_and_matching_auditor.md) | Auditoría ATS de 8 capas + *Plain-Text Check* | Riesgo ATS (`Low \| Medium \| High`); `0` tablas/cajas; separación estricta Grupos A/B/C |
| `05` | [05_integrity_e1_e6_auditor.md](prompts/05_integrity_e1_e6_auditor.md) | Coherencia entre CV, LinkedIn y formulario | `0` contradicciones de fechas/títulos; tabla `INTERVIEW READY` por logro |
| `06` | [06_final_qc_gate_and_export.md](prompts/06_final_qc_gate_and_export.md) | Gate de 17 puntos antes de generar `.docx` | `0` marcas `[VALIDAR]`; veredicto `FINAL QC PASSED`; Checklist Post-Upload |
| `07` | [07_interview_onepager_and_feynman.md](prompts/07_interview_onepager_and_feynman.md) | One-Pager (5 min) + Simulador Feynman inverso | Emite `[MASTERED]` solo tras precisión fáctica `100%` y respuesta sólida a caso límite |
| `08` | [08_portrait_prompt_4_10.md](prompts/08_portrait_prompt_4_10.md) | Retrato corporativo realista (LinkedIn / CV) | Retoque estricto `4/10` (escala `0–10`); conserva rasgos reales; Negative Prompt único |
| `09` | [09_master_visual_formatting_standard.md](prompts/09_master_visual_formatting_standard.md) | Pasada visual ejecutiva (`#1F3A5F` / `#2F5D62`) sin tablas | `0` alteraciones de contenido; `0` tablas/cajas; tabulador derecho ATS-safe; QC Visual 10 pts |

---

## Compatibilidad Multi-Plataforma

### 1. ChatGPT (Web / Desktop / Projects)
ChatGPT impone límites estrictos de caracteres (~`5,000` caracteres en Custom Instructions globales y ~`8,000` caracteres en Instrucciones de Proyecto). Por eso este repositorio incluye adaptadores recortados y listos para copiar y pegar sin errores de guardado:
- **Custom Instructions globales:** [chatgpt/CUSTOM_INSTRUCTIONS.md](chatgpt/CUSTOM_INSTRUCTIONS.md) (`< 4,500` caracteres).
- **ChatGPT Project Instructions:** [chatgpt/PROJECT_INSTRUCTIONS.md](chatgpt/PROJECT_INSTRUCTIONS.md) (`< 7,500` caracteres).
- Sube tu CV maestro y certificados a **Project Files**, y ejecuta los archivos de `prompts/01...` a `prompts/07...` por turnos en la conversación.

### 2. GitHub Copilot (VS Code / JetBrains / GitHub.com)
- **Reglas globales del repositorio:** [.github/copilot-instructions.md](.github/copilot-instructions.md).
- **Prompts reutilizables (`.prompt.md`):** Invócalos directamente en Copilot Chat con `#prompt:`:
  - [.github/prompts/01-fact-lock.prompt.md](.github/prompts/01-fact-lock.prompt.md)
  - [.github/prompts/02-tailor-resume.prompt.md](.github/prompts/02-tailor-resume.prompt.md)
  - [.github/prompts/03-audit-qc.prompt.md](.github/prompts/03-audit-qc.prompt.md)
  - [.github/prompts/04-interview-feynman.prompt.md](.github/prompts/04-interview-feynman.prompt.md)

### 3. Google Antigravity, Gemini & Claude Code
- **Gobernanza universal:** [AGENTS.md](AGENTS.md) y [GEMINI.md](GEMINI.md).
- **Skill nativa (Progressive Disclosure):** [.agents/skills/cv-truth-loop/SKILL.md](.agents/skills/cv-truth-loop/SKILL.md).

---

## Ecosistema de Edición y Generación de Documentos

Un CV perfecto en contenido puede ser rechazado si usa tablas de 2 columnas, cuadros de texto flotantes o encabezados gráficos. Sigue la guía [docs_ecosystem/WORD_COPILOT_AND_GOOGLE_DOCS_GUIDE.md](docs_ecosystem/WORD_COPILOT_AND_GOOGLE_DOCS_GUIDE.md) o utiliza el pipeline determinista incluido:

### Opción A — Microsoft Word (Copilot) / Google Docs (Gemini)
- Usa los prompts dedicados de [WORD_COPILOT_AND_GOOGLE_DOCS_GUIDE.md](docs_ecosystem/WORD_COPILOT_AND_GOOGLE_DOCS_GUIDE.md) con estructura `Task + Context + Constraints + Grounding Source` para editar sin perder formato de 1 columna ni estilos nativos (`Heading 1`, `Heading 2`).

### Opción B — Generación Determinista `.docx` + Verificación ATS (`python-docx` + `markitdown`)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Convierte tu CV en Markdown ATS-Safe a Word (.docx) de 1 columna y verifica la extracción Plain-Text
python3 scripts/md_to_ats_docx.py templates/resume_ats_template.md --output output_cv.docx --theme executive --verify-ats

# O usa el preset universal (Georgia + Calibri, 100% nativo en Windows y macOS para subir .docx editable a ATS)
python3 scripts/md_to_ats_docx.py templates/resume_ats_template.md --output output_cv_universal.docx --theme universal --verify-ats
```

### Opción C — Pandoc con Plantilla Corporativa (`--reference-doc`)
```bash
pandoc templates/resume_ats_template.md -o output_cv.docx --reference-doc=reference.docx
```

---

## Estructura del Repositorio

```text
.
├── AGENTS.md                                  # Reglas universales para agentes (Codex, Antigravity, Cursor)
├── GEMINI.md                                  # Adaptador Gemini / Antigravity (@import AGENTS.md)
├── README.md                                  # Documentación principal del ecosistema
├── requirements.txt                           # python-docx + markitdown para generación y check ATS
├── .agents/
│   └── skills/cv-truth-loop/SKILL.md          # Skill nativa con carga progresiva
├── .github/
│   ├── copilot-instructions.md                # Instrucciones globales para GitHub Copilot
│   └── prompts/                               # Archivos .prompt.md invocables con #prompt:
├── chatgpt/
│   ├── CUSTOM_INSTRUCTIONS.md                 # < 4,500 chars (límite global ChatGPT: 5,000)
│   └── PROJECT_INSTRUCTIONS.md                # < 7,500 chars (límite Projects ChatGPT: ~8,000)
├── docs_ecosystem/
│   ├── MASTER_VISUAL_FORMATTING_STANDARD.md   # Paleta #1F3A5F/#2F5D62/#D9D9D9, tab stops y nota Win/Mac
│   └── WORD_COPILOT_AND_GOOGLE_DOCS_GUIDE.md  # Prompts para M365 Copilot (Word), Google Docs y Pandoc
├── prompts/
│   ├── 00_orchestrator_loop.md                # Máquina de estados (max 3 ciclos + estancamiento)
│   ├── 01_fact_lock_and_voice.md              # Stage 0 + E1-E6 + VOICE_PROFILE
│   ├── 02_ats_generator_xyz.md                # Triage Senior (<10s), Top 5 keywords, 3 alertas + XYZ
│   ├── 03_authenticity_and_antislop_auditor.md# Auditoría anti-slop y semantic drift
│   ├── 04_ats_parsing_and_matching_auditor.md # Auditoría ATS de 8 capas + Plain-Text
│   ├── 05_integrity_e1_e6_auditor.md          # Coherencia CV / LinkedIn / Formulario
│   ├── 06_final_qc_gate_and_export.md         # Gate de 17 puntos (FINAL QC PASSED)
│   ├── 07_interview_onepager_and_feynman.md   # Repaso 5 min + Simulador Feynman inverso
│   ├── 08_portrait_prompt_4_10.md             # Plantilla unificada de retrato (escala 0-10, rec 4/10)
│   └── 09_master_visual_formatting_standard.md# Pasada visual ejecutiva 100% ATS-Safe (Formatting Only)
├── scripts/
│   └── md_to_ats_docx.py                      # Conversor 1-columna + auditoría MarkItDown Plain-Text
└── templates/
    └── resume_ats_template.md                 # Plantilla sintética (cero PII) lista para ATS
```
