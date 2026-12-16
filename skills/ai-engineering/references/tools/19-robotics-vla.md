# Robotics / VLA (vision-language-action models)

> From model-landscape.md §19. [V] = official repos/blogs; [U] = secondary.

## Trigger
A robot needs to map camera input + language instruction to actions — manipulation, navigation — via a generalist policy.

## Pick by scenario

### Willing to pay: none mainstream — this is an open-weights + own-hardware category
- No major hosted VLA API in 2026; vendors ship models + edge hardware (Jetson Thor) instead [U].

### Free / local / private: π0.5/π0.7, GR00T N1.x, SmolVLA, OpenVLA
- **π0.5 / π0.7** (Physical Intelligence, openpi, JAX; LoRA fine-tune on your demos): https://github.com/Physical-Intelligence/openpi , https://www.pi.website/blog/openpi [V/U].
- **GR00T N1 / N1.5 / N1.7** (NVIDIA humanoid, dual-system: slow VLA planner + fast diffusion action expert; Isaac Lab / Jetson Thor edge): https://github.com/NVIDIA/Isaac-GR00T [V]; https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/ [V].
- **SmolVLA** (450M, community LeRobot data, fine-tunes on one consumer GPU): https://huggingface.co/blog/smolvla [V]. OpenVLA/OpenVLA-OFT+ (LoRA floor >24 GB VRAM), Octo, RDT-2 [U].
- Hardware: training/fine-tuning needs a GPU (8–80 GB); SmolVLA demonstrated on a single consumer GPU [V].
- Setup: clone openpi / Isaac-GR00T, follow repo READMEs; SmolVLA via LeRobot + `pip install lerobot` [V docs.phospho.ai/learn/train-smolvla shows example].

### Free hosted tier
- build.nvidia.com free trial for GR00T/Cosmos NIMs [V]; Hugging Face Spaces demos for SmolVLA [U].

## Edge uses
- Warehouse humanoid picking (GR00T-based stacks in Amazon/BMW pilots): https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/ [V]; https://neuralwired.com/2026/07/05/nvidia-groot-physical-ai-robots-enterprise/ [U]
- Few-shot imitation learning on your own robot (π0.5 LoRA on consumer AMD GPU): https://rocm.blogs.amd.com/artificial-intelligence/vla-il-pi05/README.html [U]
- Teleop data pipelines recording full kinematic state per timestep (what makes few-shot fine-tuning work): https://www.dataxpower.com/blog/data-pipeline-pi0-openvla-octo [U]
- Lights-out warehouse picking (Reddit AMA: staffing 42→8 per shift): https://www.reddit.com/r/supplychain/comments/1tr2gvk/our_warehouse_uses_robots_for_lightsout_picking/ [U]

## When NOT to use
Simulation or non-robot tasks — use world models (card 16), not VLAs [U]; expect real-hardware data collection, not just a model download [U].
