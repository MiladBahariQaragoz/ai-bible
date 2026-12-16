# Image / video / music generation

> From model-landscape.md §9. [V] = provider page/license note; [U] = secondary.

## Trigger
The output is pixels, footage, or audio — images, video clips, music — not text.

## Pick by scenario

### Willing to pay: hosted generation APIs
- Images: FLUX.2 Pro/Max on https://bfl.ai [V], Midjourney [U]; video: **Veo** via Gemini API — Veo 3.1 $0.40/s (720p/1080p, with audio), Fast $0.10/s, Lite $0.05/s [U ai.google.dev/gemini-api/docs/pricing]; Runway, Kling [U]. Note: Sora app discontinued 2026-04-26, Sora 2 API shut down 2026-09-24 [U].
- Audio: Suno / Udio (no API) [U]; ElevenLabs TTS/Sound Effects API (free plan 10k credits/mo) [V elevenlabs.io/pricing].
- Minimal request (Veo via Gemini API) [V ai.google.dev/gemini-api/docs/video]:
```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/veo-3.1:predictLongRunningOperation?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"instances": [{"prompt": "a drone shot over waves at sunset"}]}'
```

### Free / local / private: open generators
- Images: **Qwen-Image-2.1** (7B DiT + 8B VL encoder, Apache-2.0, native 2K, bilingual text) [U]; **FLUX.2 [klein] 4B** (8–12 GB VRAM) / [dev] (24 GB) [U]; **Z-Image-Turbo** (13–16 GB) [U]. Run via ComfyUI/diffusers.
- Video: **Wan 2.2/2.6**, **LTX-2.3** (first open with synced audio) [U ltx.io/blog], **HunyuanVideo 1.5** [U]. 1.3–14B → need GPU (8–24 GB VRAM).
- Music: **ACE-Step 1.5** (MIT license [V github.com/ACE-Music/ACE-Step-1.5], vocals+instrumental, light) [V]; HeartMuLa-oss-3B, YuE, DiffRhythm (Apache-2.0) [U]. **MusicGen weights are CC-BY-NC — non-commercial only** [V].
- Hardware: 4B image models fit 8–16 GB VRAM; CPU-only possible for tiny models at minutes/frame. Licenses: Apache-2.0 for Qwen-Image/Z-Image/ACE-Step [U/V as noted].

### Free hosted tier
- Hugging Face serverless/Spaces for small open models [V huggingface.co/pricing]; provider free credits (Leonardo etc.) [U]; OpenRouter image-generation routes [V].

## Edge uses
- Synthetic training data for CV models (FLUX-Fill inpainting for rare scenes; NVIDIA Cosmos synthetic data for physical AI): https://blog.pebblous.ai/blog/flux-fill-synthetic-augmentation-object-detection/en/ [U]
- Personalized ad creatives at scale (one winning ad → thousands of variants; Kalshi fully AI-generated NBA Finals spot reportedly −95% production cost): https://www.gethookd.ai/learn/ai-ads-case-studies-real-results-examples/ [U]
- Indie game asset prototyping before hiring artists: https://gameassets.cloud/en/blog/generative-ai-for-games-prototyping-characters-items [U]
- Storyboard / pre-visualization from scripts (Wan, LTX): https://ltx.io/blog/text-to-video-models-in-pre-production [V]
- Royalty-free jingles with local ACE-Step 1.5 on consumer GPUs: https://github.com/ACE-Music/ACE-Step-1.5 [V]; roundup https://boppy.me/blog/best-open-source-ai-music-models [U]

## When NOT to use
Photoreal brand-critical imagery → hosted (FLUX.2 Max, Midjourney) still leads [U]; long narrative video with continuity is hard for all models [U]; commercial music at scale without license review → use hosted/licensed models (MusicGen is CC-BY-NC) [V].
