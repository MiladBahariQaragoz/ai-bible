# Speech: ASR, TTS, realtime voice

> From model-landscape.md §7. [V] = provider docs/page; [U] = secondary. Local TTS tested 2026-12-16 (see below).

## Trigger
Audio in or out: transcription, speech synthesis, voice agents, dubbing, captions — not text chat.

## Pick by scenario

### Willing to pay: ElevenLabs Scribe (ASR) + TTS, Deepgram, AssemblyAI
- ElevenLabs: console https://elevenlabs.io , keys at elevenlabs.io/app/settings/api-keys [U]; pricing https://elevenlabs.io/pricing — **free plan 10,000 credits/mo**, Scribe STT = 330 credits/min, TTS 1 credit/char [V]; endpoint `POST https://api.elevenlabs.io/v1/speech-to-text`, model `scribe_v2` [V/U docs].
- Deepgram: console https://console.deepgram.com [V]; **$200 free credit**, no card [V deepgram.com/pricing]; Nova-3 streaming $0.35/hr, recorded $0.0043/min [V/U]; `POST https://api.deepgram.com/v1/listen` [V docs.deepgram.com].
- AssemblyAI: console https://app.assemblyai.com [U]; $50 startup credits [V assemblyai.com/pricing]; Universal-2 $0.15/hr [V]; `POST https://api.assemblyai.com/v2/transcript` [V].
- Minimal request (Deepgram) [V]:
```bash
curl -X POST "https://api.deepgram.com/v1/listen" \
  -H "Authorization: Token $DEEPGRAM_API_KEY" -H "Content-Type: audio/wav" --data-binary @call.wav
```

### Free / local / private: open ASR (Qwen3-ASR / Canary-Qwen / Parakeet) + Piper TTS — TESTED
- ASR open picks: **Qwen3-ASR** (52 languages) repo https://github.com/QwenLM/Qwen3-ASR [V]; **NVIDIA Canary-Qwen 2.5B**, **Parakeet TDT** via build.nvidia.com or HF [U]. Whisper large is no longer SOTA (~7–8% WER, hallucinates on silence) [U].
- TTS: **Piper** (fast, CPU, tiny voices) — TESTED below. **Kokoro-82M** (Apache-2.0, 82M, 54 voices/8 languages) is the documented default [U HF hexgrad/Kokoro-82M README: `pip install -q kokoro>=0.8.2 soundfile`, needs espeak-ng] — note: on Python 3.14 `pip install kokoro` failed here (spacy dep builds from source), so Piper is the tested path.
- Setup + minimal code (Piper):
```bash
pip install piper-tts   # [V pypi.org/project/piper-tts]
```
```python
from huggingface_hub import hf_hub_download
from piper import PiperVoice
import wave
onnx = hf_hub_download("rhasspy/piper-voices", "en/en_US/lessac/medium/en_US-lessac-medium.onnx")
cfg  = hf_hub_download("rhasspy/piper-voices", "en/en_US/lessac/medium/en_US-lessac-medium.onnx.json")
voice = PiperVoice.load(onnx, config_path=cfg)
with wave.open("out.wav", "wb") as w: voice.synthesize_wav("Local text to speech works on CPU.", w)
```
- **Tested 2026-12-16 in fresh venv (piper-tts, Python 3.14, CPU): works** — wrote `piper-out.wav` (103,980 bytes, ~5.8 s audio at 22050 Hz mono 16-bit).
- Realtime full-duplex voice agents: **Moshi** (Kyutai, open) https://github.com/kyutai-labs/moshi [V]; **PersonaPlex** (NVIDIA 2026, 7B, MIT code) https://research.nvidia.com/labs/adlr/personaplex/ [V] — 7B needs a GPU; hosted: OpenAI Realtime, Gemini Live, Hume EVI [U].

### Free hosted tier
- NVIDIA build.nvidia.com: free trial endpoints (no card) for Canary ASR, PersonaPlex, 90+ models; `POST https://integrate.api.nvidia.com/v1/chat/completions` with `nvapi-` key [V build.nvidia.com/llms.txt].
- ElevenLabs free plan 10k credits/mo [V]; Deepgram $200 credit [V].

## Edge uses
- Full-duplex voice agents that retrieve knowledge mid-conversation (MoshiRAG, sub-200 ms local voice agents): https://kyutai.org/blog/2026-04-30-moshi-rag/ [V]
- Persona-controlled duplex conversations (any voice + role, 70 ms response latency): https://research.nvidia.com/labs/adlr/personaplex/ [V]
- Call-center analytics (streaming ASR → sentiment/speaker/PII redaction): https://www.assemblyai.com/blog/call-center-analytics [V]
- Fully local dubbing pipelines (pyVideoTrans 17.9k★, Voxa): https://github.com/jianchang512/pyvideotrans [U]; https://github.com/akshinmrv/Voxa [U]
- Live captions for deaf/HoH (<1 s latency): https://picovoice.ai/blog/complete-guide-to-streaming-speech-to-text/ [U]
- Real-time translation earbuds (Timekettle W4 Pro, AirPods Pro 3 Live Translate): https://cliptics.com/blog/ai-translation-earbuds-speak-any-language-2026/ [U]

## When NOT to use
Real-time full-duplex conversation → use speech-to-speech (Moshi/PersonaPlex), not ASR→LLM→TTS chains; transcription-only pipelines don't need voice models [U]. Production voice cloning with consent/legal review → hosted (ElevenLabs) is smoother [U].
