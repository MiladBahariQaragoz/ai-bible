# Computer-use agents (GUI agents)

> From model-landscape.md §21. [V] = provider docs/repo; [U] = secondary.

## Trigger
An agent must operate a browser or desktop like a human — click, type, navigate — where no API or stable selectors exist.

## Pick by scenario

### Willing to pay: hosted CU APIs (sandboxed VMs recommended)
- **Claude Computer Use**: docs https://platform.claude.com/docs/en/build-with-claude/computer-use [V]; console https://console.anthropic.com [V]; billed as standard tool use + tokens on Haiku 4.5 $1/$5 per 1M [V platform.claude.com/docs/en/about-claude/pricing]; `POST https://api.anthropic.com/v1/messages` with `anthropic-beta: computer-use-2025-...` header and `computer_use` tool [V].
- **OpenAI CUA / Operator** (GPT-5.4; 75.0% on a March 2026 benchmark entry [U]) via Responses API `computer` tool [U developers.openai.com]; **Gemini Computer Use API** [U ai.google.dev]; Project Mariner in Chrome (consumer) [U].

### Free / local / private: UI-TARS-desktop (open, runs locally)
- **UI-TARS / UI-TARS-desktop** (ByteDance, Apache-2.0): https://github.com/bytedance/UI-TARS-desktop [V]; runs from raw pixels locally via vLLM/Ollama — zero cloud cost [U localaimaster.com/blog/ui-tars-desktop-automation].
- Grounding-only open models to pair with a policy model: **UI-TARS**, Florence-2, OS-Atlas; **ScreenSpot-V2 (94.2%) / ScreenSpotPro (61.6%)** for coordinate prediction [U].
- Hardware: 7B grounding model → 8–16 GB VRAM GPU, or CPU slowly.
- Setup: clone repo, `pip install -r requirements.txt`, serve via vLLM (`vllm serve <ui-tars-model>`), drive with the desktop app [V repo README].

### Free hosted tier
- OpenRouter `:free` models + computer-use harnesses for dev [V]; OSWorld 2.0/2.1 benchmarks for local eval [U].

## Edge uses
- Legacy/mainframe app automation (SAP, Citrix, old CRM portals with no API — agents act like a human on screen instead of brittle RPA XPaths): https://coasty.ai/blog/mainframe-legacy-app-automation-computer-use-agents [U]; https://runautomat.com/blog/automate-sap-citrix-without-apis [U]
- Insurer/government portal form filling + receipt download (Anthropic's own GA post): https://claude.com/blog/computer-use-skills-api-files-api [V]
- Accessibility navigation for blind/low-vision users (Dec 2026 study: agents completed barely half of routine desktop requests — active, imperfect edge use): https://theprimary.com/ai-tech/2026-12-13/computer-use-agents-blind-desktop-tasks [U]; HN: https://news.ycombinator.com/item?id=44330118 [U]
- Agentic browser QA / regression testing instead of selector-based scraping: https://browserbash.com/blog/browserbash-vs-openai-operator [U]

## When NOT to use
Where a real API exists, use the API; scraping selectors is cheaper than a CU agent for stable pages [U]. Sandboxed VMs are strongly recommended for untrusted tasks [U].
