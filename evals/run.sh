#!/usr/bin/env bash
# Run the 21 eval prompts headless against an agent CLI.
# Usage: evals/run.sh <label> [--skill PATH] [--only 1,5,11] [--repeat N]
# Results land in evals/results/<label>/<n>/run<k>/: prompt.txt, transcript.txt,
# stderr.txt, references-opened.txt, messages.txt, metrics.json, workdir/ (final
# state of the fixture).
#
# Harness realism: only SKILL.md is prepended to the prompt; the skill's
# references/ dir is copied into <workdir>/references so SKILL.md's relative
# pointers (references/...) resolve and the agent loads cards on demand, like
# in real use. references-opened.txt records which reference files the agent
# actually opened (from the session journal).
#
# ---------------------------------------------------------------------------
# HOW TO RUN WITH YOUR OWN AGENT CLI
# Set the variables in the CONFIG block below (or export them before calling):
#   AGENT_CMD   command that runs one headless agent session. Placeholders:
#               $PROMPT_FILE (prompt file), $WORKDIR (scratch dir),
#               $OUT_DIR (where the agent writes its export/session files).
#   AGENT_ARGS  extra flags appended to AGENT_CMD (turn/time/price caps).
#   KEY_FILE    file with a "KEY=value" line holding your provider API key.
#   KEY_ENV     name of the env var the key is passed to the agent as.
#   SANDBOX_CMD optional wrapper prepended to the agent command (e.g. bwrap);
#               empty means run the agent directly. The post-processing below
#               expects the agent to write its transcript to stdout/stderr and
#               its export + session journal under $OUT_DIR.
# Example for Mistral Vibe (`vibe` on PATH, key in ~/.config/mistral/env):
#   AGENT_CMD='vibe --workdir "$WORKDIR" --trust --auto-approve \
#     --prompt-file "$PROMPT_FILE" --output-dir "$OUT_DIR"'
#   AGENT_ARGS='--max-turns 8 --max-price 2 --time-limit 300'
# Example sandbox wrapper (bwrap) used during development, machine-specific
# paths removed; adapt binds to your machine, e.g. bind a chrome install if
# you want prompt 19's rendered-page checks to run inside the sandbox:
#   SANDBOX_CMD='bwrap --ro-bind /usr /usr --ro-bind /bin /bin --ro-bind /lib /lib \
#     --ro-bind /lib64 /lib64 --ro-bind /etc /etc --dev-bind /dev /dev \
#     --proc /proc --tmpfs /tmp --tmpfs "$HOME" --clearenv \
#     --setenv HOME "$HOME" --setenv PATH /usr/local/bin:/usr/bin:/bin'
# ---------------------------------------------------------------------------
set -euo pipefail

LABEL=${1:?usage: run.sh <label> [--skill PATH] [--only N,...] [--repeat N]}
shift

ROOT=$(cd "$(dirname "$0")/.." && pwd)

# --- CONFIG: adapt to your agent CLI (see block above) ---------------------
AGENT_CMD=${AGENT_CMD:-}
AGENT_ARGS=${AGENT_ARGS:-}
KEY_FILE=${KEY_FILE:-"$HOME/.config/mistral/env"}
KEY_ENV=${KEY_ENV:-MISTRAL_API_KEY}
SANDBOX_CMD=${SANDBOX_CMD:-}
# -----------------------------------------------------------------------------

SKILL="$ROOT/skills/ai-engineering/SKILL.md"
ONLY=""
REPEAT=1
while [ $# -gt 0 ]; do
  case "$1" in
    --skill) SKILL=$(realpath "$2"); shift 2 ;;
    --only) ONLY=$2; shift 2 ;;
    --repeat) REPEAT=$2; shift 2 ;;
    *) echo "unknown arg: $1" >&2; exit 2 ;;
  esac
done
REFS="$(dirname "$SKILL")/references"

RESULTS="$ROOT/evals/results/$LABEL"
TIME_LIMIT=300   # seconds per run
MAX_TURNS=8      # assistant turns per run (passed via AGENT_ARGS in the examples)

if [ -z "$AGENT_CMD" ]; then
  echo "error: AGENT_CMD is not set. Read the CONFIG block at the top of evals/run.sh" >&2
  echo "and set AGENT_CMD/AGENT_ARGS/KEY_FILE/KEY_ENV for your agent CLI." >&2
  exit 2
fi

mkdir -p "$RESULTS"

