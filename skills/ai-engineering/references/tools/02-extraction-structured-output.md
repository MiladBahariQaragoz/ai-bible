# Extraction & structured output (GLiNER-style, doc parsing)

> From model-landscape.md §2. [V] = provider docs / repo / HF blog; [U] = secondary.

## Trigger
You need entities, fields, or JSON out of unstructured text/PDFs/images with a schema you already know — instead of prompting a chat LLM and parsing its output.

## Pick by scenario

### Willing to pay: Mistral OCR API (documents) / frontier API with native JSON-schema mode (text)
- Mistral: console https://console.mistral.ai , keys in console [V docs.mistral.ai]; OCR model `mistral-ocr-latest`, endpoint `POST https://api.mistral.ai/v1/ocr` [V docs.mistral.ai]; Mistral Moderation/Embed from $0.10/M [V docs.mistral.ai/inference/pricing].
- Any frontier API now enforces JSON Schema natively (Mistral `response_format`, OpenAI/Anthropic/Google structured outputs) — use it as the paid fallback for free-form extraction.
- Minimal request [V docs.mistral.ai]:
```bash
curl https://api.mistral.ai/v1/chat/completions \
  -H "Authorization: Bearer $MISTRAL_API_KEY" -H "Content-Type: application/json" \
  -d '{"model": "mistral-small-latest", "messages": [{"role": "user", "content": "Extract JSON {invoice_id, total} from: ..."}],
       "response_format": {"type": "json_object"}}'
```

### Free / local / private: GLiNER2 (zero-shot, schema-driven) — TESTED
- License: MIT-style open release via `pip install gliner2` (Fastino AI; repo https://github.com/fastino-ai/GLiNER2 , PyPI https://pypi.org/project/gliner2/) [V]. CPU-first, no GPU required [V PyPI description].
- Hardware: base model ~0.5B → runs on CPU, <2 GB RAM. Download ~0.5–1 GB.
- Setup + minimal code:
```bash
pip install "gliner2[local]"   # local profile pulls torch+transformers
```
```python
from gliner2 import GLiNER2
extractor = GLiNER2.from_pretrained("fastino/gliner2-base-v1")
print(extractor.extract_entities(
    "Apple CEO Tim Cook announced the iPhone 17 in Cupertino on September 9, 2026.",
    ["company", "person", "product", "location", "date"]))
```
- **Tested 2026-12-16 in fresh venv (Python 3.14, torch 2.9.0+cpu — note: torch ≥2.10 removes torch.jit.script and breaks DeBERTa backbones; transformers 4.57.6): works**, real output:
```
{'entities': {'company': ['Apple'], 'person': ['Tim Cook'], 'product': ['iPhone 17'], 'location': ['Cupertino'], 'date': ['September 9, 2026']}}
```
- Doc/PDF pipeline: **Docling** (IBM, Apache 2.0) — `pip install docling` [V pypi.org/project/docling, docling-project.github.io/docling], with NuExtract for template extraction and **Granite-Docling-258M / V2 (500M/2B)** for end-to-end page→structure [V huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models, ibm.com/new/announcements/granite-docling-end-to-end-document-conversion].
- Constrained decoding libs (Guidance, Outlines, LMQL, XGrammar — default in vLLM/SGLang) when you must use a regular LLM [U].

### Free hosted tier
- OpenRouter `:free` models with `response_format`/structured outputs (https://openrouter.ai/collections/free-models) [V]; Hugging Face serverless inference for small HF models (free-tier credits required for some) [V huggingface.co/pricing].

## Edge uses
- Legal contract clause extraction (parties, SLAs, terms) via schema-driven extraction: https://unstract.com/blog/ai-legal-document-data-extraction-processing/ [U]; https://github.com/t-bendet/contract-clause-extractor [U]; https://www.llamaindex.ai/blog/extract-contract-metadata [U]
- Invoice / bank-statement PDF → transaction JSON at scale: https://medium.com/@animakit/document-extraction-with-docling-514496f77d31 [U]; https://www.reddit.com/r/MachineLearning/comments/1nbisbw/d_how_to_automate_parsing_of_bank_statement_pdfs/ [U]
- Synthetic training data from schemas to distill small extractors (NVIDIA first-party guide): https://developer.nvidia.com/blog/how-to-build-license-compliant-synthetic-data-pipelines-for-ai-model-distillation/ [V]
- Scraping → knowledge-graph edges with schema-conformant output: https://fastino.ai/blog/gliner2-5-span-free-information-extraction [U]; HN: https://news.ycombinator.com/item?id=47266736 [U]

## When NOT to use
Layout-heavy long PDFs where a doc model (Granite Docling) is the better pick; or when the schema isn't known upfront — then a chat LLM with JSON mode is fine [V/U].
