#!/usr/bin/env python3
"""Compact digest of a Claude Code session transcript, for the retro skill.

Finds the session under the active profile ($CLAUDE_CONFIG_DIR, i.e. claude-p -> ~/.claude-personal,
claude-w -> ~/.claude-work; falls back to ~/.claude), then prints prompts, tool usage, failures,
repeated mistakes and hot files. Never prints the raw transcript, and redacts credentials.

Usage:
  digest.py                      most recent session for the current directory's project
  digest.py <session-id-prefix>  a specific session in this project
  digest.py --list               recent sessions in this project (id, title, size, last modified)
  digest.py --all-projects <id>  search every project dir for the session id
  digest.py --max-lines 400      cap the output (default 350)
"""
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

REDACT = [
    (re.compile(r"eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"), "<jwt>"),
    (re.compile(r"\b(sb_secret|sb_publishable|sk_live|sk_test|rk_live|pk_live|whsec|ghp|gho|xox[bap])_[A-Za-z0-9_\-]{8,}"), "<key>"),
    (re.compile(r"\bsk-[A-Za-z0-9_\-]{16,}"), "<key>"),
    (re.compile(r"(postgres(?:ql)?://[^:\s/]+:)[^@\s]+@"), r"\1<pw>@"),
    (re.compile(r"(?i)((?:api[_-]?key|secret|token|password|passwd)\s*[=:]\s*)['\"]?[A-Za-z0-9_\-./+]{12,}"), r"\1<redacted>"),
]
NOISE_PREFIXES = ("<local-command", "<command-name", "<system-reminder", "[SYSTEM NOTIFICATION", "<task-notification")


def redact(s):
    for rx, repl in REDACT:
        s = rx.sub(repl, s)
    return s


def clip(s, n):
    s = " ".join(str(s).split())
    s = redact(s)
    return s if len(s) <= n else s[: n - 1] + "…"


def config_dir():
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser()


def project_dir(cfg):
    slug = re.sub(r"[^A-Za-z0-9]", "-", os.getcwd())
    return cfg / "projects" / slug


def title_of(path):
    title = ""
    try:
        with open(path, errors="replace") as f:
            for line in f:
                if '"ai-title"' in line:
                    try:
                        title = json.loads(line).get("aiTitle", title)
                    except ValueError:
                        pass
    except OSError:
        pass
    return title


def find_session(arg, all_projects):
    cfg = config_dir()
    dirs = [p for p in (cfg / "projects").iterdir() if p.is_dir()] if all_projects else [project_dir(cfg)]
    files = []
    for d in dirs:
        if d.is_dir():
            files += list(d.glob("*.jsonl"))
    if not files:
        sys.exit(f"No sessions found under {cfg}/projects for this directory. Profile dir: {cfg}")
    files.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    if arg:
        hits = [p for p in files if p.stem.startswith(arg)]
        if not hits:
            sys.exit(f"No session starting with '{arg}' (profile {cfg}). Try --list or --all-projects.")
        return hits[0]
    return files[0]


def blocks(msg):
    c = (msg or {}).get("content")
    if isinstance(c, str):
        return [{"type": "text", "text": c}]
    return c if isinstance(c, list) else []


def result_text(x):
    c = x.get("content")
    if isinstance(c, list):
        return " ".join(b.get("text", "") for b in c if isinstance(b, dict))
    return str(c or "")


