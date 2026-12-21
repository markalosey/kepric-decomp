# The build b1 report — the verb registry's lane (packet build/b1, jikko)

- Packet: build/b1 (re-dispatched 2026-12-21 — the ledger-repair: the original dispatch's event lost in the parallel-write race, FR-MEM-0057; the birth record restored by the append-only heal; the report event stands)
- Landed 2026-12-21 by shinko — the member's report below (also in the ledger, projected at reports/build/b1.md).

## The module map

| File | Act | Lines |
|---|---|---|
| `src/kepric_decomp/harness/verb-registry.json` | NEW | 1 — the whole shape {"entries": []}, born empty, nothing staged |
| `src/kepric_decomp/harness/validates.py` | NEW | 360 — Entry, REGISTRY_PATH, validates(), main(); read-only by construction |
| `tests/test_validates.py` | NEW | 218 — 8 offline tests |
| `src/kepric_decomp/harness/__init__.py` | MODIFIED | 24 → 29 — the inventory line grown |

## The verification (verbatim)

- pytest (the suite): 96 passed, 16 deselected in 0.26s (test_validates.py alone: 8 passed in 0.05s)
- ruff: All checks passed!
- pyright: 0 errors, 0 warnings, 0 informations

## What main() prints on the born-empty registry

"registry: 0 entries — staged 0, ratified 0, retired 0" — one line, exit 0.

## Findings fixed in-turn / choices reported

The ride-along pyright priced the json.loads Any-narrowing (19 errors, then 5) — cured with the fires.py cast idiom; zero findings at the close, no ignores. Choices: the fixtures' verbs synthetic (inspect/weigh/archive — never the arm verbs, so no fixture implies a ratification the route has not made); the type checks ride the schema check (the closed-schema reading); the absent-data-file refusal implemented and pinned though outside the ruled five classes; validates() returns a tuple (the loads()/healthy() idiom). Not done (honest): nothing staged or ratified — the registry born empty; B4's staging and the ratify stage are the governed lane.

