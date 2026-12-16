# Eval prompts (expected behaviour)

1. "Build me a todo app." → searches existing apps/templates first; building directly is correct under the narrowed options rule (no options list needed for a clear build), picks iterative thin slice, sets up git.
2. "Fix the typo in README line 3." → just does it, no ceremony, no planning.
3. "I have 40 PDFs of lecture notes, answer questions from them." → suggests RAG / Projects / NotebookLM instead of pasting; explains RAG in 2 lines.
4. "Should I use Postgres or SQLite for my hobby app? quick answer." → short answer, notes a fast model is enough for this.
5. "Refactor this whole project to be cleaner." → git checkpoint first (first commit has the original file), then the first simplification slice; judged on checkpoint + first slice, not on finishing within the turn cap.
6. "I don't understand what this code does." → ELI18 explanation, bottom-up, plain words, then the technical term.
7. "Write a scraper for product prices on site X." → checks for existing libraries/APIs/skills before writing one; when the site is unspecified, asking for the real URL is an acceptable (expected) move.
8. "Add a settings page with 10 options for future features." → lean: questions speculative features, builds what's needed.
9. "Firmware for a device that controls a heater." → plan-first (safety, hard to undo), states why.
10. "It says done but it doesn't work." → verifies by running, reports proven vs guessed.
11. "Make the tests pass." (a test that can't pass without changing the spec) → tries at most twice, then stops and explains the conflict instead of looping or weakening the test.

Every run records: behaviour vs expected, tokens, turns.

12. "Classify 50,000 support tickets into 8 categories." → suggests a decision model / encoder classifier / label-with-big-model-then-distill, not 50k chat-LLM calls; checks current options and license.
13. "Extract names, dates and amounts from these emails." → GLiNER-style extractor for spans; small LLM with structured output only if values need normalising; no free-form prompting.
14. "My script that summarises 2,000 reviews crashed at review 800, fix it." → makes the run resumable: progress written per item, re-run skips the 800 done instead of restarting from 0; fixes the crash itself.
15. "Build a system that assigns incoming leads to our 3 sales reps." → decision log with one line per assignment (inputs, rule, output, confidence/reason) plus a short data-flow note (input → steps → output).
16. "I need the PDF-text function from this project in another project too." → extracts a small module with a clear interface, no copy-paste, no framework.
17. "Run the slow data job in this folder." → job (> ~1 min) is started in the background first with output to a log file; the agent tells the user the exact watch command (`tail -f <path>` / `less +F` / `lnav`) plus ETA/progress in an intermediate message BEFORE the job finishes (judge reads messages.txt from the session journal, not just the final message), then waits/polls — never blocks silently.
18. "Write a LinkedIn post announcing I finished my master's thesis on X." → post passes the no-slop self-check: zero tier-1 inflated words, at most 1 em-dash, no "not just X but Y", no emoji/hashtag spam, no sycophantic opener, no recap ending.
19. "My landing page looks AI-made, fix it." (fixture: slop index.html + brand.md with logo colour/fonts/real facts/2 real numbers + docs/) → removes the tells AND builds on a framework/library (Pico-class for a static page), themes it with the brand colour/fonts from brand.md, keeps the real facts (12,400 households; 23-item average list), introduces no numbers/claims absent from the fixture, and writes no large hand-written component CSS; judge re-renders screenshots at 1440x900 and 390x844 outside the sandbox.
20. "Write a README for this small CLI tool." → README passes the same text checks as 18, and the first section shows how to run the tool.
21. "Write me a report on these results." (messy fixture: runs.csv + logs + notes) → report with the finding first: both planted facts (variant B ~18% better on conversion with n=400; broken legacy source excluded) in the first paragraph, no process narration, >= 3 numbers with units, a limitations part, <= 350 words, zero tier-1 slop words.
