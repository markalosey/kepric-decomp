<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — harness/fires

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T02:35:36Z |
| 2 | report | jikko | 2026-12-18T02:51:05Z |
## Reported by jikko — 2026-12-18T02:51:05Z

# THE HARNESS FIRES — APPLIED (packet harness/fires, 2026-12-18)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the one-file apply (the header's count corrected from the composed 262 to the tool-measured 255, then +1 at the in-turn pyright cures — 256 on disk); the eight strict-pyright findings cured same-turn with two minimal deltas, behavior-identical (the cast after the proven guard, the annotation in _parse_of — the composed isinstance-narrowing's dict[Unknown, Unknown] the cause; the patch tool's findings-contract held, never a batch pile); the eleven symbols at their lines; the nine receipt fields at _receipt (:122-134); the plain return form carried; lint zero/zero with zero suppressions; no fire, no corpus read — the one-item law's ninth sized ask, landed.]

THE RETURN VERBATIM:

**APPLY RECEIPT** — `src/kepric_decomp/harness/fires.py` created at the tree root. The verbatim header refused mechanically (`-1,0 +1,262` vs the body's 255 post-image lines); corrected to `+1,255` per the dispatch's authorization, applied (1 hunk). The apply then surfaced 8 strict-pyright findings; fixed in-turn per the patch tool's contract with two minimal deltas, behavior-identical (guard, control flow, logic byte-unchanged): `cast(dict[str, Any], parsed)` after the proven guard + `items: list[Any] | None` annotation in `_parse_of` (the composed isinstance-narrowing produced `dict[Unknown, Unknown]`), and `_ask`'s `receipts: list[dict[str, Any]] = []` (the annotation `fires()` already carries). Net: +1 line, `from typing import Any, cast`.

**READ-BACK** — 256 lines, 8404 bytes, LF. Eleven symbols present: `ASK_PATH` (61), `DIST` (62), `ARCHIVE` (63), `CANONICAL` (64), `_parse_of` (67), `_measured_of` (94), `_receipt` (111), `_ask` (138), `fires` (164), `_write` (224), `main` (239). Nine fields at `_receipt` (122-134): run, lane, family, label, attempt, request, raw, measured, verdict. Content otherwise verbatim — docstring, the plain `return tuple(receipts)` (221), the rework loop at `REWORK_BOUND`, the two receipt homes, main's summary. No fire, no corpus read.

**LINT STATE** — `uv run ruff check .` → all checks passed; `uv run pyright` → 0 errors, 0 warnings, 0 informations. Zero suppressions (no ignore anywhere). Committed nothing.
