# Test scenarios: <system name>

One row per scenario, written from the spec. Every inventory ID must appear in at least one `Covers` cell, or be listed under Gaps.

Levels (testing trophy): static, unit, integration, e2e, parity.

- static: types and lint
- unit: a few, for pure logic
- integration: the bulk, network mocked
- e2e: real backend, required for every write (act, reload, check)
- parity: old and new on the same input, outputs diffed

| ID | Covers (inventory IDs) | Level | Role | Steps | Expected | Proof | State |
|---|---|---|---|---|---|---|---|

## Edge cases per scenario

Empty, loading, error, offline, permission denied, large data, double submit, reload mid-save.

## Gaps

| Inventory ID | Why no scenario | Decision |
|---|---|---|
