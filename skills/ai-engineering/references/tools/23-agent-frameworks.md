# Card: Agent frameworks (multi-step LLM apps)

**Trigger:** user wants to build an agent / multi-step LLM app (tool loop, handoffs, crews, workflows) rather than a single prompt call.

**First question — do you need a framework at all?** An agent is just "run tools in a loop until done" (Simon Willison, "Designing agentic loops", 2025-09-30 [U] simonwillison.net/2025/Sep/30/designing-agentic-loops/). A plain `while` loop over the provider SDK with 2-3 tools is ~50-70 lines and zero deps [U] ai-tldr.dev/learn/agent-frameworks/choosing-a-framework/agent-without-framework/; most teams that dropped frameworks cite Anthropic's observation that successful agent companies mostly don't use them [U] zenvanriel.com/ai-engineer-blog/ditching-langchain-for-plain-python/. **Plain wins when:** the task is one linear flow, you can debug it by reading the transcript, and you don't need checkpointing/deployment. Reach for a framework when you need graphs + persistence (LangGraph), role-play crews (CrewAI), typed tool I/O (PydanticAI), or prompt optimization (DSPy).

## Pick by scenario

| Scenario | Pick | Why | License | Maturity (GitHub/PyPI, 2026-12-16) | Docs |
|---|---|---|---|---|---|
| Beginner / no-code | CrewAI AMP (hosted studio) or n8n/Flowise visual builders | Drag-drop agents; no code | MIT OSS core; AMP paid | crewAIInc/crewAI 62.0k★ · v1.15.52 (2026-12-11) [V] | docs.crewai.com/en/quickstart [V] |
| Python prototype | OpenAI Agents SDK | Smallest API surface: Agent + Runner; handoffs, guardrails, MCP | MIT | openai/openai-agents-python 31.3k★ · v0.27.0 (2026-12-09) [V] | openai.github.io/openai-agents-python/quickstart/ [V] |
| Production | LangGraph | Explicit state graph, checkpointing, LangGraph Platform deploy; v1.0 (2025-10-22) carries a public no-breaking-changes-until-2.0 commitment [U] | MIT (Platform/LangSmith paid tiers) | langchain-ai/langgraph 46.4k★ · v1.3.4 (2026-12-16) [V] | docs.langchain.com/oss/python/langgraph/quickstart [V] |
| TypeScript | Mastra | TS-native agents + workflows + RAG; Gateway for unified keys/failover | MIT core; Cloud paid | Mastra-AI/mastra 30.2k★ · @mastra/core@1.89.0 (2026-12-10) [V] | mastra.ai/en/docs/getting-started/quickstart [V] |
| Fully local / private | smolagents + local LLM (Ollama/HF) | CodeAgent runs actions as code, sandboxed (Docker/E2B); any local model | Apache-2.0 | huggingface/smolagents 30.9k★ · v1.26.1 (2026-12-16) [V] | huggingface.co/docs/smolagents/en/index [V] |
| Cheapest | No framework: provider SDK + loop; if you want one: AWS Strands | Strands is "a library, not a platform" — agent runs in your process, no control-plane fees; swap any model provider | Apache-2.0 | strands-agents PyPI v1.70.0 (2026-12-15) [V] | strandsagents.com/latest/documentation/docs/user-guide/quickstart/ [V] |

**Minimal examples (from official docs):**
```python
# OpenAI Agents SDK — pip install openai-agents  (docs above)
import asyncio
from agents import Agent, Runner
agent = Agent(name="Assistant", instructions="You are a helpful assistant.")
async def main():
    print((await Runner.run(agent, "Write a haiku about recursion.")).final_output)
asyncio.run(main())
```
```python
# LangGraph — pip install -U langgraph
from langgraph.prebuilt import create_react_agent
agent = create_react_agent(model="openai:gpt-5.4-nano", tools=[])
print(agent.invoke({"messages": [{"role": "user", "content": "Hi"}]})["messages"][-1].content)
```
```python
# smolagents (local) — pip install 'smolagents[toolkit]'; point at Ollama
from smolagents import CodeAgent, LiteLLMModel
agent = CodeAgent(tools=[], model=LiteLLMModel(model_id="ollama_chat/qwen2.5:7b"))
print(agent.run("Calculate the sum of numbers from 1 to 10"))
```
```ts
// Mastra — npm install @mastra/core
import { Agent } from "@mastra/core/agent";
const agent = new Agent({ name: "Assistant", instructions: "You are helpful.", model: "openai/gpt-5.4-nano" });
console.log((await agent.generate("Hello!")).text);
```
```python
# Strands — pip install strands-agents
from strands import Agent
print(Agent()("What is the capital of France?"))
```

