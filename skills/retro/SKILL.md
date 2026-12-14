---
name: retro
description: Review a finished or in-progress agent session and propose improvements to the repo's agent setup (checks, docs, standards, steering files, skills, tool habits). Use when the user says "retro", "what went wrong this session", "how do we stop this happening again", or asks to improve CLAUDE.md, AGENTS.md or the guardrails after a long session. Proposes only; never edits unasked.
---

# Retro

Find what cost the session time or caused mistakes, and propose the smallest durable fix for each.
Output is a ranked list of proposals. Do not edit any file until the user picks.

## 1. Get the session record

- **Amp:** the current thread is already in your context. Review it directly; for an older thread,
  ask the user for its link or ID.
- **Claude Code:** transcripts are large (10+ MB is normal) and contain credentials, so never read
  one directly. Run the bundled digest. It reads the active profile from `$CLAUDE_CONFIG_DIR`
  (falls back to `~/.claude`), redacts secrets and prints about 300 lines:

  ```
  python3 "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/retro/digest.py"            # latest session here
  python3 "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/retro/digest.py" --list     # pick another
  python3 "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/retro/digest.py" <id-prefix>
  ```

  If the skill lives somewhere else (for example a repo's `.claude/skills/retro/`), run
  `digest.py` from that folder instead.

The digest lists the user's prompts, tool usage, calls blocked by permissions, failed calls,
repeated failures, and the most edited and re-read files. Drill into only the moments it flags:
grep the transcript around a timestamp for the specific tool call, and quote at most one line.
Never paste credentials, keys or connection strings, even if one shows up.

## 2. Read what already exists

Before proposing anything, read the repo's current guardrails so you never reinvent them:

- Check commands: `package.json` scripts, build-tool lint or check scripts, CI workflows,
  pre-commit and pre-push hooks (`git config core.hooksPath`).
- Steering files: `CLAUDE.md`, `AGENTS.md`, `.claude/rules/`, and wherever the repo keeps
  standards (`CODING_STANDARDS.md`, `.contextkit/standards/`, `docs/`). Note their size.
- Existing skills in the profile and in the repo.

A check that exists but isn't wired into CI or the hook, or is silently broken, is a finding. A
repo with no guardrail at all is also a finding.

## 3. Find candidates

Only report something you can point to in the session:

- **Automated check missing or unwired.** A mistake a check could catch (lint, types, tests, a
  filesystem or SQL test, a startup assertion), or a check that only runs by hand.
- **Standards rule.** A mistake a reviewer would flag. Classify it first: a mechanical violation
  (fixed syntax pattern, banned API, import shape, file location) gets a deterministic check - a
  lint rule, hook or CI job, whichever is cheapest here. Prose rules only for genuine judgement
  calls.
- **Navigation.** Many calls spent finding a file or learning a hidden dependency. Propose a
  pointer in the doc the agent already reads, not a new doc.
- **Information access.** A crucial fact was unavailable: dev server logs, read-only access to a
  service, a blocked command the user had to run themselves. The digest's "blocked by permissions"
  section feeds this. Propose a specific permission rule or runbook, and say which commands.
- **Tool economy.** Huge outputs, the same failing command repeated, commands that hang. Propose a
  shorter path or a one-line warning.
- **Steering bloat.** Always-loaded instructions that no longer change behaviour, or that belong
  in a standard, a check or a skill. Only raise this when a file is large.
- **Went well, leave alone.** One or two practices that worked and should not be churned. This
  stops the retro from only ever adding rules.

## 4. Where a fix belongs

Pick the lightest home that actually changes behaviour:

1. A deterministic check (works for every agent and human; no one has to remember it).
2. A pointer or a line in the doc already read for that area.
3. A rule in the standards file, read at review time.
4. `CLAUDE.md` or `AGENTS.md` only for navigation pointers and hard rules. They load into every
   session; do not grow them.
5. A skill, only when the knowledge is large or user-invoked. Then decide **which** skill:
   - Specific to this repo or product -> the project's own skill (for example `<project>-ux`,
     `<project>-ui`), under its "Mistakes our reviews keep finding" list.
   - The same lesson already seen in a second project -> the global method skill (`ux-design`,
     `ui-design`, `ship-it`, `confidence-check`, `cleanroom`, `retro`), and remove it from the project skills.
   - Never put employer, client or internal-system details in a global skill.

Prefer editing an existing doc over writing a new one. If the fix is already written down, the
finding is that the agent didn't see it; say where to surface it instead.

## 5. Present

Rank by severity: session time lost x likelihood of recurring. Per candidate, exactly this shape:

```
N. <one-line title>   [category]   severity: high|medium|low
   Evidence: <timestamp or turn> - <one quoted line, redacted>
   Fix: <the smallest change> -> <file or place it goes>
   Cost: <size of the change, anything it could break>
```

Finish with the "went well" notes and a single question: which numbers to apply. Apply nothing
without an answer. When applying, make each change a small edit and show the diff.

## Style

Write proposals the way you'd write steering text for an agent: short, concrete, no hedging, no
repeated rationale, no em dashes.
