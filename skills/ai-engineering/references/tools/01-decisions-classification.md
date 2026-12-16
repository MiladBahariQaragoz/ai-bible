# Decisions & classification ("System One" / typed decision models)

> From model-landscape.md §1 (compiled 2026-12-16). [V] = provider docs / model card / first-party announcement; [U] = secondary sources only.

## Trigger
The task is a typed decision — yes/no, fixed choice, or a score — over a block of state (routing, triage, moderation gates, verification, prioritisation), not generated prose.

## Pick by scenario

### Willing to pay: TypeSafe Jev (best-in-category "System One" API)
- Access: signup/console at https://console.typesafe.ai ; API keys at https://console.typesafe.ai/keys ; docs https://docs.typesafe.ai/models and https://docs.typesafe.ai/api [V]. Model IDs `jev-latest` / `jev-1.14` [V].
- Price: **$0.042 per 1M input tokens, output tokens free**; 64k per request / 32k per question; question types Choice / Score / Noul / Box; text + images [V typesafe.ai/pricing, docs.typesafe.ai/models].
- Minimal request [V docs.typesafe.ai/api]:
```bash
curl https://api.typesafe.ai/v1/systemone \
  -H "Authorization: Bearer $TYPESAFE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "jev-latest", "state": "User asks for a refund on order 12345, shipped 40 days ago.",
       "questions": {"is_urgent": {"type": "noul", "instructions": "Is this urgent?"}}}'
```
- Big-lab alternative: **Microsoft-Decision-1.1** in Microsoft Foundry — portal https://ai.azure.com (Model catalog; keys under resource → "Keys and endpoint") [V learn.microsoft.com]; **$0.042/M input tokens Global Standard, output free**, 32k context [V azure pricing]; endpoint `POST <your-foundry-endpoint>/providers/microsoft/v1/systemone` with `"model": "<deployment-name>"` [V]. Hosted-only, no self-host [V].

### Free / local / private: Liquid open d1 family (self-hosted decision models)
- Models: `d1-2B` (1.9B), `d1-omni-2B` (2.2B, text+image), `d1-omni-600M` (587M) — open weights on Hugging Face (LiquidAI), docs https://docs.liquid.ai/lfm/models/decision-models [V]; HF blog https://huggingface.co/blog/LiquidAI/open-d1 [V]. License: Apache-2.0 per model cards [U — confirm on each HF card].
- Hardware: 600M runs on CPU in seconds; 2B needs ~4–8 GB RAM (CPU-ok, slow) or any small GPU. No paid anything required.
- Setup + minimal code:
```bash
pip install transformers torch   # CPU torch: pip install torch --index-url https://download.pytorch.org/whl/cpu
```
```python
from transformers import AutoModelForCausalLM, AutoTokenizer   # via Liquid d1 inference code in docs.liquid.ai
# UNTESTED 2026-12-16: d1 loading code not run; follow docs.liquid.ai before relying on it
tok = AutoTokenizer.from_pretrained("LiquidAI/d1-omni-600M")
model = AutoModelForCausalLM.from_pretrained("LiquidAI/d1-omni-600M")  # CPU ok
```
- Zero-shot fallback (no decision model needed): NLI classifier `facebook/bart-large-mnli` (~1.6 GB, CPU-ok). **Tested 2026-12-16 in fresh venv (torch 2.9.0+cpu, transformers 4.57.6, Python 3.14): works** — `pipeline("zero-shot-classification", model="facebook/bart-large-mnli")` on "Our support team will contact you within 24 hours about the refund." with labels [billing question, technical support, angry customer] returned `billing question: 0.554, angry customer: 0.316, technical support: 0.130`.

### Free hosted tier
- OpenRouter free models (IDs ending `:free`, e.g. a free Decider model) at https://openrouter.ai/collections/free-models — $0, ~50 req/day on free plan [V openrouter.ai/docs/pricing].
- Liquid AI gives **$2 free credit to every new Console organization** (console.liquid.ai) [V liquid.ai/pricing].

## Edge uses
- Agent tool-choice as a typed decision instead of paying a frontier LLM for routing — AWS "hybrid agents" pattern (decider chooses, LLM reasons): https://dev.to/aws/cut-ai-agent-token-costs-with-decision-models-for-tool-selection-2320 [U]
- Moderation triage gate with calibrated probability as escalation threshold (one early builder triaged 1,700 emails for $0.18): https://flowtivity.ai/blog/jev-use-cases-vs-text-output-llms/ [U]
- Model routing / cascade control: replace "ask an expensive model which model to use" with a calibrated Choice output: https://www.explainx.ai/blog/top-10-jev-typesafe-ai-use-cases-2026 [U]
- Decision-model variant for computer use (UI actions as typed decisions, Show HN): https://news.ycombinator.com/item?id=49767564 [U]
- Cheap classifier inside LLM-eval pipelines instead of LLM-as-judge on every sample: https://arize.com/blog/decision-models-cut-llm-evaluation-costs/ [U]
- On-device omnimodal decisions with Liquid's open d1 (8 ms edge inference, zero output tokens): https://www.liquid.ai/blog/d1-open [V]

## When NOT to use
The user needs a free-form explanation, rationale, or novel text — decision models generate no text by design [V docs.typesafe.ai]. Also skip when labels change constantly at scale — a small fine-tune wins [U].
