---
name: ship-it
description: Finish a change in one go - verify, check and update docs, commit with a conventional message, flag any pending DB migrations, then push. Use when the user says "ship-it", "ship it", or "check docs, commit and push". Named ship-it so it does not clash with Claude Code's built-in /ship.
---

# Ship it

Asking to ship counts as the user asking to commit and push for this run only.

If the repo has its own release or ship rules (a repo-level `<project>-ship` skill, `RELEASING.md`,
`.contextkit/standards/workflows.md`), follow those where they differ from this file.

## 0. Pre-flight

- `git branch --show-current` and `git status --short`. If there's nothing to commit and nothing
  to push, say so and stop.
- `git log -5 --oneline` to pick up this repo's actual commit style (scope names, ticket prefixes
  if any, attribution footer) instead of assuming one.
- If the branch is `main`/`master`, check whether this repo's history pushes straight to main or
  goes through PRs. Match what the repo already does; don't invent a branching requirement.
- If pushing straight to a shared branch, `git pull --rebase --autostash` first so the push isn't
  rejected.

## 0.5 Verify

If the repo has a `verify` skill or script, run it first and stop on a failing verdict. Include
its "Ran / Skipped / Not verified" lines in the final summary. Skip for docs-only changes.

## 1. Check docs

Run the `check-docs` skill or command (apply mode, not `check`) if the repo has one; otherwise find
READMEs and `docs/` that reference the changed code and apply clear, factual updates. If something
needs judgement (a new section, rewriting a design doc), list it and ask.

## 2. Commit

- Review `git status --short`. Stage the files that belong to this work **by name**. Never
  `git add -A` or `git add .`; leave out `.env*`, screenshots, scratch files and anything
  unrelated. If in doubt, list them and ask.
- If the repo defines a format or lint-fix script for the affected packages, run it and re-stage.
- Write the message in the style from `git log -5` (`type(scope): description`, ticket prefix if
  the repo uses one; use a repo `commit-message` skill if there is one). Append whatever
  attribution footer the current session's instructions specify; never hardcode one here.
- Commit, then `git show --stat HEAD` to confirm only the intended files landed.

## 3. Check DB

Only if the repo has a migrations directory (`supabase/migrations/`, `prisma/migrations/`, ...)
and this commit touches it.

- List the new migration files being shipped.
- Find how this repo applies migrations to production: a manual-dispatch workflow, a documented
  CLI flow, or a runbook. Migrations usually have to reach production before the code that reads
  them.
- Report what's pending and how to apply it. **Never apply a migration to a production or hosted
  database without the user explicitly asking in this conversation**, always dry-run first, and
  never run a destructive reset against production.

## 4. Push

- Push the current branch (set upstream on first push if needed). Let the repo's pre-push hook run.
- If the repo works through PRs and `gh` is authenticated **as the right account for this repo**,
  open one: title from the commit subject, short factual body. Otherwise just push and report.
- On failure: show the error, fix it if it's a format, type or lint issue, commit the fix and push
  again. Never force-push or use `--no-verify`.

## 5. Done

One short summary:

```
Verify: <ran / skipped / not verified>
Docs:   updated <files> / none needed / <items needing input>
Commit: <sha> <subject> (<N> files)
DB:     no migrations / <N> pending - <how to apply> / applied (if explicitly asked)
Push:   <branch> pushed · PR: <url> / skipped (direct to main)
```

Stop at the first failure, show the error, and don't force-push or apply DB changes to work around
it.
