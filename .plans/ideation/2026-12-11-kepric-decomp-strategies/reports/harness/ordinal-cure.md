<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — harness/ordinal-cure

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T14:07:37Z |
| 2 | report | jikko | 2026-12-18T14:18:50Z |
## Reported by jikko — 2026-12-18T14:18:50Z

# THE HARNESS ORDINAL-CURE — APPLIED (packet harness/ordinal-cure, 2026-12-18)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the three applies (fires.py 7 hunks — the receipt/_ask signatures, the dict field, both loops enumerated, all four calls; scores.py 1 hunk — the label#ordinal join; tests 4 hunks — the fixture, the field set, the per-row pin); the anchor correction honest and correct (the composed "after lane" placement a syntax error — the defaulted param before required ones; "after label" the earliest legal anchor, behavior-neutral); the pins 14/14, the suite 72, lint zero/zero — battery 2's cure 1 of 3 landed, the store-collision dead.]

THE RETURN VERBATIM:

**REPORT — packet harness/ordinal-cure (jikko):**

**Applies (3/3, each its own invocation, clean — no findings):**
1. `src/kepric_decomp/harness/fires.py` — APPLIED, 7 hunks (receipt + `_ask` signatures gain `ordinal: int`; receipt dict gains `"ordinal"`; both loops `enumerate`, all four `_ask` calls carry it).
2. `src/kepric_decomp/harness/scores.py` — APPLIED, 1 hunk (`_lane_score` rows keyed `f"{label}#{ordinal}"` — the true per-row grain).
3. `tests/test_harness.py` — APPLIED, 4 hunks (fixture param + dict, `RECEIPT_FIELDS`, the pin `test_per_row_joins_on_the_ordinal`).

**One anchor correction (mechanical, the bodies governing):** the fixture's `ordinal: int = 1` placed after `label: str,` — "after `lane: str,`" as composed is a Python syntax error (defaulted param before the required `family`/`label`) and would break every existing call; after `label` is the earliest legal anchor, behavior-neutral (all old calls keyword-based, default 1).

**Verifies:**
- Pins: **14 passed, 0 skipped** (the new pin green, the fixture's default keeps the old cases whole).
- Whole suite: **72 passed** (16 deselected — the standing `addopts` marker-gated walk/refire lanes).
- Lint: **zero findings, zero suppressions** (ruff: all checks passed); pyright strict: 0 errors, 0 warnings.
- No serve fire. Nothing committed — the landing is the convenor's.
