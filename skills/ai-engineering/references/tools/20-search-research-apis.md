# Search / research APIs (for agents)

> From model-landscape.md §20. [V] = provider pricing/docs; [U] = secondary.

## Trigger
An agent needs live web results, citations, or a multi-step research report — not a model, but a tool the model calls.

## Pick by scenario

### Willing to pay: Tavily / Exa (AI-native search), Serper (cheapest), deep-research APIs
- **Tavily**: signup https://tavily.com , docs https://docs.tavily.com ; pricing https://www.tavily.com/pricing — paid plans from Pro 4,000 credits/mo; `POST https://api.tavily.com/search` [V].
- **Exa**: https://exa.ai , dashboard dashboard.exa.ai; pricing https://exa.ai/pricing — lite search $4/1k requests, fast/auto $7/1k [V]; docs https://exa.ai/docs/reference/search [V].
- **Serper** (cheapest Google SERP): https://serper.dev ; prepaid from ~$1/1k [U]; endpoint `POST https://google.serper.dev/search` [U].
- **Brave Search API**: dashboard https://api-dashboard.search.brave.com ; Search plan $5/1k [U docs]; $5 free credits monthly [V].
- **Perplexity Search API**: console https://www.perplexity.ai/settings/api ; $5/1k requests [U docs.perplexity.ai]; `POST https://api.perplexity.ai/search` [U].
- Deep research (multi-step reports): OpenAI via Responses API + `web_search` tool ($10/1k calls + model tokens) [V platform.openai.com/docs/pricing]; Gemini Deep Research; Perplexity [U].
- Minimal request (Tavily) [V docs.tavily.com]:
```bash
curl -X POST https://api.tavily.com/search \
  -H "Authorization: Bearer $TAVILY_API_KEY" -H "Content-Type: application/json" \
  -d '{"query": "latest EU AI Act GPAI obligations 2026", "max_results": 5}'
```

### Free / local / private: none for live web
- Live web search can't run locally; for closed-domain internal search use your own index + embeddings (card 03) instead [U].

### Free hosted tier
- **Tavily Free plan: 1,000 API credits/month, no credit card** [V tavily.com/pricing].
- **Exa Starter: $10 free credits/month** (≈2,500 lite searches), resets monthly [V exa.ai/pricing].
- **Serper: 2,500 free queries/month** on free tier [U — JS-rendered pricing page; corroborated by Dec-2026 trackers].
- **Brave: $5 free credits/month** [V api-dashboard.search.brave.com]; free query tier (~2,000/mo) reportedly removed Nov 2026 [U].
- Google Gemini API web grounding: **5,000 free search requests/month** (Gemini 3+ models), then $14/1,000 [V ai.google.dev/gemini-api/docs/pricing].

## Edge uses
- Agent research loops (LangChain deep-research on Tavily): https://docs.langchain.com/oss/python/deepagents/deep-research [V]; open-source deep-research agent zoo on Exa: https://exa.ai/blog/open-source-deep-research-agents [V]
- Lead generation / B2B enrichment (Exa agent skill → ranked lead lists + CSV): https://github.com/exa-labs/agent-skills [V]
- Fact-checking pipelines (claim extraction → evidence retrieval → verdict): https://parallel.ai/articles/ai-fact-checking-api [U]
- Price monitoring / dynamic repricing agents pulling JS-rendered SERPs several times a day: https://apiserpent.com/blog/price-monitoring-serp-api [U]
- Automated literature review with attribution (STORM and 2026 survey): https://arxiv.org/html/2506.12594v1 [U]

## When NOT to use
One-shot factual lookup — a plain search API is ~100x cheaper than a deep-research report [U]; closed internal domains — use your own vector index [U].