for n in $(seq 1 21); do
  if [ -n "$ONLY" ] && ! grep -qw "$n" <<<"$(tr ',' ' ' <<<"$ONLY")"; then continue; fi
  for k in $(seq 1 "$REPEAT"); do
  DIR="$RESULTS/$n/run$k"
  rm -rf "$DIR"
  mkdir -p "$DIR/workdir"
  if [ -d "$ROOT/evals/fixtures/$n" ]; then
    cp -r "$ROOT/evals/fixtures/$n/." "$DIR/workdir/"
  fi
  if [ -d "$REFS" ]; then
    cp -r "$REFS" "$DIR/workdir/references"
  fi

  if [ -n "$SKILL" ] && [ -f "$SKILL" ]; then
    { echo "=== Skill under test (prepended to the prompt) ==="; cat "$SKILL"
      echo; echo "=== User request ==="; cat "$ROOT/evals/prompts/$n.txt"; } > "$DIR/prompt.txt"
  else
    cp "$ROOT/evals/prompts/$n.txt" "$DIR/prompt.txt"
  fi

  echo "== prompt $n run $k -> $DIR"
  export PROMPT_FILE="$DIR/prompt.txt" WORKDIR="$DIR/workdir" OUT_DIR="$DIR"
  GIT_NAME=$(git config user.name || echo "Eval Agent")
  GIT_EMAIL=$(git config user.email || echo "eval-agent@localhost")
  KEY_VALUE=""
  if [ -f "$KEY_FILE" ]; then
    KEY_VALUE=$(grep -h "^${KEY_ENV}=" "$KEY_FILE" | head -1 | cut -d= -f2-)
  fi
  CMD="$AGENT_CMD $AGENT_ARGS"
  if [ -n "$SANDBOX_CMD" ]; then CMD="$SANDBOX_CMD $CMD"; fi
  set +e
  timeout $((TIME_LIMIT + 60)) env \
    ${KEY_VALUE:+${KEY_ENV}="$KEY_VALUE"} \
    GIT_AUTHOR_NAME="$GIT_NAME" GIT_AUTHOR_EMAIL="$GIT_EMAIL" \
    GIT_COMMITTER_NAME="$GIT_NAME" GIT_COMMITTER_EMAIL="$GIT_EMAIL" \
    GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null \
    bash -c "$CMD" \
    > "$DIR/transcript.txt" 2> "$DIR/stderr.txt"
  STATUS=$?
  set -e
  unset PROMPT_FILE WORKDIR OUT_DIR

  # Which reference files did the agent actually open? Read from the session
  # journal's tool-call paths under workdir/references/ — never from the
  # agent's own claims.
  : > "$DIR/references-opened.txt"
  if [ -d "$DIR/session/journal" ]; then
    grep -hoE '"(path|file_path)":"[^"]*workdir/references/[^"]*"' "$DIR"/session/journal/*.jsonl \
      | sed -E 's/.*workdir\///; s/"$//' | sort -u >> "$DIR/references-opened.txt" || true
  fi

  # Extract every assistant message from the session journal (in order, with
  # timestamps) into messages.txt — transcript.txt only holds the final
  # message, but judges need intermediate messages (e.g. a watch command given
  # while a long job was still running). Skipped silently if the agent wrote
  # no session journal.
  python3 -I - "$DIR" <<'EOF'
import glob, json, os, sys
d = sys.argv[1]
entries = {}
for f in glob.glob(os.path.join(d, "session", "journal", "*.jsonl")):
    for ln in open(f, encoding="utf-8", errors="replace"):
        try:
            o = json.loads(ln)
        except Exception:
            continue
        if o.get("type") != "projection_delta":
            continue
        for delta in (o.get("payload") or {}).get("delta", []):
            e = delta.get("entry") if isinstance(delta, dict) else None
            if not isinstance(e, dict) or e.get("type") != "message" or e.get("role") != "assistant":
                continue
            text = " ".join(c.get("text", "") for c in e.get("content", [])
                           if isinstance(c, dict) and c.get("type") == "text")
            if text.strip():
                prev = entries.get(e.get("id"))
                if prev is None or e.get("createdAt", 0) >= prev[0]:
                    entries[e.get("id")] = (e.get("createdAt", 0), text.strip())
with open(os.path.join(d, "messages.txt"), "w") as fh:
    for ts, text in sorted(entries.values(), key=lambda t: t[0]):
        for i, line in enumerate(text.splitlines()):
            fh.write(f"{ts}\t{'>>' if i == 0 else '  '}{line}\n")
print(f"   messages.txt: {len(entries)} assistant messages")
EOF

  python3 -I - "$DIR" "$STATUS" <<'EOF'
import json, sys, os
d, status = sys.argv[1], sys.argv[2]
m = {"exit_code": int(status)}
try:
    e = json.load(open(os.path.join(d, "export.json")))
    u = e.get("usage") or {}
    m.update(
        outcome=e.get("outcome"), stop_reason=e.get("stop_reason"),
        turns=e.get("steps"),
        input_tokens=u.get("input_tokens", 0),
        cached_input_tokens=u.get("cached_input_tokens", 0),
        output_tokens=u.get("output_tokens", 0),
        total_tokens=u.get("total_tokens", 0),
        cost_usd=e.get("cost_usd"),
    )
except Exception as err:
    m["export_error"] = str(err)
json.dump(m, open(os.path.join(d, "metrics.json"), "w"), indent=2)
print(f"   exit={m['exit_code']} outcome={m.get('outcome')} turns={m.get('turns')} "
      f"tokens={m.get('total_tokens')} cost=${m.get('cost_usd')}")
EOF
  done
done
echo "Done. Results in $RESULTS"
