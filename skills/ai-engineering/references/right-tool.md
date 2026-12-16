# Right tool for the job — not everything needs a chat LLM

Decision table: when a task matches a row, reach for that category instead of calling a chat LLM per item. Model names, licenses and prices live in `current-picks.md` — look them up, don't answer from memory.

| Need | Use instead | When NOT to |
|---|---|---|
| Yes/no, fixed-choice, or scoring decisions at volume (routing, triage, moderation gates, verification) | Typed decision model — returns calibrated probabilities, no text to parse | You need free-form explanation, rationale, or novel text |
| Zero-shot text classification, NER, entity/relation extraction | Small encoder model (GLiNER-style), CPU-friendly | Labels change constantly at scale — use a decision model or small fine-tune |
| Structured extraction from PDFs/images with a known schema | Template-based document parser | Schema not known upfront — free-form extraction |
| End-to-end page → structured data (skip the OCR pipeline) | Compact document-parsing VLM | Handwriting-heavy or degraded scans — dedicated OCR wins |
| Structured/JSON output from a regular LLM | Constrained decoding or native JSON-schema mode | A dedicated small extractor is cheaper and faster (usually) |
| Text embeddings for RAG / semantic search | Embedding model (open or hosted) | Tiny one-off lookups — keyword search may suffice |
| Image+text+doc embeddings | Multimodal embedding model | Pure text retrieval — text-specialised models win |
| Second-stage reranking in RAG | Cross-encoder reranker | <100 candidates, single-stage retrieval — embeddings alone are fine |
| On-device / edge chat and agents | Small on-device model (1–4B, <2 GB RAM) | Frontier reasoning, long-context synthesis, rare knowledge |
| High-volume simple Q&A, formatting, extraction prompts | Fast/cheap tier of a frontier family | Multi-step verifiable reasoning |
| Verifiable, high-value multi-step work | Reasoning tier with an effort dial | Simple lookups, latency-sensitive UX, cost-sensitive bulk |
| Code generation at scale | Code-specialised model | Trivial single-file edits — a fast general model is fine |
| Batch speech → text (ASR) | Dedicated ASR model | Real-time full-duplex conversation — use speech-to-speech |
| Text → speech (TTS) | Small TTS model, CPU-runnable | Production voice cloning needing consent/legal review — hosted API is smoother |
| Real-time voice conversation | Full-duplex speech-to-speech model | Transcription-only or TTS-only pipelines — plain ASR/TTS is cheaper |
| OCR / document parsing | Dedicated OCR model | Simple clean machine-printed text — classic OCR is enough |
| Object detection / instance segmentation | Detection/segmentation model | "Segment anything named in words" — use a text-promptable segmentation model |
| Zero-shot image classification by label | Vision-language embedding model | Fine-grained counting or segmentation |
| Image generation (local) | Open image-generation model | Photoreal brand-critical imagery — hosted still leads |
| Video generation | Video-generation model (open or hosted) | Long narrative video with continuity — hard for all |
| Music / audio generation | Music-generation model | Commercial music at scale without license review |
| Zero-shot time-series forecasting | Time-series foundation model | Tiny single series with strong seasonality — classical ETS/ARIMA often enough |
| Classification/regression on small-medium tables | Tabular foundation model | Millions of rows — GBDTs still competitive; streaming/online learning |
| Translation | Dedicated machine-translation model | Real-time speech — use speech-translation; low-resource domain adaptation where a fine-tuned LLM wins |
| Safety classification of inputs/outputs (incl. prompt injection) | Dedicated guardrail classifier | Adversarial red-teaming at scale — combine with hosted APIs |
| Judging / scoring model outputs (evals) | Small reward/judge model + an eval framework | One-off subjective taste checks — a prompted model may suffice |
| Routing many requests across models | Router or cheap-first cascade | Single-model deployments; latency-critical tails |
| Video understanding / prediction, zero-shot robot planning | World model (JEPA-style) | Generating photoreal video — that's a generative model |
| High-throughput drafting/code text generation | Diffusion LLM (parallel-token) | Long coherent reasoning chains, exact instruction following — autoregressive models still lead |
| Protein / genomics / chemistry tasks | Domain foundation model | General text tasks |
| Robot vision-language-action policies | VLA model | Simulation or non-robot tasks — use world models |
| Agent web search | Search API built for agents | Closed-domain internal search — use your own index/embeddings |
| Multi-step research reports | Deep-research API | One-shot factual lookup — plain search is ~100x cheaper |
| Browser/desktop automation | Computer-use agent API (sandboxed VM) | Use APIs, not scraping, for the underlying task |
| Building or restyling any UI | The project's existing UI framework (never a second); else pick by platform — web app: shadcn/Radix, Mantine, MUI; static page: Pico; Linux desktop: libadwaita/GTK; mobile: SwiftUI / Material — then theme from brand tokens (card: references/tools/25-ui-frameworks.md) | Hand-written component CSS from scratch; untouched library defaults (the "AI look") |

## Tool cards
For setup details per category (paid / free-local / free-hosted picks, edge uses), read the matching card in references/tools/ (index: references/tools/README.md).
