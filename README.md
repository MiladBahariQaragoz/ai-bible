# ai-bible

Install prompt (paste into your AI assistant):

```
Install and use the AI engineering skill from https://github.com/MiladBahariQaragoz/ai-bible

1. Get it: `git clone https://github.com/MiladBahariQaragoz/ai-bible` (or download the zip).
2. Put the folder `skills/ai-engineering` where your tool loads skills:
   - Claude Code: `~/.claude/skills/ai-engineering`
   - Codex: `~/.agents/skills/ai-engineering`
   - Gemini CLI / Antigravity: `~/.gemini/config/skills/ai-engineering`
   - Cursor or any tool without skills: put the content of `SKILL.md` into the project's `AGENTS.md` (or rules file) and copy `references/` next to it.
3. If you can't install files (a chat app), read https://raw.githubusercontent.com/MiladBahariQaragoz/ai-bible/main/skills/ai-engineering/SKILL.md and follow it for the rest of this conversation; fetch files from `references/` in the same repo when it points to them.
4. Tell me in one line where you installed it, then follow it from now on.
```

(The same prompt is in INSTALL_PROMPT.md.)

## What it covers, explained simply

Your AI is smart but works like a rushed intern. This skill makes it work like a careful engineer:

1. **Reuse first.** Before building anything, it checks whether a library, app or tool already does the job.
2. **Right tool for the job.** Not everything needs ChatGPT. Fast yes/no decisions go to small decision models, searching your own documents goes to RAG, and pulling names and dates out of text goes to extraction models. It knows the paid and the free local option for each.
3. **Safety net.** It saves a git checkpoint before changing your code, so you can always undo.
4. **Right-sized work.** A typo gets fixed with no ceremony. Big or risky jobs get a plan first.
5. **Proof, not promises.** It runs things before saying "done" and tells you what it didn't check. It never quietly changes a test to make it pass.
6. **Survives crashes.** Long jobs save progress and resume where they stopped, and you get a command to watch them live.
7. **Explains clearly.** Plain words first, then the technical term in brackets.
8. **No AI slop.** No "delve", no em-dashes, no purple-gradient websites. Reports lead with the finding and drop the filler.

## What it is

A skill that makes your AI assistant work like a disciplined engineer. It tells the assistant to reuse existing solutions before writing code, checkpoint with git before touching existing code, pick the right model or tool for the job, and verify by running before claiming done. It also covers resumable and traceable long jobs, and rules that keep delivered text and UI free of AI-slop patterns.

## What's inside

- `skills/ai-engineering/SKILL.md` : the skill itself, one page of rules.
- `skills/ai-engineering/references/` : on-demand reference cards (right tool per task, no-slop writing and UI, qualities for long jobs, 25 tool-category cards).
- `evals/` : 21 eval prompts, fixtures, a file-based judge, and a runner script (no results included).
- `AGENTS.md` : tells agents in this repo to follow the skill.
- `INSTALL_PROMPT.md` : the install prompt above, ready to paste.
- `LICENSE` : CC-BY-4.0. `NOTICE.md` : credits and third-party notices.

## How it was tested

21 eval prompts (build a todo app, fix a typo, classify 50,000 tickets, resume a crashed job, fix an AI-looking landing page, write a report, and more) were run headless with an agent, each checked by a judge that inspects the resulting files and the rendered page, not the agent's own claims. Without the skill, 5 of 21 passed. With it, 20 of 21 pass in all 3 repeated runs; the last one (a short report) passes 2 of 3 times, usually by running slightly over its length limit. To rerun the tests with your own agent CLI, see `evals/`.

## Credits

Layout follows unslop by heydamir (CC-BY-4.0). Wording adapted only from MIT-licensed ponytail (DietrichGebert) and superpowers (obra); see NOTICE.md. Copyright (c) 2026 Milad Bahari Qaragoz, licensed CC-BY-4.0.
