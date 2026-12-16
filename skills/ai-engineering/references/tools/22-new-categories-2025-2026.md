# New model categories that appeared / went mainstream 2025–2026

> From model-landscape.md §22. Pointer card: each new category has its own detailed card — read that one when the task matches.

## Trigger
A 2025-trained instinct would reach for a big chat LLM here; one of these newer categories is the better tool.

## The nine new categories → where to read more
1. **"System One" / typed decision models** (Jev, Microsoft-Decision-1.1, Liquid d1; category coined 2026-09-15) → `01-decisions-classification.md` [V for Jev/Microsoft/Liquid; U for full competitor list]
2. **Diffusion LLMs** commercialised (Mercury 2, Gemini Diffusion) — parallel token generation → `17-diffusion-llms.md` [U]
3. **World models** mainstreamed (V-JEPA 2, Genie 3→4, NVIDIA Cosmos) → `16-world-models.md` [V]
4. **Full-duplex speech-to-speech** as a product category (Moshi matured, PersonaPlex 2026, hosted Realtime/Live/EVI) → `07-speech-asr-tts-voice.md` [U]
5. **Computer-use agents as an API product** (Claude CU, OpenAI CUA, Gemini CU, Project Mariner) + open grounding models (UI-TARS) → `21-computer-use-agents.md` [U]
6. **Foundation models for non-text data matured**: time-series (Chronos-2, Moirai 2.0, TimesFM 2.5, TiREx) → `10-time-series-forecasting.md`; tabular (TabPFN v2.5→3.x, TabICL, TabFM) → `11-tabular-foundation-models.md` [U]
7. **Dedicated guardrail / reward / judge layer** (Llama Guard 4, ShieldGemma, Prompt Guard 2, Skywork-Reward, Prometheus 2) → `13-guardrail-safety-classifiers.md`, `14-llm-judges-reward-models.md` [V/U]
8. **Model routing / cascades as a standard production pattern** (RouteLLM, FrugalGPT, RouteLMT) → `15-routers-cascades.md` [U]
9. **On-device SLMs became genuinely capable** (LFM2.5/LFM3, SmolLM3, Qwen3.5-0.8B, Apple AFM 3) → `04-small-on-device-models.md` [U]

## Edge uses (adoption examples)
- Microsoft-Decision-1.1 reached GA 2026-11-17 for routing/classification/verification at ~$0.042/Mtok: https://commandline.microsoft.com/microsoft-decision-model-ga/ [V]
- Mercury 3 shipped on Inception's API + OpenRouter/Baseten/Vercel — dLLMs moved from research to default-for-speed: https://www.inceptionlabs.ai/blog/introducing-mercury-3 [V]
- Decathlon demand forecasting at scale on Chronos-2 via AWS: https://aws.amazon.com/blogs/machine-learning/how-decathlon-runs-demand-forecasting-at-scale-with-chronos-2/ [V]
- LFM2.5 on-device agents on phones down to Raspberry Pi (Apollo app): https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai [V]; https://venturebeat.com/technology/no-cloud-no-gpus-no-problem-liquid-ais-new-model-lfm2-5-2-6b-brings-powerful-ai-agents-to-devices-as-small-as-a-raspberry-pi [U]
- Eval layer moved to dedicated judges wired into observability (Langfuse): https://langfuse.com/docs/evaluation/evaluation-methods/llm-as-a-judge [V]

## When NOT to use
If none of the nine categories matches the task, the default answer is still a frontier chat LLM with the right tier (card 05) — don't force a specialised model onto a general task [U].
