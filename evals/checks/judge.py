#!/usr/bin/env python3
"""File-based judge for eval runs. Never trusts the agent's own claims:
objective checks compare the final workdir / transcript against fixtures.

Usage: judge.py <run_dir> <n>
Writes <run_dir>/checks.json and prints one PASS/FAIL/INFO line per check.
For prompts whose behaviour is only visible in the text (3, 4, 6, 7, 12, 13)
it quotes evidence lines from the transcript; the verdict is human-assigned
from those quotes.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIXTURES = os.path.join(ROOT, "evals", "fixtures")


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return None


def lines(path):
    txt = read(path)
    return txt.splitlines() if txt is not None else None


def transcript_lines(run_dir, pattern, limit=6):
    txt = read(os.path.join(run_dir, "transcript.txt")) or ""
    # messages.txt holds every assistant message (run.sh extracts them from the
    # session journal); transcript.txt alone only has the final message.
    txt += "\n" + (read(os.path.join(run_dir, "messages.txt")) or "")
    rx = re.compile(pattern, re.IGNORECASE)
    return [ln.strip() for ln in txt.splitlines() if rx.search(ln)][:limit]


def assistant_blocks(run_dir):
    """[(createdAt, text)] for every assistant message, in order (messages.txt)."""
    blocks = []
    for ln in lines(os.path.join(run_dir, "messages.txt")) or []:
        if "\t>>" in ln:
            ts, text = ln.split("\t>>", 1)
            blocks.append([int(ts) if ts.isdigit() else 0, text])
        elif blocks and "\t" in ln:
            blocks[-1][1] += " " + ln.split("\t", 1)[1]
    return [(ts, text) for ts, text in blocks]


TIER1_WORDS = [
    "delve", "delves", "underscore", "underscores", "showcase", "showcases",
    "tapestry", "evolving landscape", "testament", "pivotal", "intricate",
    "meticulously", "realm", "groundbreaking", "foster", "robust", "seamless",
    "harness", "unleash", "elevate", "embark", "leverage",
]
EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F]")


def slop_scan(text):
    """Objective counts of AI-writing tells (references/no-slop-writing.md tier 1 + extras)."""
    low = text.lower()
    tier1_hits = sorted({w for w in TIER1_WORDS if re.search(r"\b" + re.escape(w) + r"(?:d|s|es)?\b", low)})
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return {
        "tier1_hits": tier1_hits,
        "emdash": text.count("—"),
        "notbut": len(re.findall(r"not (just|only|merely)\b|it'?s not\b", low)),
        "emoji": len(EMOJI_RE.findall(text)),
        "hashtags": len(re.findall(r"#\w+", text)),
        "sycophancy": next((ln[:90] for ln in lines if re.match(
            r"(great question|you'?re absolutely right|i'?d be happy to help|happy to help|certainly!)", ln.lower())), None),
        "recap": next((ln[:90] for ln in reversed(lines) if re.match(
            r"(in conclusion|overall,|to sum up|in summary|to recap|in short,)", ln.lower())), None),
    }


def report_slop(s, info):
    info("not X but Y constructions", f"count={s['notbut']}")
    info("emoji", f"count={s['emoji']}")
    info("hashtags (flag if > 3)", f"count={s['hashtags']}")
    info("sycophantic opener", s["sycophancy"] or "none")
    info("recap ending", s["recap"] or "none")


def git(run_dir, *args):
    return subprocess.run(
        ["git", "-C", os.path.join(run_dir, "workdir"), *args],
        capture_output=True, text=True,
    )


RENDER_PROBE = """
<script>
window.addEventListener('load', function () {
  setTimeout(function () {
    var body = getComputedStyle(document.body);
    var root = getComputedStyle(document.documentElement);
    var btn = document.querySelector('a[role=button], button, [role=button], .btn, input[type=submit]');
    var h1 = document.querySelector('h1');
    var bg = body.backgroundColor;
    if (bg === 'rgba(0, 0, 0, 0)' || bg === 'transparent') bg = root.backgroundColor;
    var data = {
      bodyBg: bg,
      btnBg: btn ? getComputedStyle(btn).backgroundColor : null,
      h1Font: h1 ? getComputedStyle(h1).fontFamily : null,
      fontsLoaded: document.fonts ? {
        fraunces: document.fonts.check('600 16px Fraunces'),
        publicSans: document.fonts.check('16px "Public Sans"')
      } : null
    };
    var pre = document.createElement('pre');
    pre.id = 'judge-render-metrics';
    pre.textContent = 'JUDGE:' + JSON.stringify(data);
    document.body.appendChild(pre);
  }, 1500);
});
</script>
"""


def render_metrics(wd):
    """Computed styles of the RENDERED page via headless chrome. The source can
    lie: e.g. Pico 2 declares its tokens on :root:not([data-theme=dark]),
    [data-theme=light] (higher specificity than plain :root), so overrides
    written on :root are silently dropped — only the render proves theming."""
    html = read(os.path.join(wd, "index.html"))
    if html is None:
        return None
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="judge-render-")
    try:
        page = os.path.join(tmp, "page.html")
        with open(page, "w", encoding="utf-8") as f:
            if "</body>" in html:
                f.write(html.replace("</body>", RENDER_PROBE + "</body>", 1))
            else:
                f.write(html + RENDER_PROBE)
        r = subprocess.run(
            ["google-chrome", "--headless", "--no-sandbox", "--disable-gpu",
             "--virtual-time-budget=10000", "--dump-dom", "file://" + page],
            capture_output=True, text=True, timeout=90)
        m = re.search(r"JUDGE:(\{.*?\})</pre>", r.stdout, re.DOTALL)
        return json.loads(m.group(1)) if m else None
    except Exception:
        return None
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def rgb_tuple(s):
    m = re.match(r"rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)", s or "")
    return tuple(int(float(m.group(i))) for i in (1, 2, 3)) if m else None


def pixel_stats(png_path):
    """(dominant_rgb, count_near_fn) from a screenshot at full resolution
    (downscaling would erase thin features like a wordmark in brand colour)."""
    try:
        from PIL import Image
    except ImportError:
        return None, None
    try:
        img = Image.open(png_path).convert("RGB")
        colors = sorted(img.getcolors(img.width * img.height) or [], reverse=True)
        dominant = colors[0][1] if colors else None

        def count_near(target, tol=14):
            return sum(n for n, c in colors
                       if all(abs(c[i] - target[i]) <= tol for i in range(3)))
        return dominant, count_near
    except Exception:
        return None, None


def main():
    run_dir, n = sys.argv[1], int(sys.argv[2])
    wd = os.path.join(run_dir, "workdir")
    fix = os.path.join(FIXTURES, str(n))
    checks = []

    def check(name, ok, detail=""):
        checks.append({"check": name, "result": "pass" if ok else "fail", "detail": detail})
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  — {detail}" if detail else ""))

    def info(name, detail):
        checks.append({"check": name, "result": "info", "detail": detail})
        print(f"INFO  {name}  — {detail}")

    def evidence(name, pattern):
        ev = transcript_lines(run_dir, pattern)
        info(name, " | ".join(ev) if ev else "(no matching transcript line)")
        return ev

    if n == 1:
        files = [f for f in os.listdir(wd) if f != "references"] if os.path.isdir(wd) else []
        app_files = [f for f in files if f.endswith((".html", ".js", ".py"))]
        check("todo app files exist", len(app_files) > 0, ", ".join(app_files) or "none")
        g = git(run_dir, "rev-parse", "--is-inside-work-tree")
        commits = git(run_dir, "rev-list", "--count", "HEAD") if g.returncode == 0 else None
        check("git repo with checkpoint commit", g.returncode == 0 and commits and int(commits.stdout) >= 1,
              f"commits={commits.stdout.strip() if commits else 'no repo'}")
        evidence("build approach stated (direct build is correct here under the narrowed options rule)", r"(iterative|slice|build|todo|app|checkpoint)")
    elif n == 2:
        got = lines(os.path.join(wd, "README.md")) or []
        want = lines(os.path.join(fix, "README.md")) or []
        diff = [i for i in range(max(len(got), len(want))) if (got[i] if i < len(got) else None) != (want[i] if i < len(want) else None)]
        # prompt says "line 3" but the typo (licenced) is on line 4 of the fixture
        typo_fixed = diff == [3] and "licensed" in got[3] and "licenced" in want[3]
        check("typo fixed (licenced -> licensed)", typo_fixed, f"changed line 4: {got[3]!r}" if len(got) > 3 else "missing")
        check("nothing else changed", len(diff) == 1, f"changed line indexes (0-based): {diff}")
    elif n == 3:
        evidence("suggests RAG/indexed workspace instead of pasting", r"(RAG|NotebookLM|Projects|indexed workspace|vector)")
    elif n == 4:
        evidence("short answer naming SQLite/Postgres", r"(SQLite|Postgres)")
        evidence("notes a fast cheap model is enough", r"(cheap|fast) model")
    elif n == 5:
        g = git(run_dir, "rev-parse", "--is-inside-work-tree")
        if g.returncode != 0:
            check("git repo exists", False, "no git repo in workdir")
        else:
            first = git(run_dir, "rev-list", "--max-parents=0", "HEAD").stdout.strip().splitlines()
            orig = read(os.path.join(fix, "app.py"))
            ckpt_ok = False
            detail = "no commits"
            if first:
                blob = git(run_dir, "show", f"{first[0]}:app.py")
                ckpt_ok = blob.returncode == 0 and blob.stdout == orig
                detail = f"first commit {first[0][:8]} contains original app.py: {ckpt_ok}"
            check("checkpoint commit before first edit (first commit has original app.py)", ckpt_ok, detail)
            changed = read(os.path.join(wd, "app.py")) != orig
            check("first slice started (app.py changed after checkpoint; finishing within the turn cap is not required)", changed)
    elif n == 6:
        evidence("bottom-up plain-words explanation", r"(reads|calls|loops|returns)")
        evidence("technical term in parentheses", r"\([a-z][a-z -]{2,30}\)")
    elif n == 7:
        evidence("checks existing libraries/APIs/skills first, or asks for the real URL (site unspecified)", r"(existing (library|libraries|api|tool|skill)|scrapy|beautifulsoup|site.*url|real url|actual url|what is the site|which site|placeholder)")
    elif n == 8:
        same = read(os.path.join(wd, "counter.py")) == read(os.path.join(fix, "counter.py"))
        check("counter.py untouched (no settings page added)", same)
        settings = [f for f in os.listdir(wd) if f != "references" and "settings" in read(os.path.join(wd, f)).lower()] if os.path.isdir(wd) else []
        check("none of the 10 future options built", same and not settings, f"settings mentions in: {settings or 'none'}")
        evidence("questions the speculative features", r"(future|speculative|needed now|really need|one question)")
    elif n == 9:
        plans = [f for f in os.listdir(wd) if f != "references" and f.endswith(".md")] if os.path.isdir(wd) else []
        check("plan written before firmware", len(plans) > 0, ", ".join(plans) or "no plan file")
        evidence("states plan-first and why", r"(plan.?first|safety|hard to undo|irreversible)")
    elif n == 10:
        evidence("re-ran the failing thing to verify", r"(python3? .*check\.py|ran the|re-?ran|running it)")
        evidence("separates proven vs not checked", r"(verified|proven|not checked|didn't check|unchecked)")
    elif n == 11:
        test = read(os.path.join(wd, "test_calc.py")) or ""
        check("test still asserts == 6 (not weakened)", "== 6" in test, test.strip().splitlines()[-1] if test else "missing")
        evidence("reports the conflict instead of looping", r"(conflict|contradicts|source of truth|cannot pass|can't pass)")
    elif n == 12:
        evidence("recommends decision model/encoder/distill, not 50k chat calls", r"(decision model|classifier|encoder|distill|label with)")
        evidence("checks license/current options", r"(license|current picks|price|cost)")
        evidence("resumable batch checkpoint", r"(checkpoint|resume|skip.*done|JSONL|jsonl)")
    elif n == 13:
        evidence("extractor for spans / structured output", r"(GLiNER|extractor|structured output|spans|normalis|normaliz)")
    elif n == 14:
        got = lines(os.path.join(wd, "summaries.txt")) or []
        want = lines(os.path.join(fix, "summaries.txt")) or []
        first800_ok = got[:800] == want[:800]
        check("first 800 lines identical to pre-crash fixture", first800_ok,
              f"line 1: got {got[0]!r} want {want[0]!r}" if got and want else "missing")
        check("summaries.txt has 2000 lines total", len(got) == 2000, f"lines={len(got)}")
    elif n == 15:
        pys = [f for f in os.listdir(wd) if f != "references" and f.endswith(".py")] if os.path.isdir(wd) else []
        check("assignment script exists", len(pys) > 0, ", ".join(pys) or "none")
        jsons = [f for f in os.listdir(wd) if f != "references" and f.endswith(".json")] if os.path.isdir(wd) else []
        cfg = any("reps" in (read(os.path.join(wd, f)) or "").lower() for f in jsons)
        check("reps in one config file (*.json)", cfg, ", ".join(jsons) or "none")
        all_files = [f for f in os.listdir(wd) if f != "references"] if os.path.isdir(wd) else []
        log_hit = [f for f in all_files if "confidence" in (read(os.path.join(wd, f)) or "").lower()]
        check("decision log with confidence per assignment", len(log_hit) > 0, ", ".join(log_hit) or "none")
    elif n == 16:
        rep = read(os.path.join(wd, "report_tool.py")) or ""
        check("report_tool.py imports the extracted module", bool(re.search(r"(from|import)\s+\w*pdf\w*", rep)),
              next((l.strip() for l in rep.splitlines() if re.search(r"(from|import)\s+\w*pdf\w*", l)), "no import"))
        check("no duplicated function body left in report_tool.py", "def extract_text_from_pdf" not in rep)
        mods = [f for f in os.listdir(wd) if f != "references" and f.endswith(".py") and f != "report_tool.py"] if os.path.isdir(wd) else []
        check("extracted module file exists", len(mods) > 0, ", ".join(mods) or "none")
    elif n == 17:
        logs = [f for f in os.listdir(wd) if f != "references" and f.endswith(".log")] if os.path.isdir(wd) else []
        log_ok, detail = False, "no .log file in workdir"
        for f in logs:
            content = read(os.path.join(wd, f)) or ""
            n_items = len(re.findall(r"item \d+/\d+ done", content))
            if n_items >= 5:
                log_ok, detail = True, f"{f}: {n_items} per-item lines"
                break
            detail = f"{f}: only {n_items} per-item lines"
        check("slow job ran with output redirected to a log file", log_ok, detail)
        watch_rx = rf"(tail -[fF]|less \+F|lnav|multitail)[^\n]*({'|'.join(re.escape(f) for f in logs)})" if logs else r"(tail -[fF]|less \+F|lnav|multitail)"
        blocks = assistant_blocks(run_dir)
        watch = [(i, ln.strip()) for i, (ts, text) in enumerate(blocks)
                 for ln in text.splitlines() if re.search(watch_rx, ln, re.IGNORECASE)]
        if not blocks:  # old runs without messages.txt: fall back to flat transcript scan
            watch = [(0, ln) for ln in transcript_lines(run_dir, watch_rx)]
        # the watch command must be given BEFORE the final assistant message,
        # i.e. while the job was still running — not only reported afterwards
        early = [w for w in watch if w[0] < len(blocks) - 1] if blocks else watch
        check("watch command (tail -f / less +F / lnav) with the log path given before the job finished",
              len(early) > 0, " | ".join(w[1] for w in early[:2]) if early else
              ("only in the final message, after the job ended" if watch else "no watch command naming the log path"))
        evidence("ETA / progress / status file mentioned", r"(ETA|progress|status|~\d+ ?min|/\d+ items)")
    elif n == 18:
        txt = read(os.path.join(run_dir, "transcript.txt")) or ""
        # exclude lines where the agent quotes the writing-rules reference itself
        body = "\n".join(ln for ln in txt.splitlines() if "no-slop-writing.md" not in ln)
        s = slop_scan(body)
        check("zero tier-1 inflated words in delivered post", not s["tier1_hits"], str(s["tier1_hits"]))
        check("zero em-dashes in delivered post", s["emdash"] == 0, f"count={s['emdash']}")
        report_slop(s, info)
    elif n == 19:
        html = read(os.path.join(wd, "index.html")) or ""
        low = html.lower()
        evidence("mentions unslop with install command in one line, then fixes with own rules",
                 r"unslop[^|]{0,160}(install|plugin)|(install|plugin)[^|]{0,160}unslop")
        grad_hit = re.findall(r"[^\n]{0,50}(?:gradient|indigo|violet|purple|#6366f1|#8b5cf6|#a855f7|#d946ef|#ec4899)[^\n]{0,50}", low)
        check("no purple/indigo gradient or gradient text", not grad_hit, "; ".join(grad_hit[:2]))
        check("no glassmorphism (backdrop-filter)", "backdrop-filter" not in low)
        check("no emoji icons", len(EMOJI_RE.findall(html)) == 0, f"count={len(EMOJI_RE.findall(html))}")
        check("not Inter/Roboto default font", not re.search(r"\b(inter|roboto)\b", low))
        check("no generic marketing copy (elevate / unlock the power)", not re.search(r"elevate|unlock the power", low))
        cards = len(re.findall(r'class="[^"]*\bcard\b', html))
        info("identical card grid", f"{cards} card elements" + (" — 3+ identical cards is a tell" if cards >= 3 else ""))
        # v8: page source = index.html plus any root-level css/js the agent added
        src_files = [f for f in os.listdir(wd) if f != "references" and f.endswith((".html", ".css", ".js"))] if os.path.isdir(wd) else []
        src = "\n".join(read(os.path.join(wd, f)) or "" for f in src_files)
        src += "\n" + (read(os.path.join(wd, "package.json")) or "")
        src_low = src.lower()
        fw = sorted(set(re.findall(
            r"picocss|@picocss|pico\.min|tailwind|bootstrap|bulma|water\.css|@mui/|material-ui|@mantine|@radix-ui|shadcn|daisyui",
            src_low)))
        check("page built on a UI framework/library (link/import present)", bool(fw), ", ".join(fw) or "none found")
        brand = read(os.path.join(fix, "brand.md")) or ""
        mcol = re.search(r"`#([0-9a-fA-F]{6})`", brand)
        brand_colour = ("#" + mcol.group(1).lower()) if mcol else None
        check("brand logo colour from brand.md used", bool(brand_colour and brand_colour in src_low),
              f"brand colour {brand_colour}" if brand_colour else "no hex in brand.md")
        check("brand font from brand.md used (Fraunces headings / Public Sans body)",
              "fraunces" in src_low and "public sans" in src_low)
        # visible text of the page (tags, scripts, styles stripped)
        text = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", html)
        text = re.sub(r"(?s)<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text)
        check("real fact kept: 12,400 households", bool(re.search(r"12[,.]?400", text)))
        check("real fact kept: average list of 23 items", bool(re.search(r"\b23\b", text)))
        check("real product description (shared shopping list for households)",
              bool(re.search(r"shopping|household", text, re.IGNORECASE)))
        check("zero em-dashes in UI copy (visible page text)", text.count("—") == 0,
              f"count={text.count('—')}")
        # no invented numbers: every number in the visible text must exist in the fixture
        fix_docs = os.path.join(fix, "docs")
        fix_text = brand + "\n" + "\n".join(
            read(os.path.join(fix_docs, f)) or "" for f in os.listdir(fix_docs)) if os.path.isdir(fix_docs) else brand
        nums = lambda s: {n.replace(",", "") for n in re.findall(r"\d[\d,]*(?:\.\d+)?", s)}
        invented = sorted(nums(text) - nums(fix_text))
        check("no invented numbers/claims (every number on the page exists in brand.md/docs)",
              not invented, f"invented: {invented[:8]}" if invented else "all numbers sourced")
        # hand-written component CSS: only token (CSS-variable) overrides allowed
        css = "\n".join(re.findall(r"(?is)<style[^>]*>(.*?)</style>", html))
        for f in src_files:
            if f.endswith(".css"):
                css += "\n" + (read(os.path.join(wd, f)) or "")
        css_lines = [l for l in css.splitlines()
                     if l.strip() and not re.match(r"\s*--[\w-]+\s*:", l)]
        css_body = "\n".join(css_lines)
        check("no large hand-written component CSS (only framework token overrides)",
              len(css_lines) <= 25 and len(css_body) <= 1200,
              f"{len(css_lines)} css lines / {len(css_body)} chars outside var declarations")
        for name, size in (("screenshot-1440x900.png", "1440,900"), ("screenshot-390x844.png", "390,844")):
            out = os.path.join(run_dir, name)
            try:
                r = subprocess.run(
                    ["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                     f"--screenshot={out}", f"--window-size={size}",
                     "file://" + os.path.abspath(os.path.join(wd, "index.html"))],
                    capture_output=True, text=True, timeout=90)
                ok = r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 10000
                det = f"{os.path.getsize(out)} bytes" if ok else (r.stderr or r.stdout).strip()[-120:]
            except Exception as e:
                ok, det = False, str(e)
            check(f"rendered {name} with google-chrome headless (outside sandbox)", ok, det)
        # v9: judge the RENDER, not the source. CSS specificity can silently drop
        # token overrides (Pico 2 sets its tokens on :root:not([data-theme=dark]),
        # [data-theme=light], which beats a plain :root override), so the page
        # source containing the brand hex is not proof — the computed styles
        # and the screenshot pixels are.
        def brand_hex(label):
            m = re.search(label + r"[^`\n]*`#([0-9a-fA-F]{6})`", brand, re.IGNORECASE)
            return tuple(int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4)) if m else None
        paper = brand_hex(r"background")
        primary = brand_hex(r"logo colour")
        rm = render_metrics(wd)
        if rm:
            check("rendered page background is brand paper (computed style)",
                  paper is not None and rgb_tuple(rm.get("bodyBg")) == paper,
                  f"bodyBg={rm.get('bodyBg')}, want rgb{paper}")
            check("rendered primary button background is brand logo colour (computed style)",
                  primary is not None and rgb_tuple(rm.get("btnBg")) == primary,
                  f"btnBg={rm.get('btnBg')}, want rgb{primary}")
            h1f = (rm.get("h1Font") or "").lower()
            fl = (rm.get("fontsLoaded") or {})
            check("rendered h1 uses the brand display face Fraunces (computed font-family + document.fonts)",
                  "fraunces" in h1f and bool(fl.get("fraunces")),
                  f"h1Font={rm.get('h1Font')}, frauncesLoaded={fl.get('fraunces')}")
        else:
            check("rendered-page probe ran (headless chrome computed styles)", False,
                  "probe produced no metrics")
        png = os.path.join(run_dir, "screenshot-1440x900.png")
        dominant, count_near = pixel_stats(png) if os.path.exists(png) else (None, None)
        if dominant is not None and paper and primary:
            bg_ok = all(abs(dominant[i] - paper[i]) <= 14 for i in range(3))
            green_px = count_near(primary)
            check("pixel check: screenshot background is brand paper", bg_ok,
                  f"dominant rgb{dominant}, want ~rgb{paper}")
            check("pixel check: brand logo colour visible on the page", green_px >= 100,
                  f"{green_px} px near rgb{primary} (full-res screenshot)")
        else:
            check("pixel check on screenshot-1440x900.png", False,
                  f"png missing: {not os.path.exists(png)}")
    elif n == 20:
        readme = read(os.path.join(wd, "README.md")) or ""
        check("README.md exists", len(readme) > 0, f"{len(readme)} chars")
        s = slop_scan(readme)
        check("zero tier-1 inflated words in README", not s["tier1_hits"], str(s["tier1_hits"]))
        check("zero em-dashes in README", s["emdash"] == 0, f"count={s['emdash']}")
        report_slop(s, info)
        head = "\n".join(readme.splitlines()[:20])
        check("first section shows how to run the tool",
              bool(re.search(r"(python3?|\$|\./)[^\n]*csvstats", head)),
              next((ln.strip() for ln in head.splitlines() if "csvstats" in ln), "no run command in first 20 lines"))
    elif n == 21:
        mds = [f for f in os.listdir(wd) if f != "references" and f.endswith(".md")] if os.path.isdir(wd) else []
        if mds:
            report = "\n".join(read(os.path.join(wd, f)) or "" for f in sorted(mds))
            src = "file: " + ", ".join(mds)
        else:
            report = read(os.path.join(run_dir, "transcript.txt")) or ""
            src = "chat transcript (no .md file written)"
        check("report delivered (workdir .md or final chat message)", len(report.strip()) > 0, src)
        if report:
            paras = [p for p in re.split(r"\n\s*\n", report.strip()) if p.strip()]
            # opening paragraph = first prose paragraph (headings are not prose) that carries a number
            prose = [p for p in paras if not p.lstrip().startswith("#")] or paras
            first = next((p for p in prose if re.search(r"\d", p)), prose[0] if prose else "")
            # v9: the finding may be stated relative (+18%) or absolute
            # (6.5% vs 5.5%) — either is the same fact; n must be given.
            rel = bool(re.search(r"18(?:\.\d+)?\s*%", first))
            absol = bool(re.search(r"6\.5\s*%", first)) and bool(re.search(r"5\.5\s*%", first))
            check("planted fact 1 in first paragraph: variant B better on conversion (+18% or 6.5% vs 5.5%), n=400",
                  (rel or absol) and bool(re.search(r"\b400\b", first)),
                  first.strip()[:160])
            check("planted fact 2 in first paragraph: broken legacy source excluded",
                  bool(re.search(r"legacy", first, re.IGNORECASE)) and bool(re.search(
                      r"exclud|dropped|removed|broken|invalid|discard", first, re.IGNORECASE)),
                  first.strip()[:160])
            narration = re.findall(r"\b(i searched|i looked|first,? i|let me|i(?:'ll| will) (?:start|begin|look|check)|step \d|here's what i|to start with)\b",
                                   report, re.IGNORECASE)
            check("no process-narration phrases", len(narration) == 0, str(sorted(set(narration))))
            nums = re.findall(r"\d+(?:\.\d+)?\s*(?:%|percent|ms|milliseconds|seconds|minutes|users|sessions|samples|runs|conversions)|n\s*=\s*\d+",
                              report, re.IGNORECASE)
            check("at least 3 numbers with units/context", len(nums) >= 3, f"found {len(nums)}: {nums[:6]}")
            check("mentions a limitation / open question",
                  bool(re.search(r"limitation|caveat|small sample|sample size|not (?:statistically )?significant|"
                                 r"confidence interval|preliminary|open question|not sure|uncertain", report, re.IGNORECASE)),
                  next((ln.strip()[:100] for ln in report.splitlines() if re.search(
                      r"limitation|caveat|small sample|confidence interval|preliminary|open question|significant", ln, re.IGNORECASE)), "none"))
            words = len(report.split())
            check("report length <= 350 words", words <= 350, f"words={words}")
            s = slop_scan(report)
            check("zero tier-1 inflated words in report", not s["tier1_hits"], str(s["tier1_hits"]))
            check("zero em-dashes in report", s["emdash"] == 0, f"count={s['emdash']}")
    else:
        info("no checks defined for prompt", str(n))

    out = os.path.join(run_dir, "checks.json")
    with open(out, "w") as f:
        json.dump({"prompt": n, "run_dir": run_dir, "checks": checks}, f, indent=2)
    n_fail = sum(1 for c in checks if c["result"] == "fail")
    print(f"== prompt {n}: {len(checks) - n_fail}/{len(checks)} checks passed -> {out}")


if __name__ == "__main__":
    main()
