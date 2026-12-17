# ai-bible

A skill (a set of instructions your AI assistant loads) that makes it work like a careful engineer instead of a rushed intern. Tested on 21 tasks: without it, 5 passed; with it, 20 passed in all 3 repeated runs.

## Install

Paste this into your AI assistant:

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

## What your assistant does differently

- Looks for an existing library, app or skill before writing code.
- Picks the right tool for the job. Many yes/no decisions go to a small decision model, your own documents go to RAG (search over your files), names and dates in text go to an extraction model. Each has a paid and a free local option.
- Saves a git checkpoint before changing your code, so you can undo.
- Fixes a typo without ceremony; plans first only for risky work.
- Runs the code before saying "done", says what it did not check, and never edits a test just to make it pass.
- Saves progress on long jobs, resumes after a crash, and gives you a command to watch the log.
- Explains in plain words first, then the technical term in brackets.
- Writes without AI tells: no "delve", no em-dashes, no purple-gradient pages. Reports open with the finding.

## Results

| | Pass (of 21) |
|---|---|
| Without the skill | 5 |
| With the skill, all 3 runs | 20 |
| With the skill, 2 of 3 runs | 1 (a report that sometimes runs over its 350-word limit) |

A judge script checks the files the agent produced and the rendered page in a headless browser. It never trusts the agent's own summary.

## Run the tests yourself

```
evals/run.sh baseline                                        # without the skill
evals/run.sh mine --skill skills/ai-engineering/SKILL.md --repeat 3
python3 evals/checks/judge.py evals/results/mine/14/run1 14  # judge one run
```

Set your agent CLI in the CONFIG block at the top of `evals/run.sh`. Prompts and expected behaviour are in `evals/prompts.md`.

## Files

- `skills/ai-engineering/SKILL.md`: the rules, about one page.
- `skills/ai-engineering/references/`: detail the assistant reads on demand, including 25 tool cards (decision models, RAG libraries, UI frameworks and more).
- `evals/`: the 21 test prompts, fixtures, runner and judge.
- `AGENTS.md`: points Codex, Cursor and similar agents at the skill.

## License

CC-BY-4.0, Milad Bahari Qaragoz. Wording adapted from ponytail and superpowers (both MIT); see `NOTICE.md`.
