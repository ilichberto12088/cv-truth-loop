# Ecosistema Total de Documentos: Word (M365 Copilot), Google Docs, Pandoc y `python-docx`

Este documento estandariza el uso de editores y generadores para que ningún archivo pierda su estructura **ATS de 1 sola columna** al pasar de Markdown a Word, Google Docs o PDF.

---

## 1. Microsoft Word con Microsoft 365 Copilot (`Task + Context + Constraints + Grounding Source`)

Copilot en Word responde mejor cuando recibe instrucciones acotadas con formato explícito y una fuente de respaldo (`/[NombreArchivo.docx]` o texto pegado), evitando que reestructure el documento en columnas o tablas decorativas.

### Prompt Word A — Adaptar CV dentro de Word manteniendo 1 Columna
> Copia y pega en el panel lateral de **Copilot en Word** (o usando `Draft with Copilot`):

```text
TASK: Rewrite ONLY the selected Professional Summary and Experience bullets in this Word document to align with the job description pasted below.
CONTEXT: I am applying for [JOB TITLE] at [COMPANY]. Base every claim exclusively on /[Master_Resume.docx] (or the facts already present in this document).
CONSTRAINTS:
- Keep strict single-column layout. Do NOT insert tables, text boxes, icons, columns, emojis, or floating shapes.
- Keep all contact details in the main document body (never move them into the Word Header or Footer).
- Use native Word "Heading 2" style for standard section titles (Professional Summary, Core Skills, Professional Experience, Education, Certifications, Languages).
- Follow Google XYZ impact structure without inventing numbers; if a metric is absent in the grounding file, insert [VALIDAR METRICA].
- Preserve exact employment dates, job titles, employers, and degree years.
JOB DESCRIPTION:
[PASTE TARGET JOB DESCRIPTION HERE]
```

### Prompt Word B — Auditoría rápida Anti-Slop en Word (`Draft / Review`)
```text
TASK: Review the active document and list any generic clichés (e.g., "results-oriented", "team player", "synergy"), unsupported metrics, or inconsistent date formats.
CONSTRAINTS: Do NOT rewrite yet. Output a table in chat with columns: [Section | Issue Found | Exact Fix Suggestion | Verification Needed]. Wait for my confirmation before editing.
```

---

## 2. Google Docs (+ Gemini en Workspace)

1. Usa los **estilos nativos de Google Docs** (`Título 1` / `Heading 1` para Nombre, `Título 2` / `Heading 2` para secciones estándar, `Texto normal` y viñetas estándar).
2. **Nunca uses "Insertar -> Tabla" para dividir habilidades o fechas en dos columnas** (muchos parsers ATS leen primero toda la columna izquierda y luego la derecha, mezclando fechas con skills). Usa alineación simple en la misma línea (`Cargo — Empresa | Ciudad, Estado | MM/YYYY – MM/YYYY`).
3. Para validar cómo lee un ATS tu Google Doc:
   - Descarga como **Texto sin formato (`.txt`)** o **Microsoft Word (`.docx`)**.
   - Pasa el `.docx` por `markitdown mi_cv.docx` y verifica que tu nombre, contacto, cargos, fechas y bullets aparezcan en el orden exacto de arriba hacia abajo.

---

## 3. Pandoc con Plantilla Corporativa (`--reference-doc`)

Si ya tienes un `.docx` corporativo limpio con tu tipografía (`Calibri` o `Arial`, márgenes `0.65–0.75 in`, sin tablas ni cajas), úsalo como plantilla de estilos para Pandoc:

```bash
# 1. Convierte Markdown ATS-Safe a Word heredando fuentes y estilos de reference.docx
pandoc templates/resume_ats_template.md -o output_cv.docx --reference-doc=reference.docx

# 2. Audita el resultado en texto plano con MarkItDown (Microsoft)
markitdown output_cv.docx > output_cv_plaintext.txt
```

---

## 4. Pipeline Determinista Incluido (`python-docx` + `markitdown`)

Para máxima reproducibilidad en GitHub, CI/CD o local sin abrir procesadores gráficos:

```bash
python3 scripts/md_to_ats_docx.py templates/resume_ats_template.md --output output_cv.docx --verify-ats
```

Este script:
- Construye un `.docx` estrictamente de **1 columna**.
- Mapea `#` -> Título de Nombre en cuerpo principal, `##` -> `Heading 1` nativo de Word (con `keep_with_next`), `###` -> encabezado de rol, y `-` -> viñetas nativas `'List Bullet'`.
- Audita automáticamente el `.docx` generado comprobando `0` tablas, `0` cuadros de texto (`txbxContent`), `0` dibujos flotantes, `0` texto atrapado en Header/Footer y lectura limpia línea por línea mediante `MarkItDown`.
