# Master Visual Formatting Standard (Verified ATS Specification)

Este estándar define la identidad visual ejecutiva de todos los currículums generados por **CV-Truth-Loop**, garantizando coherencia estética entre variantes y seguridad total frente a parsers ATS.

## 1. Paleta Oficial (Sobria y Ejecutiva)

| Rol Visual | Color HEX | Aplicación |
| :--- | :---: | :--- |
| **Primary Navy** | `#1F3A5F` | Exclusivamente Nombre completo del candidato (`28 pt`) |
| **Petroleum Blue** | `#2F5D62` | Encabezados principales de sección (`14.5 pt Bold`) |
| **Body Text** | `#000000` | Título profesional, contacto y todo el cuerpo del documento (`11 pt`) |
| **Section Divider** | `#D9D9D9` | Línea inferior sutil de párrafo (`w:pBdr`) bajo cada encabezado |

---

## 2. Verificación Técnica de Fuentes y Alineación ATS

### A. Alineación a la derecha sin tablas (`Right-Aligned Tab Stop`)
- **Problema común:** Muchos CVs usan tablas invisibles de 2 columnas para poner la empresa a la izquierda y las fechas a la derecha. Parsers como Workday o iCIMS pueden aplanar la tabla fuera de orden.
- **Solución verificada:** El estándar utiliza un **tabulador derecho (`WD_TAB_ALIGNMENT.RIGHT`)** en el margen derecho de un párrafo normal de Word (`Organization Name\tLocation | Dates`). En el XML del `.docx` y en lectura de texto plano (`markitdown`), permanece en una sola línea continua lineal sin tablas.

### B. Líneas divisorias sin cajas ni formas gráficas
- **Solución verificada:** Se aplica un borde inferior nativo de párrafo (`w:pBdr -> w:bottom`, color `#D9D9D9`) sobre cada `Heading 1`. No se insertan figuras, `shapes` ni cuadros de texto.

### C. Nota Verificada sobre Fuentes (`executive` vs `universal`)
| Aspecto | Modo `--theme executive` (Estándar Solicitado) | Modo `--theme universal` (Recomendación Cross-OS) |
| :--- | :--- | :--- |
| **Nombre (`28 pt`)** | `Snell Roundhand` (elegante/caligráfica) | `Georgia` Bold (serif clásica 100% nativa Win/Mac) |
| **Encabezados y Cuerpo (`14.5 pt` / `11 pt`)** | `Goudy Old Style` | `Georgia` (encabezados) + `Calibri` (cuerpo legible) |
| **Compatibilidad Windows / ATS OCR** | `Snell Roundhand` no viene preinstalada en Windows y puede causar sustitución de fuente al abrir `.docx` o pérdida en OCR antiguos. `Goudy Old Style` tiene trazos finos. | `100%` preinstalada y verificada en Windows, macOS, Microsoft Word, Google Docs y parsers Workday / Greenhouse / iCIMS. |
| **Cuándo usar cada uno** | Úsalo cuando exportes a **PDF limpio** desde macOS Word o cuando desees exactamente esta firma estética. | Úsalo cuando el portal exija subir archivo **`.docx` editable** a sistemas ATS corporativos. |

---

## 3. Jerarquía Obligatoria de Secciones

1. **Encabezado Principal (Cuerpo del documento, centrado):** Nombre (`28 pt`, `#1F3A5F`), Título profesional + Ciudad/Teléfono/Email/LinkedIn (`11 pt`, `#000000`).
2. `PROFESSIONAL SUMMARY`
3. `CORE COMPETENCIES`
4. `PROFESSIONAL EXPERIENCE` (por cada cargo: **Organization** `\t` `Location | Dates`, nueva línea **Job Title** en negrita, bullets uniformes con alineación izquierda)
5. `MEDICAL INTERNSHIP` *(incluir cuando aplique al perfil médico/clínico)*
6. `EDUCATION` *(con año exacto de graduación)*
7. `LICENSES, CERTIFICATIONS, LANGUAGES, TECHNOLOGY & CLINICAL SKILLS` *(o separadas limpiamente en `LICENSES & CERTIFICATIONS`, `LANGUAGES`, `TECHNOLOGY & CLINICAL SKILLS`)*
