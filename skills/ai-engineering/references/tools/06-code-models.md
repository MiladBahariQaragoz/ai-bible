# Code-specialised models

> From model-landscape.md §6. [V] = repo/vendor page; [U] = secondary.

## Trigger
The task is code: generation, editing, review, migration, test writing, or an autonomous agent working on a repo.

## Pick by scenario

### Willing to pay: hosted frontier coding models / coding agents
- DeepSeek API: `deepseek-v4-pro` $0.66/$1.98 per 1M in/out off-peak [V api-docs.deepseek.com/quick_start/pricing]; console https://platform.deepseek.com [V]; `POST https://api.deepseek.com/chat/completions` [V].
- GitHub Copilot coding agent / Agentic Workflows for autonomous repo tasks: https://blog.github.com/ai-and-ml/automate-repository-tasks-with-github-agentic-workflows/ [V].
- OpenRouter routes to hosted coding models incl. `:free` ones: https://openrouter.ai/collections/free-models [V].

### Free / local / private: Qwen3-Coder-Next (best local on a workstation) / DeepSeek V4 (MIT, self-hostable)
- **Qwen3-Coder-Next** — best local coding model on workstation GPUs [U]; repo https://github.com/QwenLM/Qwen3-Coder [V]; run via `ollama pull qwen3-coder-next` or llama.cpp [U].
- **DeepSeek V4** — MIT, 80.6% SWE-bench Verified tier [U]; self-host needs large GPU (not CPU-testable).
- **GLM-5.2** (long-horizon agents) [U github.com/GLM], **Kimi K2.6** [U kimi.ai/ai-models/kimi-k2-6].
- Hardware: Qwen3-Coder-Next fits consumer GPUs (8–24 GB VRAM); CPU-only works for small coder models (Qwen2.5-Coder 1.5B–7B) at low tok/s.

### Free hosted tier
- OpenRouter `:free` coding models [V]; GitHub Models marketplace free tier in Copilot [U]; NVIDIA build.nvidia.com free trial incl. coder NIMs [V].

## Edge uses
- Autonomous repo maintenance bots (dependency PRs, issue triage): https://blog.github.com/ai-and-ml/automate-repository-tasks-with-github-agentic-workflows/ [V]; https://blog.pamelafox.org/2025/07/automated-repo-maintenance-with-github.html [U]
- Issue triage / labeling bots with Actions: https://jescalada.com/blog/2026-04-12-auto-triage-github-issues-ai-agent-actions/ [U]
- Large-scale migration codemods (`npx codemod ai`; Uber JUnit-migration case study): https://codemod.com/blog/npx-codemod-ai [V-vendor]; https://stepto.net/blog/ai-agent-large-scale-code-migrations-framework-upgrades-2026 [U]
- Self-hosted PR review agents on GPU cloud (Qwen2.5-Coder-32B / DeepSeek V4 via webhook): https://www.spheron.network/blog/self-host-ai-code-review-agent-gpu-cloud/ [U]
- Long-horizon agent swarms — Kimi K2.6 coordinating 300 sub-agents over 4,000 steps: https://www.marktechpost.com/2026/04/20/moonshot-ai-releases-kimi-k2-6-with-long-horizon-coding-agent-swarm-scaling-to-300-sub-agents-and-4000-coordinated-steps/ [U]; Open SWE (LangChain open async coding agents): https://www.langchain.com/blog/open-swe-an-open-source-framework-for-internal-coding-agents [V-vendor]; mini-swe-agent 65% SWE-bench in 100 lines (HN): https://news.ycombinator.com/item?id=44682897 [U]

## When NOT to use
Trivial single-file edits — a fast general model is fine and cheaper [U]; offline/air-gapped repos are fine with open weights, but hosted agents are not [U].
