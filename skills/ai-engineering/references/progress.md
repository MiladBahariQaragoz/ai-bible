# progress.md — keep the user in the loop on long tasks

Rules first, sources at the end. Goal: when the assistant runs something long (build, install, bulk job, training, eval, background agent), the user can watch progress without asking.

## 1. Trigger: expected runtime > ~1 minute

Do not run a > ~1 min command as a silent blocking call. Start it in the background FIRST (e.g. `cmd > job.log 2>&1 &` or `nohup cmd > job.log 2>&1 &`), then immediately tell the user, in one line, then wait/poll the log:

- the log path,
- the exact command to watch it in a separate terminal (verbatim, with the path — never just "check the log"),
- an ETA if the total work is known ("1,240 items, ~6 min at current rate").

## 2. Watch commands to hand the user (pick one, give it verbatim)

- `tail -f job.log` — simplest; follows the file.
- `tail -F job.log` — capital `-F` when logs rotate/rename.
- `less +F job.log` — scrollable and follows; Shift+F toggles follow.
- `lnav job.log` — multi-file, auto-formats JSON/syslog, SQL over logs.
- `multitail job.log other.log` — split panes.

## 3. Progress bars per stack (prefer a real bar when the tool has one)

| Stack / tool | Progress mechanism |
|---|---|
| Python | `tqdm` for loops; `rich.progress` for multi-task bars |
| Shell pipes | `pv` (throughput + ETA) |
| pip / npm | `--progress-bar on` / `--progress=true` |
| curl / wget | `--progress-bar` (or `-#`); wget bars by default |
| rsync | `--info=progress2` |
| git clone | `--progress` (default on TTY) |
| docker | per-layer progress built in |
| Node.js | `ora` (spinner), `cli-progress` (bar), `log-update` (in-place) |
| anything else | one line per N items or per %: `[312/1240] last: item-312 errors: 0` |

## 4. Status file for jobs without a bar

For bulk API calls / scraping / batch transforms, write a small status file the user can `cat` or `watch`: `done/total`, last item, errors so far, started/updated timestamps, `eta_seconds` if known. Update at most once per second; atomic write (temp + rename) so readers never see a torn file. Print the status file path next to the watch command.

## 5. Inside agent tools: follow the tool's own mechanism

Claude Code: background bash tasks notify on completion and stream to a file — don't poll. Codex: `codex exec` for one-shot jobs, background terminal for servers. Cursor: background terminal / background agent with a visible panel. In every tool: one line when a long job starts (what + log path + watch command + ETA), one line when it ends (result + where it is).

## 6. Don't spam

Nothing between start and end unless something goes wrong. Never paste full command output into chat when it is already in the log — summarize counts and errors. Don't narrate every step of a multi-step plan; state the plan once, report phase boundaries and surprises. Keep log lines machine-greppable (stable prefixes like `done=`, `err=`).

## Sources

- [V] tail/less/multitail/lnav usage: TecMint, "4 Ways to Watch or Monitor Log Files in Real Time" — https://www.tecmint.com/watch-or-monitor-linux-log-files-in-real-time/ ; Linux Handbook — https://linuxhandbook.com/watch-logs-real-time/ ; lnav — https://lnav.org/
- [V] tqdm — https://tqdm.github.io/ ; Rich progress — https://rich.readthedocs.io/en/latest/progress.html ; pv — https://www.ivarch.com/programs/pv.shtml
- [V] Tool flags: pip `--progress-bar` — https://pip.pypa.io/en/stable/cli/pip_install/ ; npm `progress` — https://docs.npmjs.com/cli/v11/using-npm/config#progress ; curl `--progress-bar` — https://curl.se/docs/manpage.html ; wget — https://www.gnu.org/software/wget/manual/wget.html ; rsync `--info=progress2` — https://rsync.samba.org/
- [V] Node: ora — https://github.com/sindresorhus/ora ; cli-progress — https://github.com/npkgz/cli-progress ; log-update — https://github.com/sindresorhus/log-update
- [V] Claude Code tools reference (background bash, task notifications, output files) — https://code.claude.com/docs/en/tools-reference ; Bash tool — https://docs.claude.com/en/docs/agents-and-tools/tool-use/bash-tool
- [U] Claude Code Monitor tool (preview) — https://www.developersdigest.tech/guides/monitor-tool/
- [V] Codex CLI/exec — https://developers.openai.com/codex/cli ; exec.md — https://github.com/openai/codex/blob/main/docs/exec.md
- [V] Cursor: background agents — https://cursor.com/docs/background-agent ; terminal — https://cursor.com/docs/agent/tools/terminal
- [U] Status-file pattern (done/total, last item, errors) is standard practice, not from a single source.
