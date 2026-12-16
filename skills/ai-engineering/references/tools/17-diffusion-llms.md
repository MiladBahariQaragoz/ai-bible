# Diffusion LLMs (dLLMs, parallel-token generation)

> From model-landscape.md §17. [V] = lab docs/arxiv; [U] = secondary.

## Trigger
Throughput or latency of autoregressive decoding is the bottleneck — high-volume drafting, code, fill-in-the-middle — and you can trade some reasoning depth for 10x speed.

## Pick by scenario

### Willing to pay: Mercury 2 (Inception Labs) / Gemini Diffusion
- Inception: docs https://docs.inceptionlabs.ai [V]; **Mercury 2** (Feb 2026) >1,000 tok/s on one H100 vs ~50–150 for AR [U]; OpenAI-compatible chat endpoint; also on OpenRouter/Baseten/Vercel [U]. Signup via inceptionlabs.ai [U].
- Google: **Gemini Diffusion** via Gemini API (AI Studio key, free tier) [U ai.google.dev]; minimal request same `generateContent` shape as card 05.

### Free / local / private: DiffusionGemma (open) + open runtimes
- **DiffusionGemma** (Google, open weights, Apache-2.0) [V blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation; ai.google.dev/gemma/docs/diffusiongemma]; serve via vLLM/SGLang/Unsloth GGUF [U]. Runtimes: DLLM-Serve, Modular Mojo kernels [U].
- Hardware: 26B A4B MoE needs a GPU (GGUF quant fits consumer cards [U]); not CPU-practical.
- Setup: `pip install vllm` + model id `google/diffusiongemma-...` [U docs]; or Ollama GGUF build [U].

### Free hosted tier
- OpenRouter routes to hosted dLLMs incl. free ones [V]; AI Studio free tier for Gemini Diffusion [U].

## Edge uses
- High-throughput code drafting / bulk generation where AR speed is the bottleneck (>1,000 tok/s): https://docs.inceptionlabs.ai/ [V]; paper https://arxiv.org/abs/2506.17298 [U]
- Fill-in-the-middle / autocomplete (dLLMs natively do FIM — natural for code-completion assistants): https://arxiv.org/html/2508.10111v1 [U]
- Parallel edit streams instead of one monolithic file edit (HN discussion of DiffusionGemma): https://news.ycombinator.com/item?id=48478471 [U]
- Fine-tuning open dLLMs for speed-critical tasks (Unsloth/vLLM/SGLang GGUF): https://huggingface.co/unsloth/diffusiongemma-26B-A4B-it-GGUF [U]

## When NOT to use
Long coherent reasoning chains and exact instruction following — autoregressive models still lead there [U].
