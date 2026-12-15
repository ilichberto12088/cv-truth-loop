# Prompt 08 — Plantilla Unificada de Retrato Profesional (`Escala 4/10`)

> **Uso:** Úsalo en generadores/editores de imagen multimodales (Gemini Imagen, ChatGPT Images, Flux/Kontext) a partir de una fotografía real del candidato para LinkedIn o portafolios. *(Nota ATS: en EE. UU., Canadá y Reino Unido evita incluir fotografía dentro del `.docx`/`.pdf` subido a ATS; úsala en LinkedIn).*

## Escala Oficial de Intensidad de Retoque (`Base recomendada: 4/10`)
- **`0–2`:** Casi sin retoque; correcciones técnicas mínimas (exposición/balance de blancos).
- **`3`:** Muy natural; pequeñas imperfecciones y corrección sutil de luz.
- **`4` (Nivel Recomendado):** Piel más equilibrada, ojeras y brillos moderados, mejor luz y nitidez, pero **poros, líneas de expresión y textura real claramente visibles**.
- **`5`:** Pulido profesional perceptible, todavía razonablemente natural.
- **`6`:** Retoque evidente (no recomendado para perfiles clínicos o ejecutivos sobrios).
- **`7–8`:** Estético/beauty fuerte; empieza a perder naturalidad e identidad real.
- **`9–10`:** Transformación intensa; **prohibido** para LinkedIn, CV o retrato corporativo.

## KPIs Medibles de Autenticidad Visual
- **Retoque máximo:** `4/10`.
- **Fidelidad de identidad:** `100%` conservación de estructura facial, edad aparente, tono de piel, línea del cabello y marcas permanentes.
- **Relación de aspecto:** `4:5` (LinkedIn / Web) o `3:4` (CV donde el mercado local exija foto).

---

```text
[MODO / PRESET]: {{LINKEDIN_CORPORATE_4_5 | STUDIO_45DEG_4_5 | LOCAL_CV_PORTRAIT_3_4 | BACKGROUND_CLEANUP}}
[INTENSIDAD DE RETOQUE]: 4/10 (nivel base recomendado: piel equilibrada, reducción moderada de ojeras y brillos, mejor luz y nitidez manteniendo poros, textura natural de la piel, líneas de expresión y asimetrías reales claramente visibles).

[PROMPT POSITIVO — 4 CAPAS]:
{{Estilo: Retrato fotográfico fotorrealista corporativo / de estudio limpio}}, utilizando estrictamente la fotografía de referencia adjunta como única fuente de identidad (mantener sin alteraciones la estructura ósea facial, edad real aparente, tono de piel, sonrisa/expresión natural, línea del cabello, gafas si aplica y marcas permanentes). Encuadre vertical de cabeza y parte superior del torso con relación de aspecto {{4:5 | 3:4}}, postura erguida natural, contacto visual directo sereno y profesional, vestimenta formal o smart-casual en tonos neutros sólidos sin logos llamativos. Capturado en cámara full-frame con lente retrato 85mm a f/4, foco nítido en ambos ojos, luz principal suave difusa a 45 grados, relleno sutil sin sombras duras y luz discreta de separación sobre fondo neutro (gris claro suave o beige cálido) discretamente desenfocado.

[NEGATIVE PROMPT ÚNICO]:
3d render, illustration, painting, CGI, HDR extreme, airbrushed, plastic skin, waxy skin, heavy retouching level 7-10, beautification filter, artificial symmetry, de-aged face, enlarged eyes, whitened artificial teeth, altered facial anatomy, extra fingers, deformed hands, harsh direct flash, cutout white halo, oversaturated, text, watermark, cropped head.
```
