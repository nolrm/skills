---
name: confidence-check
description: Check the current branch/uncommitted work for regressions before shipping - review the diff, run lint/typecheck/tests for affected packages, and report a confidence level with concrete risks. Use when the user asks "did we introduce a bug?", "double check everything works", "what's our confidence level?", or "make sure nothing broke".
---

# Confidence Check

## 1. Scope

- `git diff main...HEAD --stat` (fall back to `master` or the repo's actual default branch) plus `git status --short` (include uncommitted work).
- If this is a monorepo (`pnpm-workspace.yaml`, `turbo.json`, `packages/*`/`apps/*`), map changed files to workspace packages. Check each touched package's `package.json` to see which other workspace packages depend on it - those are "indirectly affected" even though their files didn't change.

## 2. Review the diff

Read the actual diff, not just the stat. Look for:

- Flag-off / toggle-off behaviour changed by accident - with any new flag or setting off, the old behaviour must be identical.
- Effects/listeners/subscriptions without cleanup, stale refs, changed dependency arrays.
- Shared state or shared data touched by more than one feature.
- API/DB field renames, or a new optional field read without a fallback.
- Money/cents or other numeric calculations - check rounding, and that historical records aren't retroactively recalculated when a rate/setting changes later.
- Hardcoded user-facing text where the project normally goes through an i18n layer; `console.*` where the project has its own logger.
- Tests changed so they pass rather than to match the intended behaviour.

## 3. Run checks

If the repo has a `verify` skill or script, it may already cover this; use it. Otherwise, for each affected package, in parallel where possible:

- lint (`pnpm -F <name> lint` / the repo's equivalent)
- typecheck (if the script exists)
- test

Don't fix anything in this step - just record results. If something is slow (e2e, integration), ask before running it unless the user already asked for that level.

## 4. Report

Keep it short:

```
Confidence: High / Medium / Low, plus one line on why

Checks
- <package>: lint ✓ typecheck ✓ tests ✓ (N passed)

Risks
- <specific risk, file:line, how likely, how to confirm>

Not covered
- <what wasn't tested, e.g. real external service, concurrent users>

Suggested manual checks
- 2–4 short scenarios
```

Rules:

- Report failures with the actual error output. Don't call something flaky without evidence (re-run once to check).
- "High" only if all checks ran and passed and the review found nothing real.
- Offer to fix real issues found, but don't fix them unless asked.
