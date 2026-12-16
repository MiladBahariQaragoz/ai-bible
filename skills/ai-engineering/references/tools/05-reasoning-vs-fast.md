# Reasoning vs fast models (tiered effort)

> From model-landscape.md §5. [V] = provider docs; [U] = secondary.

## Trigger
You are choosing which tier of a frontier family (or which open model) to run for a given request — high-volume simple paths vs verifiable multi-step work.

## Pick by scenario

### Willing to pay: fast tier of a frontier family + per-request effort dial
- Rule of thumb 2026: every frontier lab ships a fast and a reasoning model per family with an effort dial (minimal→extreme) [U]. Use fast for extraction, formatting, simple Q&A, high-volume paths; reasoning for verifiable high-value multi-step work [U].
- OpenAI: `POST https://api.openai.com/v1/responses`, reasoning effort param per request; pricing page https://platform.openai.com/docs/pricing — e.g. GPT-5.6 Luna $0.20/$1.20 per 1M vs Sol $4/$20 per 1M [V]; reasoning guide https://developers.openai.com/api/docs/guides/reasoning [V]. Keys: https://platform.openai.com/api-keys [V].
- Google: Gemini `thinkingBudget` / thinking level in `generationConfig`; pricing https://ai.google.dev/gemini-api/docs/pricing [V]; free tier in AI Studio (https://aistudio.google.com, key at /app/apikey) [V].
- Anthropic: extended thinking toggle; Haiku 4.5 $1/$5 per 1M vs Opus-class reasoning tiers, https://platform.claude.com/docs/en/about-claude/pricing [V]; console https://console.anthropic.com [V].
- Minimal request (OpenAI-compatible):
```bash
curl https://api.openai.com/v1/responses \
  -H "Authorization: Bearer $OPENAI_API_KEY" -H "Content-Type: application/json" \
  -d '{"model": "gpt-5.6-luna", "input": "...", "reasoning": {"effort": "low"}}'
```

### Free / local / private: open reasoning models with a thinking toggle
- DeepSeek R1 distills (Apache-2.0/MIT) and Qwen3 with `enable_thinking` toggle — run locally via Ollama (`ollama pull deepseek-r1:1.5b`, `ollama pull qwen3:4b`) [U licenses; V ollama.com]. Hardware: 1.5–8B CPU-ok; 32B+ needs GPU.
- SLM fast path locally: see card 04 (SmolLM3, LFM2.5).

### Free hosted tier
- OpenRouter `:free` models with low-effort settings [V]; Google AI Studio free tier rate-limited, no card [V]; NVIDIA build.nvidia.com free trial endpoints [V build.nvidia.com/llms.txt].

## Edge uses
- Fast model drafts, reasoning model verifies (verification-aware speculative decoding for multi-step reasoning): https://arxiv.org/abs/2604.15244 [U]
- Weak-vs-strong verification loops — cheap checks inside the loop, strong/human outside ("When to Trust the Cheap Check"): https://arxiv.org/abs/2602.17633 [U]
- Speculative decoding in production (draft-and-verify 2–3x latency cut, identical output distribution; NVIDIA co-design post): https://developer.nvidia.com/blog/co-designing-ai-models-using-speculative-decoding-for-faster-llm-inference/ [V]
- Three-tier cost cascades in production (fast handles ~62% of traffic; one client cut spend $38K→$15.2K/mo, −60%): https://yashbogam.me/ai/model-routing-cascades [U]; HN cost-per-task thread: https://news.ycombinator.com/item?id=49535586 [U]

## When NOT to use
Simple lookups, latency-sensitive UX, or cost-sensitive bulk paths → use the fast tier, not reasoning; reasoning models carry higher latency and marginal cost typically $0.05–2/request [U].
