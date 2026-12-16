# Translation (dedicated MT models)

> From model-landscape.md §12. [V] = provider repo/blog; [U] = secondary.

## Trigger
Text needs to move between languages — documents, UI strings, subtitles, low-resource languages — and a general chat LLM is overkill or worse.

## Pick by scenario

### Willing to pay: DeepL API (best European-language quality in many benchmarks)
- Console https://www.deepl.com/pro-api ; **free API tier: 500,000 characters/month**, paid from $6.99/mo-equivalent plans [V deepl.com docs/pricing]; endpoint `POST https://api-free.deepl.com/v2/translate` (free) / `https://api.deepl.com/v2/translate` (pro) [V developers.deepl.com].
- Google Cloud Translation v3: `POST https://translation.googleapis.com/language/translate/v3/projects/...:translateText` [V cloud.google.com/translate/docs].
- Minimal request (DeepL free) [V developers.deepl.com]:
```bash
curl https://api-free.deepl.com/v2/translate \
  -H "Authorization: DeepL-Auth-Key $DEEPL_AUTH_KEY" \
  -d text="Bonjour le monde" -d target_lang=EN
```

### Free / local / private: NLLB-200 / OPUS-MT / MADLAD-400
- **NLLB-200** (Meta, 200 languages incl. low-resource; fine-tuned variants beat GPT-4o on some academic pairs) [V ai.meta.com/blog/nllb-200-high-quality-machine-translation]; distilled 600M ~1.2 GB runs on CPU. **MADLAD-400** (400+ languages) [U]; **OPUS-MT** (1,500+ pairs, Helsinki-NLP) — tiny per-pair models, on-device via OPUS-MT-app [V github.com/Helsinki-NLP/OPUS-MT-app]; **SeamlessM4T v2**, **TowerInstruct**, **Hy-MT2** [U].
- Hardware: OPUS-MT per-pair ~300 MB CPU-ok; NLLB-200 distilled 600M ~1.2 GB CPU-ok; large NLLB/MADLAD need GPU.
- Setup + minimal code:
```bash
pip install transformers torch   # CPU torch via download.pytorch.org/whl/cpu
```
```python
from transformers import pipeline
tr = pipeline("translation", model="Helsinki-NLP/opus-mt-fr-en")
print(tr("Bonjour le monde"))
```

### Free hosted tier
- DeepL free API 500k chars/mo [V]; LibreTranslate public instances (rate-limited, privacy caveats) [U]; OpenRouter `:free` models for ad-hoc translation [V].

## Edge uses
- Low-resource language preservation (NLLB-200 fine-tuned for Formosan languages): https://huggingface.co/blog/FormosanBank/nllb-200-mt [V]
- Indie game localization into 12+ languages with MT + human post-editing: https://www.strayspark.studio/blog/ai-game-localization-indie-developers [U]; https://www.gridly.com/blog/ai-translation-game-localization/ [U]
- Fully offline on-device translation (Bergamot/marian; Jetson Nano speech→translate→speech chain): https://github.com/Helsinki-NLP/OPUS-MT-app [V]; https://github.com/juebae/speech-translation_edge_device [U]
- Live subtitle / stream translation pipelines for broadcast: https://www.syncwords.com/blog/one-live-feed-many-languages/ [U]

## When NOT to use
Low-resource + domain adaptation where a fine-tuned frontier LLM wins [U]; real-time speech translation → use speech-translation models (card 07), not text MT [U].
