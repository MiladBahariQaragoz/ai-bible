# World models / JEPA

> From model-landscape.md §16. [V] = Meta/DeepMind/NVIDIA first-party; [U] = secondary.

## Trigger
You need to understand, predict, or simulate physical video — robot planning, driving scenarios, "what happens next" — rather than generate photoreal video.

## Pick by scenario

### Willing to pay / limited access: Genie 4 (DeepMind)
- Announced 2026-10-27: real-time steerable world simulation with native audio; research/limited access via https://deepmind.google/models/genie [V]; TechCrunch coverage https://techcrunch.com/2026/10/27 [U]. Not a general production API yet [V/U].

### Free / local / private: V-JEPA 2 (Meta, open, 1.2B) + NVIDIA Cosmos
- **V-JEPA 2** (2025-06-11, 1.2B, JEPA latent prediction, SOTA physical reasoning + robot planning): blog https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/ [V]; weights https://huggingface.co/facebook/vjepa2-vitg-fpc64-384 [V]; license CC-BY-NC-4.0 for weights — check before commercial use [U HF card].
- **NVIDIA Cosmos** world foundation models for robotics/physical AI: https://developer.nvidia.com/blog/advancing-physical-ai-with-nvidia-cosmos-world-foundation-model-platform/ [V]; also on build.nvidia.com free trial [V].
- Hardware: 1.2B video encoder → any GPU; CPU possible but slow.
- Setup: weights via HF (`pip install transformers` or Meta's vjepa2 repo); Cosmos via NVIDIA NIM containers.

### Free hosted tier
- build.nvidia.com free trial endpoints incl. Cosmos models [V build.nvidia.com/llms.txt].

## Edge uses
- Robot policy training on world-model latents (V-JEPA Policy on LIBERO/RoboCasa): https://arxiv.org/html/2609.37250v1 [U]
- AV corner-case mining from driving logs (Wayve evaluating Cosmos): https://blogs.nvidia.com/blog/three-computer-cosmos-ces/ [V]
- Playable game worlds from text prompts in ~1 minute (Genie 4 prototyping): https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/ [V]
- Video QA on physical reasoning (V-JEPA 2 + LLM, 84.0 PerceptionTest at 8B): https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/ [V]
- Simulated drone delivery circuits (Elodin simulator, Zipline Rwanda measurements): https://github.com/elodin-sys/elodin/issues/1116 [U]

## When NOT to use
Generating photoreal video — that's Genie/Veo generation territory, not JEPA prediction [V]; production robot control today — research/limited access [V/U].