**Also current in 2026:** Claude Agent SDK (anthropics/claude-agent-sdk-python 8.8k★, MIT, v0.2.196 2026-12-16; TS twin 1.9k★ [V] — platform.claude.com/docs/en/agent-sdk/quickstart [V]); PydanticAI v2.81.0 (21.7k★, MIT [V], ai.pydantic.dev [V]); CrewAI v1.15.52 [V]; DSPy 3.5.0 (39.5k★, MIT — signatures + GEPA optimizer, dspy.ai [V]); Google ADK v2.16.1 (22.7k★, Apache-2.0, google.github.io/adk-docs [V]); Microsoft Agent Framework python-1.28.0 (AutoGen+Semantic Kernel successor, MIT, 382★ but GA'd April 2026 [U]); Agno v3.3.4 (43.5k★, Apache-2.0); Letta (stateful memory agents, 25.7k★, Apache-2.0); **MCP as the tool layer**: modelcontextprotocol/python-sdk v2.3.0 (25.2k★, MIT [V], spec revision 2026-07-28 [V], modelcontextprotocol.io/docs/develop/build-server [V]) — consumed by nearly every framework above. Viral 2026 harnesses: OpenClaw 396k★ MIT (openclaw/openclaw [V]), Hermes Agent 273k★ (NousResearch/hermes-agent [V]).

## Edge uses (non-obvious builds, 2025-2026)

- Legal review as multi-agent pipeline — Harvey "rebuilding Playbook Review as a multi-agent system" [U] harvey.ai/blog/rebuilding-playbook-review-as-a-multi-agent-system; benchmark repo github.com/harveyai/harvey-labs [U].
- Robotics — Hugging Face LeRobot + smolagents/SmolVLA for real-robot control [U] huggingface.co/blog/lerobot-release-v060 (smolagents lists LeRobot as an integration [V]).
- Legacy migration — OpenHands "Refactoring COBOL to Java with AI Agents" (2025-12-18) [U] openhands.dev/blog/20251218-cobol-to-java-refactoring.
- Deep research — LangChain's open-source Open Deep Research (LangGraph-based) [U] langchain.com/blog/open-deep-research.
- Self-hosted personal agents over WhatsApp/Telegram — OpenClaw [V github.com/openclaw/openclaw].

## Known pain points (from real user reports)

- **Abstraction bloat:** "LangChain is still a rabbit hole… when I want to go deeper I implement from scratch" — r/LocalLLaMA [U] reddit.com/r/LocalLLaMA/comments/1iudao8; teams stripping LangChain down to "LangGraph + our own thin loop" for dependency bloat [U] …/comments/1ru22ir; "Is LangChain becoming too complex?" GitHub community discussion #182015 [U].
- **Breaking changes / churn:** LangGraph issue #6363 "Breaking change in langgraph-prebuilt==1.0.2 without proper version constraints" [U] github.com/langchain-ai/langgraph/issues/6363; langchain 0.3→1.x migration fallout [U]; CrewAI ships near-weekly minors with deprecations [U] community.crewai.com; PydanticAI v2 changed behavior without throwing [U] nihardaily.com/posts/pydantic-ai-v2-migration-the-change-that-throws-no-error.
- **Token burn / runaway loops:** "runaway LLM loop burned through tokens for 40 minutes" postmortem [U] reddit.com/r/SaaS/comments/1s5j8sb; "AI agents burn 50x more tokens than chats" [U] leanopstech.com/blog/agentic-ai-cost-runaway-token-budget-2026; one week of agent runs = 15.4M tokens / $37.68 [U] r/AI_Agents/comments/1vrstdu.
- **Debugging cost:** prototypes spend more time on framework concepts than the actual task [U] hackernoon.com (best agent frameworks 2026).
- **Lock-in:** hiring-market pressure toward LangChain/LangGraph vs. warnings that demanding it is a red flag [U] r/LocalLLaMA/comments/1ow3anq.

## When NOT to use a framework

- One-shot or linear tasks, or anything you can verify by reading the transcript — a loop over the model API is enough [U] (sources in "First question").
- You need zero vendor coupling: use the provider SDK directly; frameworks add deps and upgrade tax (LangChain had a 2026 CVE, CVE-2026-34070, noted in ecosystem commentary [U]).
- Hard latency/cost budgets with simple tools: every framework layer adds tokens/abstraction; measure before adopting.
- If the "agent" is really a fixed DAG of prompts, a workflow engine (or plain code) beats an agent loop.

---
*[V] = verified 2026-12-16 by opening the official doc/GitHub repo or querying api.github.com / pypi.org directly. [U] = secondhand (search snippets, blogs, Reddit/HN); re-verify before quoting.*
