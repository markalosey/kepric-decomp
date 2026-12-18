<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — harness/skip-cure

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T14:19:47Z |
| 2 | report | jikko | 2026-12-18T14:24:37Z |
## Reported by jikko — 2026-12-18T14:24:37Z

# THE HARNESS SKIP-CURE — APPLIED (packet harness/skip-cure, 2026-12-18)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the three applies (fires.py 7 hunks — row_items threaded through the chain, the whole arm carrying the row's items; scores.py 1 hunk — the skip check reading row_items; tests 4 hunks — the fixture, the schema set, the new pin); the pins 15/15, the suite 73, lint zero/zero — battery 2's cure 2 of 3 landed: the opening-move-stop class priced by a counter from battery 2, never a raw-read-only finding again.]

THE RETURN VERBATIM:

**harness/skip-cure — RETURN (compact)**

**The three applies:**
- `src/kepric_decomp/harness/fires.py` — APPLIED, 7 hunks (row_items threaded `_measured_of` → `_receipt` → `_ask`; the whole arm's call carries `row_items=items`; strategy/decomposed at default `()`)
- `src/kepric_decomp/harness/scores.py` — APPLIED, 1 hunk (the skips block reads `measured.get("row_items")`)
- `tests/test_harness.py` — APPLIED, 4 hunks (fixture param + measured dict, schema pin's set, the new pin `test_skips_of_the_whole_lanes_row_items` appended)

**The pins:** `tests/test_harness.py` — **15 passed, 0 skipped** (0.11s; the new pin green)

**The whole suite:** **73 passed, 16 deselected** (walk/refire deselected per addopts) — green whole

**The lint state:** ruff check — all checks passed, zero findings; pyright strict — 0 errors, 0 warnings, 0 informations; zero suppressions

No serve fired. Nothing committed — the landing is the convenor's act.
