# Embeddings & rerankers (RAG / search)

> From model-landscape.md §3. [V] = provider pricing/docs; [U] = secondary.

## Trigger
You are building retrieval (RAG, semantic search, hybrid search, dedup, code search) and need vectors and/or a second-stage reranker — not a chat completion.

## Pick by scenario

### Willing to pay: Voyage AI (best paid embeddings per MTEB coverage) + rerank
- Access: dashboard https://dashboard.voyageai.com [U]; docs https://docs.voyageai.com [V].
- Price: **voyage-4-large $0.12 / 1M tokens** (voyage-4 $0.06, voyage-4-lite $0.02); rerank-3 $0.05/M, rerank-3-lite $0.02/M; voyage-multimodal-3.5 $0.12/M text, $0.60/M image [V docs.voyageai.com/docs/pricing].
- Minimal request [V docs]:
```bash
curl https://api.voyageai.com/v1/embeddings \
  -H "Authorization: Bearer $VOYAGE_API_KEY" -H "Content-Type: application/json" \
  -d '{"model": "voyage-4-large", "input": ["your text here"]}'
```
- Alternatives: Cohere embed-v4.0 $0.12/M text tokens [U cohere.com/pricing], rerank via `POST https://api.cohere.ai/v2/rerank` [V docs.cohere.com]; Jina embeddings v3 ~$0.02/M [U jina.ai/api-dashboard/pricing].
- Free tier at Voyage: **first 200M tokens free** per account for voyage-4 family + rerank-3 [V pricing page].

### Free / local / private: open embeddings + reranker — TESTED
- License: `all-MiniLM-L6-v2` Apache-2.0 (small, CPU); bigger open picks: **Qwen3-Embedding-8B** (Apache 2.0, #1 open on RTEB Nov 2026 [U]); rerankers **BGE-Reranker-v2-M3** or **mxbai-rerank-v2** (Apache 2.0) [V mixedbread.com/blog/mxbai-rerank-v2]; SigLIP 2 for image+text [U].
- Hardware: MiniLM ~90 MB, CPU; 8B embedding needs ~8–16 GB VRAM or CPU (slow).
- Setup + minimal code:
```bash
pip install -U sentence-transformers   # [V sbert.net/docs/installation]
```
```python
from sentence_transformers import SentenceTransformer, util
m = SentenceTransformer("all-MiniLM-L6-v2")
e = m.encode(["A cat sits on the mat", "A feline rests on the rug", "Quantum computing uses qubits"])
print(util.cos_sim(e[0], e[1]), util.cos_sim(e[0], e[2]))
```
- **Tested 2026-12-16 in fresh venv (sentence-transformers 3.4.1, torch 2.9.0+cpu): works**, real output: `emb shape: (3, 384)` / `sim(cat, feline): 0.571` / `sim(cat, quantum): -0.011`.

### Free hosted tier
- **Jina embeddings v4 is free via the API** (base model is non-commercial licensed); free tier 100 RPM / 100K TPM [V jina.ai/embeddings FAQ, jina.ai/api-dashboard].
- OpenRouter `:free` embedding models [V]; Hugging Face serverless inference (CPU) for small models [V huggingface.co/pricing].

## Edge uses
- Semantic dedup of training/RAG corpora (SemDeDup) — NVIDIA NeMo Curator first-party pipeline: https://docs.nvidia.com/nemo/curator/curate-text/process-data/deduplication/semdedup [V]; bug-report dedup model choice writeup: https://dev.to/alexbudanov/how-i-chose-an-embedding-model-for-bug-report-deduplication-1lgb [U]
- Legal e-discovery hybrid retrieval (BM25 + vectors + cross-encoder, because citations like "13 CFR 121.103" defeat pure semantics): https://www.vaquill.ai/blog/hybrid-semantic-search-legal-corpus [U]; Harvey fine-tuning retrieval for legal: https://www.harvey.ai/blog/fine-tuning-retrieval-models-for-legal-research [U]
- Hybrid search as production RAG default (BM25+dense+RRF+rerank; Anthropic-reported top-20 failure cuts of 49%/67%): https://cubitrek.com/blog/hybrid-search-optimization-how-bm25-and-dense-vector-retrieval-work-together-for-superior-ai-search [U]; HN 5M-doc lessons: https://news.ycombinator.com/item?id=45645349 [U]
- Personal knowledge bases / local "second brain" on local embeddings: https://github.com/eugeniughelbur/obsidian-second-brain [U]
- Agentic video search with multimodal embeddings (voyage-multimodal-3.5, one vector space for text+image+video): https://www.mongodb.com/company/blog/technical/build-agentic-video-search-system-voyage-ai-mongodb-anthropic [U]; announcement https://blog.voyageai.com/2026/01/15/voyage-multimodal-3-5/ [V]

## When NOT to use
Tiny one-off lookups where keyword search suffices; pure-text retrieval should use text-specialised embeddings, not multimodal ones [U]. Rerank only when you have >~100 candidates or precision matters — single-stage embedding retrieval is fine below that [U].
