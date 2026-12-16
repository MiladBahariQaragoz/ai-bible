# Card: RAG libraries (retrieval over the user's documents)

**Trigger:** user has documents (PDFs, docs, tickets, code) and wants an LLM to answer questions grounded in them — "chat with my files".

**First question — do you need a library at all?** If the corpus fits in the model's context window, just paste it (long-context models now ace needle-in-a-haystack [U]; Anthropic's own guidance favors context engineering over pre-indexing for bounded sets [U] anthropic.com engineering blog). **Hosted no-code wins when:** non-technical user, no infra, free tier is fine → NotebookLM (notebooklm.google.com [U]). **A plain script wins when:** small static corpus, few queries — embed once with any vector lib and cosine-rank in numpy. Reach for a RAG stack when the corpus is too big for the window, needs freshness, or needs permission-filtered retrieval with citations.

## Pick by scenario

| Scenario | Pick | Why | License | Maturity (GitHub/PyPI, 2026-12-16) | Docs |
|---|---|---|---|---|---|
| Beginner / no-code | NotebookLM (hosted, free tier); self-hosted alt: RAGFlow WebUI | Upload files → cited chat, zero code | Google ToS / Apache-2.0 | ragflow 95.6k★ · v1.1.0 (2026-12-07) [V] | ragflow.io/docs/dev [V] |
| Python prototype | LlamaIndex | `SimpleDirectoryReader` → `VectorStoreIndex` → query engine in 5 lines | MIT | run-llama/llama_index 53.3k★ · v0.14.26 (2026-11-13) [V] | docs.llamaindex.ai/en/latest/getting_started/starter_example/ [V] |
| Production | Haystack 3.x (deepset) | Explicit pipelines, retrievers, evals; Enterprise Platform for managed hosting | Apache-2.0 (Enterprise paid) | deepset-ai/haystack 27.3k★ · v3.6.0 (2026-12-10) [V] | docs.haystack.deepset.ai/docs/get_started [V] |
| TypeScript | LangChain.js (or Mastra's RAG) | Same retriever ecosystem as Python; Vercel AI SDK alternative | MIT | langchain-ai/langchain 150.9k★ · v1.7.0 (2026-12-15) [V] | docs.langchain.com/oss/python/langchain/retrieval [V] |
| Fully local / private | **Chroma (embedded) + default ONNX MiniLM-L6-v2 — tested below** | In-process, on-disk, no server, no API key, CPU-only | Apache-2.0 | chroma-core/chroma 29.9k★ · v1.5.9 [V] | docs.trychroma.com/docs/overview/introduction [V] |
| Cheapest | pgvector on Postgres you already run (else Chroma in-process) | No new infra, no per-query fees | PostgreSQL / Apache-2.0 | pgvector/pgvector 24.0k★ · PyPI v0.5.1 [V] | github.com/pgvector/pgvector [V] |

**Minimal examples (from official docs):**
```python
# LlamaIndex — pip install llama-index
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
index = VectorStoreIndex.from_documents(SimpleDirectoryReader("data").load_data())
print(index.as_query_engine().query("What did the author do?"))
```
```python
# Haystack 3.x — pip install haystack-ai  (InMemoryBM25 + prompt + generator Pipeline)
from haystack import Pipeline
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever
from haystack.components.builders import PromptBuilder
from haystack.components.generators.chat import OpenAIChatGenerator
pipe = Pipeline()
pipe.add_component("retriever", InMemoryBM25Retriever(document_store=...))
# connect retriever -> prompt -> generator, then pipe.run({...})
```
```python
# Chroma (fully local, tested) — pip install chromadb "tokenizers<1.0"
import chromadb
client = chromadb.PersistentClient(path="./chroma_db")   # disk, no server
col = client.get_or_create_collection("demo")
col.add(documents=["...", "..."], ids=["1", "2"])          # default EF = ONNX MiniLM-L6-v2 on CPU
print(col.query(query_texts=["your question"], n_results=1)["documents"])
```
```sql
-- pgvector — CREATE EXTENSION vector; then:
SELECT id, embedding <-> '[3,1,2]' AS distance FROM items ORDER BY distance LIMIT 5;
```

**Tested end-to-end (fully-local pick), 2026-12-16:** fresh venv (Python 3.14.4) in this folder, `pip install chromadb`, 3 small text files in `cards/rag-local-test/docs/`, retrieval only, no LLM, no API keys. Real output (`cards/rag-local-test/output.txt`):
```
indexed 3 docs: ['doc1', 'doc2', 'doc3']
Q: Which tool runs in the terminal and can edit code?
  -> doc1 (distance=1.0451): A coding agent runs in the terminal...
Q: Which database needs no server process and stores data on disk?
  -> doc2 (distance=1.2650): LanceDB is an embedded vector database...
Q: Which store returns the nearest neighbors by vector distance?
  -> doc3 (distance=0.9630): Chroma is an open-source embedding database...
EXIT=0
```
**tested 2026-12-16: works** — all 3 queries retrieved the correct doc. Caveat found by the test: with latest `tokenizers` 1.0.0 the default embedding function crashes (`AttributeError: 'tokenizers.Tokenizer' object has no attribute 'enable_truncation'`); pin `tokenizers<1.0` (installed 0.23.3) and it runs. Reproduce: `python3 -m venv .venv-ragtest && .venv-ragtest/bin/pip install chromadb "tokenizers<1.0" && .venv-ragtest/bin/python cards/rag-local-test/test_rag.py`.

**Also current in 2026:** parsers — Docling (docling-project/docling 72.1k★, MIT, v2.159.1 2026-12-16 [V], docling-project.github.io/docling [V]) is the de-facto PDF/Office→Markdown step in front of any RAG; vector DBs — Qdrant 36.1k★ Apache-2.0 v1.20.4 (embedded/edge modes, qdrant.tech/documentation/quickstart [V]), LanceDB 12.1k★ Apache-2.0 v0.42.1 (embedded columnar, lancedb.github.io/lancedb [V]), Milvus 46.9k★ Apache-2.0 [V]; all-in-one — txtai 13.9k★ Apache-2.0 v9.15.0 (neuml.github.io/txtai [V]); graph RAG — LightRAG 41.2k★ MIT v1.5.9rc2 [V], Microsoft GraphRAG 37.1k★ MIT v3.3.0 [V]; hosted — OpenAI File Search in Responses API [U] platform.openai.com/docs/guides/tools-file-search, Vertex AI RAG Engine [U] cloud.google.com/vertex-ai/generative-ai/docs/rag-overview, Azure AI Search (agentic retrieval GA 2026-10 [U]) learn.microsoft.com/azure/search, Pinecone [U] docs.pinecone.io.

## Edge uses (non-obvious builds, 2025-2026)

- Legal contracts — LegalBench-RAG / CUAD-style structured retrieval [U] (legal-RAG surveys on arxiv).
- Scientific literature QA over arXiv/PubMed; 128-study RAG survey [U] arxiv.org/abs/2508.06401.
- Multimodal doc RAG — ColPali/ColQwen2 late-interaction visual retrieval + Docling for tables [U] (2026 multimodal-RAG guides).
- Graph RAG on private enterprise corpora — LightRAG/GraphRAG [V repos above].
- Agentic / self-correcting RAG — iterative retrieval via LangGraph/CrewAI; Search-R1-style RL retrieval [U] (2026 trend roundups).
- Code-repo "RAG" increasingly replaced by grep/ls-based agents (Claude Code pattern) [U].

## Known pain points (from real user reports)

- **Chunking hell:** same docs + same model, different chunking → completely different answers; fixed-size chunks break tables/code; no eval = flying blind [U] r/Rag; header-aware chunking bug github.com/run-llama/llama_index/issues/21213 [U].
- **Retrieval quality:** retriever confidently returns nothing relevant, or semantically close but factually wrong passages [U] r/Rag.
- **Eval difficulty:** RAGAS / DeepEval / LLM-judges disagree; judges saturate near 1.0 [U] (2026 study via ResearchGate).
- **Cost:** per-ingest embedding API calls; self-hosted infra ≈ $1k/mo at $100/h [U] gigarag.com pricing comparison.
- **Breaking changes:** LangChain v1 deleted deprecated APIs (`create_agent` replaces `create_react_agent`) [U] docs.langchain.com migration guide; Chroma 1.x silently ignores old `metadata={"hnsw:space":...}` config [U]; **dependency drift broke Chroma's default embedder with tokenizers 1.0 — found in our own test above [V]**.
- **"RAG is dead" debate:** million-token contexts make plain long-context competitive for small corpora [U] news.ycombinator.com/item?id=48809354.

## When NOT to use RAG

- Corpus fits in the context window (or a bounded subset does) — stuff it and prompt; accuracy degrades with context long before the window fills ("context rot") [U] Chroma context-rot report / ajayk.sh/blog/rag-vs-long-context-vs-fine-tuning-2026.
- One-off questions over a handful of docs — no index needed.
- You need exact recall of a specific fact — retrieval can miss it; use full-text search (BM25) or hybrid.
- Use RAG when: corpus too big for context, needs freshness, permission-filtered access, or citation-grade grounding.

---
*[V] = verified 2026-12-16 by opening the official doc/GitHub repo, querying api.github.com / pypi.org, or running the local test above. [U] = secondhand (snippets, blogs, Reddit/HN); re-verify before quoting.*
