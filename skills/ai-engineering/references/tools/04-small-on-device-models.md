# Small / on-device models (SLMs)

> From model-landscape.md §4. [V] = provider blog/docs; [U] = secondary.

## Trigger
The model must run on-device, offline, or on cheap CPU-only hardware — privacy-sensitive data, mobile/IoT, or cost/latency at high volume.

## Pick by scenario

### Willing to pay: Mistral Small / DeepSeek Flash (cheap hosted SLM-class APIs)
- Mistral: console https://console.mistral.ai [V]; **Ministral 3B $0.10/M in + $0.10/M out**, Mistral Small 4 $0.15/$0.60 [V docs.mistral.ai/inference/pricing]; `POST https://api.mistral.ai/v1/chat/completions`, model `ministral-3b-latest` [V].
- DeepSeek: console https://platform.deepseek.com [V]; **`deepseek-flash` (V4.1-Flash, 1M ctx) $0.15/M in off-peak, $0.003/M cache-hit, $0.60/M out** [V api-docs.deepseek.com/quick_start/pricing]; `POST https://api.deepseek.com/chat/completions` [V].

### Free / local / private: SmolLM3 / LFM2.5-1.2B / Qwen3.5-0.8B via Ollama
- Licenses: SmolLM3 Apache-2.0 (HF blog https://huggingface.co/blog/huggingface/smollm3) [V]; LFM2.5 Apache-2.0 (liquid.ai/blog/introducing-lfm2-5) [V]; Qwen3.5 Apache-2.0 [U]; all 0.6–4B, <2 GB RAM at 4-bit, CPU-ok [U].
- Hardware: any modern laptop/phone; 1.2B at 4-bit ≈ 1 GB RAM. Apple devices: Foundation Models framework (AFM 3 Core 3B) via Swift, third-party apps since WWDC26 [U developer.apple.com].
- Setup + minimal code (Ollama path):
```bash
ollama pull smollm3        # or: ollama pull qwen3.5:0.8b / lfm2.5:1.2b
ollama run smollm3 "Summarize this in one line: ..."
```
```python
# OpenAI-compatible API on localhost:11434
import urllib.request, json
req = urllib.request.Request("http://localhost:11434/v1/chat/completions",
    data=json.dumps({"model": "smollm3", "messages": [{"role": "user", "content": "hi"}]}).encode(),
    headers={"Content-Type": "application/json"})
print(json.load(urllib.request.urlopen(req))["choices"][0]["message"]["content"])
```
- Direct HF path (transformers) works for all of these; LFM2.5-1.2B does 82 tok/s on mobile NPU [U liquid.ai].

### Free hosted tier
- OpenRouter `:free` SLMs (e.g. `liquid/lfm2.5-24b-a2b:free`) [V openrouter.ai/collections/free-models]; Google AI Studio free tier for Gemini Flash-class models, no card [V ai.google.dev/gemini-api/docs/pricing]; Mistral La Plateforme limited free tier [U].

## Edge uses
- On-device agents with local tool calling (Ollama + SLM on MCP): https://localaimaster.com/blog/build-local-ai-agent [U]; r/LocalLLaMA tool-calling judgment test: https://www.reddit.com/r/LocalLLaMA/comments/1qyg10z/i_tested_11_small_llms_on_toolcalling_judgment_on/ [U]
- Zero-egress healthcare apps (on-device clinical decision support, no patient data leaves device): https://arxiv.org/abs/2604.18302v1 [U]; https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1809142/full [U]
- Offline translation on phones (airplane mode), e.g. HY-MT1.5 33 languages in ~440 MB: https://www.llm-hub.app/blog/offline-ai-translator-translate-without-internet [U]
- Local private assistants on a $5 VPS / Raspberry Pi with SmolLM3-3B: https://tinyweights.dev/posts/smollm3-3b-the-fully-ope/ [U]; r/LocalLLaMA: https://www.reddit.com/r/LocalLLaMA [U]

## When NOT to use
Tasks needing frontier reasoning, long-context synthesis, or rare knowledge; anything needing cloud-scale context or tools [U model-landscape §4].