def main():
    args = sys.argv[1:]
    max_lines = 350
    all_projects = "--all-projects" in args
    if "--max-lines" in args:
        i = args.index("--max-lines")
        max_lines = int(args[i + 1])
        del args[i : i + 2]
    args = [a for a in args if not a.startswith("--") or a == "--list"]

    if "--list" in args:
        cfg = config_dir()
        files = sorted(project_dir(cfg).glob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)[:15]
        print(f"profile: {cfg}")
        for p in files:
            print(f"{p.stem[:8]}  {p.stat().st_size // 1024:>7} KB  {clip(title_of(p), 70)}")
        return

    path = find_session(args[0] if args else None, all_projects)
    out = []
    prompts, tool_counts, bash_cmds = [], Counter(), []
    errors, denials = [], []
    edited, read = Counter(), Counter()
    first_ts = last_ts = None
    pending = {}  # tool_use_id -> (name, brief)
    fail_sigs = Counter()
    n_assistant = n_user = 0

    with open(path, errors="replace") as f:
        for line in f:
            try:
                d = json.loads(line)
            except ValueError:
                continue
            ts = d.get("timestamp")
            if ts:
                first_ts = first_ts or ts
                last_ts = ts
            t = d.get("type")
            if t == "user" and not d.get("isMeta"):
                n_user += 1
                for b in blocks(d.get("message")):
                    if b.get("type") == "text":
                        txt = b.get("text", "")
                        if txt.strip() and not txt.lstrip().startswith(NOISE_PREFIXES):
                            prompts.append((ts, clip(txt, 300)))
                    elif b.get("type") == "tool_result":
                        tid = b.get("tool_use_id")
                        name, brief = pending.get(tid, ("?", ""))
                        text = result_text(b)
                        if b.get("is_error"):
                            kind = "DENIED" if re.search(r"auto mode classifier|Permission for this action|user (?:doesn't want|declined|rejected)|tool use was rejected", text, re.I) else "ERROR"
                            rec = (ts, name, brief, clip(text, 220))
                            (denials if kind == "DENIED" else errors).append(rec)
                            fail_sigs[(name, clip(text, 60))] += 1
            elif t == "assistant":
                n_assistant += 1
                for b in blocks(d.get("message")):
                    if b.get("type") == "tool_use":
                        name, inp = b.get("name", "?"), b.get("input") or {}
                        tool_counts[name] += 1
                        brief = ""
                        if name == "Bash":
                            brief = clip(inp.get("command", ""), 170)
                            bash_cmds.append(brief)
                        elif name in ("Edit", "Write", "NotebookEdit"):
                            fp = inp.get("file_path", "")
                            edited[fp] += 1
                            brief = fp
                        elif name == "Read":
                            fp = inp.get("file_path", "")
                            read[fp] += 1
                            brief = fp
                        else:
                            brief = clip(json.dumps(inp), 100)
                        pending[b.get("id")] = (name, brief)

    def add(s=""):
        out.append(s)

    add(f"SESSION {path.stem}  profile={config_dir()}")
    add(f"title: {clip(title_of(path), 100)}")
    add(f"span: {first_ts} -> {last_ts}   user msgs: {n_user}   assistant msgs: {n_assistant}   file: {path.stat().st_size // 1024} KB")
    add()
    add(f"== USER PROMPTS ({len(prompts)}) ==")
    for ts, p in prompts[:60]:
        add(f"- [{(ts or '')[11:16]}] {p}")
    if len(prompts) > 60:
        add(f"  … {len(prompts) - 60} more")
    add()
    add("== TOOL USE ==")
    add(", ".join(f"{k}:{v}" for k, v in tool_counts.most_common()))
    add()
    add(f"== BLOCKED BY PERMISSIONS / CLASSIFIER ({len(denials)}) ==")
    for ts, name, brief, text in denials[:25]:
        add(f"- [{(ts or '')[11:16]}] {name}: {brief}  =>  {text}")
    add()
    add(f"== FAILED TOOL CALLS ({len(errors)}) ==")
    for ts, name, brief, text in errors[:40]:
        add(f"- [{(ts or '')[11:16]}] {name}: {brief}  =>  {text}")
    if len(errors) > 40:
        add(f"  … {len(errors) - 40} more")
    add()
    repeats = [(k, v) for k, v in fail_sigs.items() if v >= 2]
    add("== REPEATED FAILURES (same tool + same error 2+ times: candidate for a rule or a check) ==")
    for (name, sig), v in sorted(repeats, key=lambda kv: -kv[1])[:12]:
        add(f"- x{v} {name}: {sig}")
    add()
    add("== HOT FILES ==")
    add("most edited: " + ", ".join(f"{Path(k).name}:{v}" for k, v in edited.most_common(8)))
    add("most re-read: " + ", ".join(f"{Path(k).name}:{v}" for k, v in read.most_common(8) if v >= 3))
    add()
    long_cmds = sorted(bash_cmds, key=len, reverse=True)[:5]
    add("== LONGEST BASH COMMANDS (token-heavy habits?) ==")
    for c in long_cmds:
        add(f"- {c}")

    if len(out) > max_lines:
        out = out[:max_lines] + [f"… truncated at {max_lines} lines (use --max-lines)"]
    print("\n".join(out))


if __name__ == "__main__":
    main()
