<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — battery/signals-pins-exact

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-11T05:39:04Z |
| 2 | report | jikko | 2026-12-11T05:42:45Z |
## Reported by jikko — 2026-12-11T05:42:45Z

THE EXACT-TASK APPLY — the battery's new pins (packet battery/signals-pins-exact, 2026-12-11). [Filed by the convenor from the member's verbatim return — shinko]

APPLIED: hunk count 1 — one file (tests/test_golden_battery.py), one hunk (@@ -552,7 +552,358 @@), applied verbatim at its stated location: pins 17-37 land directly after the determinism pin. The read-back comparison confirms a verbatim landing, including the diff's literal spellings (HYHENATED_BINARY_LANE, and the pin-31 test name's spelling — preserved per the no-recomposition order, flagged for the convenor, not changed; the rename cure owed).

LINT (quoted): uv run ruff check . — All checks passed!

THE BATTERY: 9 failed, 28 passed in 0.12s — all 16 pre-existing pins still pass (no regression). The 21 new pins split 9 RED / 12 green, the RED falling exactly on the four ruled absences: THE CLUSTER DIALECT ABSENT — pin 17 (engine returns "0 work items counted (no list dialects counted)" for CLUSTER_TEXT); pin 22 (the numbered dialect counts the choice line once, but the found reads "1 work items" plural against the ruled singular). THE RESOLUTION LEXICONS ABSENT — pins 25/26/27 (the dialect-less empty string instead of the resolution-naming form). THE PURITY VETO ABSENT — pins 24/29 (assert 0 == 1 at the exit_code). THE ADVISORY FIELDS ABSENT — pins 34/37 (KeyError: 'advisory').

THE 12 GREEN NEW PINS (18-21, 23, 28, 30-33, 35, 36) pass by absence, not by luck: the exclusion pins assert FOUND_EMPTY, which the dialect-less engine yields by construction, and pins 35/36 hold on today's prompt-lane and determinism surfaces — they become the guards the future engine work must not break. One honest delta against the dispatch's framing: "every new pin fails" did not hold literally — the RED is confined to the nine pins demanding new engine surfaces.

LANDED LINE COUNT: 909 lines (was 558; +351 — the hunk's 358 new lines replacing 7 context lines).

NOT DONE: no engine changes (none asked — the pins are the spec for the engine leg); the two flagged spellings owed the rename cure at the next leg.
