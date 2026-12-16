# Current picks — verified models worth naming

Only items marked **[V]** (verified against provider docs, model card, or first-party announcement) in `research/model-landscape.md`. Everything here was checked **2026-12-16**. Anything released in the last year that is NOT on this page: look it up before recommending. Check the license before recommending anything for commercial use.

| Model | Maker | Kind / license | Price (as of 2026-12-16) | Notes |
|---|---|---|---|---|
| Jev 1.14 ("System One" typed decision model) | TypeSafe | Hosted API | $42/Btok input, output free; 64k per request / 32k per question | Launched 2026-09-15; question types Choice/Score/Noul/Box; text+images; generates no free text by design [V] |
| Microsoft-Decision-1 / 1.1 | Microsoft (Foundry, OpenRouter, Vercel) | Hosted only, no self-host | ~$0.042–0.05/Mtok by region; 32k context | Announced 2026-10-09, GA 2026-11-17 [V] |
| Liquid d1 family (d1-2B, d1-omni-2B, d1-omni-600M open; d1.2/d1.3 hosted) | Liquid AI | Open weights + hosted | Hosted per Liquid API pricing | Omnimodal decision models; open 2B text+image variant does not support audio [V] |
| NuExtract via Docling | IBM | Open | Free to self-host | Template-based extraction from PDFs/images [V] |
| Granite-Docling-258M and Granite Docling V2 (500M / 2B) | IBM | Open, Apache 2.0 | Free to self-host | End-to-end page → structured data; V2 released 2026-11-30 [V] |
| mxbai-rerank-v2 / large-v2 | Mixedbread | Open, Apache 2.0 | Free to self-host | Cross-encoder reranker for RAG second stage [V] |
| Moirai 2.0 small | Salesforce | Open, **CC BY-NC 4.0 — non-commercial only** | Free to self-host | 11.4M params, time-series forecasting, Aug 2025 [V] |
| ShieldGemma (policy-as-text; ShieldGemma 2 = image-only) | Google | Open | Free to self-host | Guardrail classifier [V] |
| Llama Prompt Guard 2 | Meta | Open | Free to self-host | Prompt-injection / jailbreak classification only [V] |
| ACE-Step 1.5 | — | Open, **MIT** | Free to self-host | Music + vocals generation [V license] |
| MusicGen | Meta | Open weights, **CC-BY-NC — non-commercial only** | Free to self-host | Do not use for commercial output [V] |
| V-JEPA 2 | Meta | Open, 1.2B | Free to self-host | World model; video prediction + zero-shot robot planning, 2025-06-11 [V] |
| Genie 4 | DeepMind | Research / limited API | — | Steerable world simulation with native audio, announced 2026-10-27; not production robot control [V] |
| SAM 3 / SAM 3.1 | Meta | Open weights, **SAM License**, gated on Hugging Face | Free to self-host | Text-promptable segmentation + tracking; SAM 3.1 on 2026-03-27 [V/U] |
| TabPFN v2.5 and newer (v3.x) | Prior Labs | Open (v2.5); **newer weights non-commercially licensed** | Free to self-host / hosted | Tabular foundation model; check license per version before commercial use [V license] |

Category-level facts verified [V]: the "System One" / typed-decision-model category exists (TypeSafe Jev, Microsoft-Decision, Liquid d1 confirmed first-party; the wider competitor list is secondary-source only).
