---
name: cleanroom
description: Migrate a codebase or app from one framework or language to another (AngularJS to React, Vue 2 to 3, Python to Go, anything to anything) by inventorying the old system, writing a behaviour spec and test scenarios, building from the spec only, then proving parity. Use when the user says "migrate this app/module to Y", "rewrite the app in Y", "port the legacy app", "clean-room", or "replace the legacy app". Not for refactoring or rewriting a single function or file. Experimental.
---

# Cleanroom migration

Build the new system from observed behaviour, not from the old code. The running old system is the oracle. Keep this loose: you explore, the rules below only stop the known failure modes.

This is the engineering sense of clean-room. It is not a legal clean-room and not legal advice.

**Status: experimental.** Used on one migration so far, and only partly clean-room there. Note what worked and what didn't, and feed it back here.

**Where the files live:** copy the templates into `docs/migration/<name>/` in the project (or wherever the repo keeps plan docs) and fill them in there. Delete them once the migration ships and the old system is gone; keep only decisions worth a permanent home.

## Phases

Four phases. A barrier sits between 2 and 3.

### 1. Inventory (you may read and run the old system)

- Run it. List everything it does: routes, controls, messages, permissions, API calls, states, roles, background work, and every entry point into it from outside.
- Fill `templates/inventory.md`. One row per item, each with a stable ID.
- Record goldens (inputs and outputs) on the untouched old system before any build starts.
- Write behaviour, not summaries of the code. Anything you could not observe is an open question.

### 2. Spec and scenarios (uses phase 1 output only)

- `templates/spec.md`: what the system does, by feature, in plain words.
- `templates/scenarios.md`: test scenarios written from the spec. Each names the inventory IDs it covers.
- Coverage check: every inventory ID appears in a scenario, or is listed under Gaps with a decision. Run this check yourself and report the gaps.
- A human reviews the spec and scenarios before phase 3. Do not guess unclear behaviour. Log it as a question.

### 3. Build (spec and scenarios, plus the target stack)

- Do not open the old source. Run this phase as a fresh session or a subagent whose prompt holds only the spec, the scenarios and the target stack, and no paths into the old code. The barrier is a convention you enforce through that setup, not a technical lock.
- One slice at a time. Write the scenario's test first, then the code.
- Put the new code behind a flag or router seam so the old system keeps running.
- If the spec cannot answer something, send the question back to phase 1. Only the answer comes forward, never the code. Log it in `templates/decision-log.md`.

### 4. Prove

- Run old and new on the same inputs and diff the outputs (parity).
- For writes: act in the new app, reload, then check the same data through the old app.
- Check the tests can fail (break something small and see one go red). A test that cannot fail proves nothing.
- A difference is a bug until a human logs it as an intended change. No silent improvements.
- Update `templates/scorecard.md`. Work screen by screen or feature by feature.
- Before calling a slice done, run the repo's `verify` skill or script if it has one, then `confidence-check`.

## Where each scenario's test goes (testing trophy)

Most tests at the integration level, few at the ends, types and lint under everything.

| Level | Use for |
|---|---|
| static | types, lint |
| unit | pure logic only |
| integration | the bulk: components or handlers with the network mocked |
| e2e | real backend. Required for every write: act, reload, check |
| parity | old against new on the same input |

The trophy is a rule of thumb for new code. A migration needs more e2e and parity than it suggests, because mocks do not know the backend's real rules. Pick the level per scenario, and never let a mock be the only proof of a write.

## Rules

- "Wired" is not "correct". A control that exists and a mock that passes prove nothing. A real save and reload does.
- Tests you write after the build describe your build. Goldens come from the old system.
- Done for a slice: inventory rows covered, test written first, parity green, writes persist after reload, empty, loading and error states checked, each role checked, accessibility checked for UI, scorecard updated.
- Keep the inventory, scenarios, scorecard and decision log in files. Do not rely on chat history.
- When in doubt, leave it out and ask.

## Traps that hit every migration

- Entry points beyond the main one: dashboards, tiles, redirects, emails, old bookmarks. List them in phase 1.
- Backend rules that mocks do not enforce. Record real responses in phase 1.
- Permissions: copy the observed rule set. Do not add gates the old system did not have.
- Feature flags can be missing in a test environment. Force the flag in tests, and still check the real one at rollout.
- Shared providers (auth, toasts) nested twice can break the host app.
- Reloading before a save finishes cancels it. Wait for the write, then reload.

## Humans decide

Stop and ask before:

- deleting data, including by pattern
- pushing, opening PRs, publishing
- spending money
- anything with real user data (use dedicated test accounts only)
- design differences from the old system
- licences outside the project's allowlist
- anything these rules do not clearly cover

Never print tokens, headers or cookies. Filter test output.

## Where it does not fit

Security-critical or financial calculations, undocumented business rules you cannot observe, real-time performance limits. Do phase 1 only, then have a person own the build.

## Files

`templates/`: `inventory.md`, `spec.md`, `scenarios.md`, `scorecard.md`, `decision-log.md`. Copy into `docs/migration/<name>/` and fill in.
