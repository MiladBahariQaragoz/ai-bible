# Engineering qualities — when a task earns which practice

Every quality below has a trigger. Below the trigger, skip it — a one-off script gets none of this. Above it, apply it in the smallest form that works. None of these ever delays the first working slice: build it now, add the quality only when the task is actually large, recurring, paid, or reused — never ask about hypothetical scale to decide, and never build the machinery speculatively.

## Resumable
- **Trigger:** a job that takes more than a few minutes, processes many items, or spends paid API money.
- **Do:** process in batches; write progress after each item to an append-only file (e.g. one JSON line per item, `{"id": ..., "result": ...}`); on re-run, load that file and skip items already done, so a crash resumes where it stopped instead of restarting from zero.
- **Your own work is the same:** keep `plan.md` current and commit often, so a new session after a usage limit or power cut continues instead of redoing.
- **NOT:** no checkpointing "because it's a quick script"; no re-running finished items; no storing progress only in memory; no deleting or overwriting existing results to test a resume/repair — test on a copy.

## Reusable
- **Trigger:** code that might be needed again — a second project, a second call site, or "keep it around just in case".
- **Do:** keep core logic separate from glue (CLI parsing, I/O, config), put settings in one config file, no hardcoded paths or keys, and add a 3-line how-to-run. Extract a shared module or skill when a second project actually needs it — not before.
- **NOT:** no copy-paste between projects; no framework or package for a single use; no abstraction "for later".

## Traceable
- **Trigger:** any pipeline or system where someone will later ask "why did it do that?".
- **Do:** leave a short data-flow note (input → steps → output); log one line per automated decision with inputs, rule/model + version, output, and confidence; keep the raw inputs; give items IDs that follow them through every step.
- **NOT:** no "trust me" outputs; no deleting raw inputs after processing; no anonymous intermediate results.

## Reproducible
- **Trigger:** anything you or someone else will run again and expect the same result.
- **Do:** commit a lockfile, pin model versions, fix random seeds.
- **NOT:** no "latest" versions; no unseeded randomness in a pipeline you expect to match.

## Cost-guarded
- **Trigger:** any paid API or paid model calls at volume.
- **Do:** estimate cost before running, test on ~10 items first, set a hard cap on spend.
- **NOT:** no running the full batch to "see what it costs"; no uncapped retries.

## Secrets & privacy-safe
- **Trigger:** any credentials, keys, or personal data.
- **Do:** secrets in `.env` (never committed, `.env` in `.gitignore`); ask before sending private data to a hosted API.
- **NOT:** no keys in code or git history; no private data to third-party APIs without asking.

## Fail loudly
- **Trigger:** always, but the form scales with task size (a one-off script can just raise).
- **Do:** retry only network errors, with a small cap; never swallow exceptions — let anything else crash with its message.
- **NOT:** no bare `except: pass`; no retrying logic errors until they "maybe pass"; no silent partial failures reported as success.
