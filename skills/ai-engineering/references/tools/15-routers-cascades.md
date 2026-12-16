# Routers / cascades (model routing)

> From model-landscape.md §15. [V] = paper/repo; [U] = secondary.

## Trigger
A production system calls multiple models and you want per-query routing to the cheapest model that still passes — instead of sending everything to the flagship.

## Pick by scenario

### Willing to pay: hosted router services / OpenRouter auto-routing
- OpenRouter model routing (`"model": "openrouter/auto"`) picks a model per request; pricing = per-model [V openrouter.ai/docs]; hosted router vendors (Martian, others) [U].

### Free / local / private: open router / cascade implementations
- **RouteLLM** (LMSYS, ICLR 2025): BERT-scale pre-call router, ~85% cost cut at 95% GPT-4 quality [V/U github.com/lm-sys/RouteLLM]; **FrugalGPT**: sequential cheap-first cascades, up to 98% cost reduction [V arxiv.org/abs/2305.05176]; **RouteLMT** (2026, in-model LoRA probing) [U arxiv.org/html/2603.04445v2].
- Hardware: router itself is BERT-scale — CPU-ok, adds ~10–50 ms.
- Setup + minimal code:
```bash
pip install routellm   # github.com/lm-sys/RouteLLM
# train router on your own query logs with routellm's training scripts, then:
```
```python
from routellm.routers import BertRouter  # example API per repo README
router = BertRouter.load("routellm/gpt-4o-claude-...")  # pretrained router configs in repo
model = router.route("this query", threshold=0.5)  # pick cheap vs strong
```
- DIY cascade (no library): call the cheap model, escalate on low confidence / verifier fail.

### Free hosted tier
- OpenRouter `auto` + `:free` fallback models [V]; vLLM/SGLang built-in routing for self-hosted fleets [U].

## Edge uses
- Production cost routing benchmarked (RouteLLM vs embedding routers vs verifier cascades): https://www.llms.blog/posts/model-routing-and-cascades-in-production-comparing-routellm-frugalgpt-embedding-classifiers-and-verifier-cascades [U]
- "When should a small model ask for help" escalation policies: https://alphasignal.ai/tutorial/when-a-small-model-should-ask-for-help-llm-cascades [U]
- Agent traffic routing (simple tool calls → small models, failures → flagship): https://www.channel.tel/blog/llm-model-routing-cascade-production-agents [U]
- Carbon-aware routing (shift inference to cleanest grid regions/times, −30–50% emissions): https://arxiv.org/pdf/2605.11603 [V]; https://arxiv.org/html/2608.06188 [V]
- Latency/cost/quality SLO router as a standard 2026 service pattern: https://www.truefoundry.com/blog/llm-routing-cost-quality-aware-model-selection [U]

## When NOT to use
Single-model deployments; latency-critical tails — cascades add tail latency [U]; tasks where the small model's failure is silent and unverifiable [U].
