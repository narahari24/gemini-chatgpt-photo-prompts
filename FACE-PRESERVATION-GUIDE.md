# Face Preservation & Prompt Engineering Guide for Gemini and ChatGPT

One of the most common problems when editing personal selfies in **Google Gemini** or **ChatGPT** is "identity drift"—where the AI changes your jawline, skin tone, or hairstyle into a generic model's face.

Full visual examples for every technique below are available at **[https://promptpins.in/](https://promptpins.in/)**.

---

## 1. The 3-Line Identity-Lock Opener

Always start photo-editing prompts with strict preservation instructions before describing the scene:

```text
Use the uploaded reference photo as the sole facial identity source. Preserve my exact facial proportions, eye shape, nose, hairline, and natural skin tone without beautifying, smoothing, slimming, or altering my face. Keep realistic pores and natural skin texture.
```

---

## 2. Choose the Right Aspect Ratio Flag

| Use Case | Aspect Ratio | Where to Use |
| :--- | :--- | :--- |
| Instagram Feed / Portrait | `--ar 4:5` or `--ar 3:4` | [Portrait Prompts](https://promptpins.in/category/portrait/) |
| WhatsApp Status / Reels / Shorts | `--ar 9:16` | [Trending Reels Prompts](https://promptpins.in/prompts/?sort=trending) |
| Profile Pictures (DP) | `--ar 1:1` | [Custom Name Templates](https://promptpins.in/templates/) |
| Cinematic / Desktop / YouTube | `--ar 16:9` | [Cinematic Prompts](https://promptpins.in/category/cinematic/) |

---

## 3. Fixing Misspelled Custom Names or Dates (`2027`, Names)

1. Put custom text inside **single quotes in UPPERCASE** (e.g., `'HAPPY NEW YEAR 2027'`, `'AARAV'`).
2. Keep names short (4–10 letters work best).
3. If one letter renders poorly in Gemini or ChatGPT, send a direct follow-up message in the same thread:
   > *"Keep the face, outfit, background, and lighting completely identical, and fix only the glowing text so it clearly spells 'HAPPY NEW YEAR 2027'."*

---

## 4. Browse Tested Prompts by Category
- **Boys:** [AI Photo Prompts for Boys](https://promptpins.in/collection/ai-photo-prompts-for-boys/)
- **Girls:** [AI Photo Prompts for Girls](https://promptpins.in/collection/ai-photo-prompts-for-girls/)
- **Couples:** [Couple AI Photo Prompts](https://promptpins.in/collection/couple-ai-photo-prompts/)
- **Hindi + English Gallery:** [https://promptpins.in/prompts/](https://promptpins.in/prompts/)
