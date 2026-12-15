# Prompt 08 — Unified Corporate Portrait Template (`0–10` Scale, Base `4/10`)

> **Use Case:** Multimodal image-editing prompt (Gemini Imagen, ChatGPT Images, Flux/Kontext) anchored to a real photograph of the candidate for LinkedIn or portfolios. *(ATS Advisory: in US, Canadian, and UK corporate hiring, keep photos out of resume files submitted to ATS platforms; use them on LinkedIn instead.)*

## Official Retouching Intensity Scale (`Recommended Base: 4/10`)
- **`0–2`:** Virtually unretouched; minimal technical exposure/white-balance correction only.
- **`3`:** Very natural; minor blemish cleanup and light balancing.
- **`4` (Recommended Level):** Balanced skin tone, moderate under-eye and shine reduction, crisp lighting and sharpness while keeping **pores, expression lines, and natural skin texture clearly visible**.
- **`5`:** Noticeable professional polish, still reasonably natural.
- **`6`:** Visible retouching (not recommended for clinical or sober executive profiles).
- **`7–8`:** Heavy aesthetic/beauty filtering; begins distorting natural likeness.
- **`9–10`:** Aggressive transformation; **prohibited** for LinkedIn, resumes, or corporate headshots.

## Measurable Visual Integrity KPIs
- **Maximum Retouching:** `4/10`.
- **Identity Fidelity:** `100%` preservation of facial structure, apparent age, skin tone, hairline, and permanent marks.
- **Aspect Ratio:** `4:5` (LinkedIn / Web) or `3:4` (local CV markets requiring a photo).

---

```text
[MODE / PRESET]: {{LINKEDIN_CORPORATE_4_5 | STUDIO_45DEG_4_5 | LOCAL_CV_PORTRAIT_3_4 | BACKGROUND_CLEANUP}}
[RETOUCHING INTENSITY]: 4/10 (recommended baseline: balanced skin tone, moderate reduction of harsh shine and under-eye shadows, improved clarity and lighting while preserving natural pores, skin texture, expression lines, and authentic facial asymmetries).

[POSITIVE PROMPT — 4 LAYERS]:
{{Style: Clean studio or modern corporate photorealistic headshot}}, strictly anchored to the attached reference photograph as the sole source of facial identity (preserve exact bone structure, apparent age, skin tone, natural expression, hairline, eyeglasses if worn, and permanent facial characteristics without alteration). Vertical head-and-upper-chest framing in {{4:5 | 3:4}} aspect ratio, upright natural posture, calm confident eye contact, and tailored professional or smart-casual attire in solid neutral tones without distracting logos. Shot on a full-frame camera with an 85mm portrait lens at f/4, crisp focus on both eyes, soft diffused key light at 45 degrees, gentle fill light eliminating harsh shadows, and subtle hair separation light against a softly blurred neutral background (light warm gray or soft beige).

[UNIFIED NEGATIVE PROMPT]:
3d render, illustration, painting, CGI, extreme HDR, airbrushed, plastic skin, waxy skin, heavy retouching level 7-10, beautification filter, artificial symmetry, de-aged face, enlarged eyes, overly whitened artificial teeth, altered facial anatomy, extra fingers, deformed hands, harsh direct flash, cutout white halo, oversaturated colors, text, watermark, cropped head.
```
