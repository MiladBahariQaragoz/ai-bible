# Tool cards — index

On-demand reference cards for an AI-engineering skill: when a user's task hits a category, read that card and tell the user exactly what to use and how to start. Compiled 2026-12-16 from `model-landscape.md` (22 use cases). [V] = provider docs/model card/first-party; [U] = secondary sources only. Local setups marked "tested 2026-12-16" were run in a fresh venv (Python 3.14, CPU-only torch) with real output pasted into the card.

| # | Card | One line |
|---|------|----------|
| 1 | [01-decisions-classification.md](01-decisions-classification.md) | Typed yes/no/choice/score decisions with calibrated probabilities (Jev, Microsoft-Decision-1.1, Liquid d1) instead of "LLM + parse JSON" |
| 2 | [02-extraction-structured-output.md](02-extraction-structured-output.md) | Schema-driven entity/field extraction from text & PDFs (GLiNER2, Docling, Granite-Docling) — GLiNER2 tested locally |
| 3 | [03-embeddings-rerankers.md](03-embeddings-rerankers.md) | Vectors + cross-encoder rerank for RAG/search (voyage-4-large paid; MiniLM/BGE open — MiniLM tested locally) |
| 4 | [04-small-on-device-models.md](04-small-on-device-models.md) | 0.6–4B on-device/offline models (SmolLM3, LFM2.5, Qwen3.5-0.8B, Apple AFM) via Ollama |
| 5 | [05-reasoning-vs-fast.md](05-reasoning-vs-fast.md) | Picking fast vs reasoning tier per request; effort dials, speculative decoding, draft-and-verify |
| 6 | [06-code-models.md](06-code-models.md) | Code generation/agents/review: DeepSeek V4, GLM-5.2, Kimi K2.6, Qwen3-Coder-Next |
| 7 | [07-speech-asr-tts-voice.md](07-speech-asr-tts-voice.md) | ASR (Qwen3-ASR/Canary/Parakeet), TTS (Piper tested locally; Kokoro), full-duplex voice (Moshi, PersonaPlex) |
| 8 | [08-vision-ocr-detection-segmentation.md](08-vision-ocr-detection-segmentation.md) | Doc OCR (PaddleOCR-VL, MinerU, Granite-Docling), detection (YOLO26, RF-DETR), segmentation (SAM 3) |
| 9 | [09-image-video-music-generation.md](09-image-video-music-generation.md) | Image/video/music generation: hosted FLUX/Veo/Suno vs open Qwen-Image/Wan/LTX/ACE-Step |
| 10 | [10-time-series-forecasting.md](10-time-series-forecasting.md) | Zero-shot forecasting/anomaly: TiREx (tested locally), Chronos-2, Moirai 2.0, TimesFM, TimeGPT |
| 11 | [11-tabular-foundation-models.md](11-tabular-foundation-models.md) | Tabular classification/regression: TabPFN (note non-commercial newer weights), TabICL, TabFM |
| 12 | [12-translation.md](12-translation.md) | Dedicated MT: NLLB-200, OPUS-MT, MADLAD-400 vs DeepL API / Google Cloud Translation |
| 13 | [13-guardrail-safety-classifiers.md](13-guardrail-safety-classifiers.md) | Safety/injection classifiers: Prompt Guard 2, Llama Guard 4, ShieldGemma — prompt-injection model tested locally; Azure/Perspective paid |
| 14 | [14-llm-judges-reward-models.md](14-llm-judges-reward-models.md) | Dedicated judges/reward models for evals & RLHF: Prometheus 2, Skywork-Reward vs LLM-as-judge |
| 15 | [15-routers-cascades.md](15-routers-cascades.md) | RouteLLM/FrugalGPT-style routing & cheap-first cascades to cut inference cost |
| 16 | [16-world-models.md](16-world-models.md) | World models for video prediction/robot planning: V-JEPA 2 (open), Genie 4, NVIDIA Cosmos |
| 17 | [17-diffusion-llms.md](17-diffusion-llms.md) | Diffusion LLMs (Mercury 2, Gemini Diffusion, DiffusionGemma) for >1,000 tok/s drafting |
| 18 | [18-science-bio-chem.md](18-science-bio-chem.md) | Bio/chem models: ESM/AlphaFold 3/Evo 2 for proteins & genomes, ChemDFM/nach0 for molecules |
| 19 | [19-robotics-vla.md](19-robotics-vla.md) | Vision-language-action robot policies: π0.5/π0.7, GR00T N1.x, SmolVLA, OpenVLA |
| 20 | [20-search-research-apis.md](20-search-research-apis.md) | Agent web search & deep research: Tavily, Exa, Brave, Serper (free tiers), Perplexity, OpenAI Deep Research |
| 21 | [21-computer-use-agents.md](21-computer-use-agents.md) | GUI agents: Claude CU, OpenAI CUA, Gemini CU (paid); UI-TARS-desktop (open, local) |
| 22 | [22-new-categories-2025-2026.md](22-new-categories-2025-2026.md) | Pointer card: the 9 new 2025–2026 model categories and where their detailed cards live |
| 23 | [23-agent-frameworks.md](23-agent-frameworks.md) | building agents / multi-step LLM apps; first ask if a plain loop is enough |
| 24 | [24-rag-libraries.md](24-rag-libraries.md) | RAG over own documents; local Chroma pick tested |
| 25 | [25-ui-frameworks.md](25-ui-frameworks.md) | UI frameworks by platform (web app / static page / desktop / mobile / slides); use the project's existing one, theme from brand tokens, no hand-written component CSS |
