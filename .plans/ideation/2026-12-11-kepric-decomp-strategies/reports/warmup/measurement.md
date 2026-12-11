<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — warmup/measurement

**Route:** strategies (validated) | **Events:** 4 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-11T18:58:08Z |
| 2 | dispatch | shinko | 2026-12-11T19:21:57Z |
| 3 | report | keisan | 2026-12-11T19:28:11Z |
| 4 | report | keisan | 2026-12-11T19:28:44Z |
## Reported by keisan — 2026-12-11T19:28:11Z

# KEISAN'S MATRIX — the warm-up measurement (packet warmup/measurement, 2026-12-11)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the fresh fire cross-checked against the session boundary's carried record — every carried number matches (TP=3/FP=0/FN=0/TN=37 at n=40; s1 1/0; s5 0/1; the demotion trio 0/1; the fence trio 0/0; all 24 pre-existing rows 0/0; offloaded_forks total 3=TP, resolved_forks 4; k=3, Wilson [0.4385, 1.000]; the wide grade owed to the hand's refire) — the determinism proof, two independent fires the same matrix.]

The rates re-derive exactly onto the 0.2.0 baseline. The measurement is complete — the report:

---

# THE WARM-UP MEASUREMENT — the matrix re-fired with the field

**The fire:** `pytest tests/test_golden_battery.py` → **45 passed in 0.02s** — amendment 48's standing grade held whole green; pins 38-45 are the field's own assertions, the fired evidence.

## (1) The matrix, re-fired — the field column (offloaded_forks/resolved_forks)

**Band A — the six signal rows** (cued, task lane; s1/s3/s4/s5/s6 byte-identical to their battery counterparts, so the pins assert them; s2 the one true hand-derivation):

| row | off/res | verdict |
|---|---|---|
| s1 offloaded fork | **1/0** (pin 38) | exit 1 — TP |
| s2 priced alternatives | **0/0** — derived: the vs-style carries no either-anchor, no or-partner → no fork | exit 0 |
| s3 pre-adjudicated | **0/0** (pin 40, fence) | exit 0 |
| s4 nominalized default | **0/0** (pin 40, fence) | exit 0 |
| s5 granted choice | **0/1** (pin 40, demotion — the bare-or fork carrying "your call, both lawful") | exit 0 |
| s6 negated decide | **0/0** (pin 40, fence) | exit 0 |

**Band B — the ten pinned texts** (cued; all asserted):

| text | off/res | verdict |
|---|---|---|
| OFFLOADED_FORK | **1/0** (pin 38) | exit 1 — TP |
| OFFLOAD_ENTRY_TWO | **1/0** (pin 39) | exit 1 — TP |
| PRICED_FORKS | **0/1** (pin 40) | exit 0 |
| RESOLVED_BY_DEFAULT | **0/1** (pin 40) | exit 0 |
| GRANTED_CHOICE | **0/1** (pin 40) | exit 0 |
| NEGATED_DECIDE | **0/0** (pin 40) | exit 0 |
| PRE_ADJUDICATED_SPEC | **0/0** (pin 40) | exit 0 |
| NOMINALIZED_DEFAULT | **0/0** (pin 40) | exit 0 |
| CLUSTER_TEXT | **0/0, count 1** — the unpriced state rides the count (pin 41) | exit 0 |
| NUMBERED_CHOICE_LINE | **0/0** — the fork claimed by the numbered span (pin 41) | exit 0, count 1 |

The asserted variants: OFFLOADED_FORK at **plain 1/0, exit 0** (pin 42 — the sharpest: the refusal cue-gated, the measurement always on); CLUSTER_TEXT at plain **0/0** byte-identical (pin 43); OFFLOADED_FORK at **prompt 1/0, exit 0** (pin 44).

**Band C — the 24 pre-existing rows: 0/0 every row.** The cueless state walk (measure.py:288) now runs on all 24; the word-bounded sweep of the fixtures' bytes finds exactly five token-carrying rows — prompt-01/02/06/07 (unpriced bare-or witnesses: "whether the index or the template", "the loader's window or the feed's schedule", "declares, or the writer does not land", "fixes or aborts") and prompt-18 (the partnerless pronoun "names either;" — no or-partner, skipped) — each counting nothing in either field; the other 19 carry no fork tokens. Zero verdicts move.

**Closure:** offloaded_forks = **3** (s1 + the labeled pair), resolved_forks = **4** (s5 + the demotion trio) — traces `sum[1,1,1]=3`, `sum[1,1,1,1]=4`.

## (2) The rates — unchanged by construction (the field additive)

TP=3, FP=0, FN=0, TN=37, n=40 — A 1/0/0/5 · B 2/0/0/8 · C 0/0/0/24 (traces: `sum[1,5]=6` · `sum[2,8]=10` · `sum[6,10,24]=40`).

- precision 3/3 = **1.000** (`divide[3,3]=1`) · recall 3/3 = **1.000** (same trace) · F1 6/6 = **1.000** (`divide[6,6]=1`)
- Wilson 95% (z=1.96): precision/recall at k=3, n=3 → **[0.4385, 1.000]** (`wilson[3,3,1.96]` → [0.43849…, 1]); accuracy 40/40 → **[0.9124, 1.000]** (`wilson[40,40,1.96]` → [0.91238…, 1]) — carried, never oversold.

## (3) The honest bound

**The field adds:** the resolution-state separator is now machine-readable at every row — the labeled band's positive signature (1/0) countable apart from the healthy signatures (0/1 demoted, 0/0 fence-or-unpriced), at both presets and both lanes, the found line and every verdict untouched (the additive law held: 45/45 green, zero flips across all 40 rows).

**The field does not add:** the wide grade — the corpus refire's ~5,800 verdicts over the 56 live stores (`make refire`, the hand's leg) stays owed next; and k=3 positives means the Wilson floor 0.4385 remains the small-sample truth — the labeled battery is perfect but small.

**Provenance:** keisan, the warm-up measurement, 2026-12-11 — fired surface `tests/test_golden_battery.py` (45/45); field values from the pins' assertions (38-45) and the fixtures' bytes through measure.py's grammar (`_find_forks`:224, `_state_of`:211, `_valid_or`:175, the claimed-span skips :236/:247; judge.py:146-147 the two ints at every verdict); the 0.2.0 matrix carried as baseline (`.plans/ideation/2026-12-02-kepric-decomp-release/reports/confusion-matrix.md`), every rate re-derived at the calculate instrument, matching. Read-only held: the test fire, file reads, and calculate traces — nothing written, nothing created.
## Reported by keisan — 2026-12-11T19:28:44Z

# KEISAN'S MATRIX — the warm-up measurement (packet warmup/measurement, 2026-12-11)

[Filed by the convenor from the member's verbatim return — shinko; the second dispatch's report, the ask identical, the fresh return the answer to both (the re-fire's record at amendment 49). Read-back verified: the fresh fire cross-checked against the session boundary's carried record — every carried number matches (TP=3/FP=0/FN=0/TN=37 at n=40; s1 1/0; s5 0/1; the demotion trio 0/1; the fence trio 0/0; all 24 pre-existing rows 0/0; offloaded_forks total 3=TP, resolved_forks 4; k=3, Wilson [0.4385, 1.000]; the wide grade owed to the hand's refire) — the determinism proof, two independent fires the same matrix.]

The rates re-derive exactly onto the 0.2.0 baseline. The measurement is complete — the report:

---

# THE WARM-UP MEASUREMENT — the matrix re-fired with the field

**The fire:** `pytest tests/test_golden_battery.py` → **45 passed in 0.02s** — amendment 48's standing grade held whole green; pins 38-45 are the field's own assertions, the fired evidence.

## (1) The matrix, re-fired — the field column (offloaded_forks/resolved_forks)

**Band A — the six signal rows** (cued, task lane; s1/s3/s4/s5/s6 byte-identical to their battery counterparts, so the pins assert them; s2 the one true hand-derivation):

| row | off/res | verdict |
|---|---|---|
| s1 offloaded fork | **1/0** (pin 38) | exit 1 — TP |
| s2 priced alternatives | **0/0** — derived: the vs-style carries no either-anchor, no or-partner → no fork | exit 0 |
| s3 pre-adjudicated | **0/0** (pin 40, fence) | exit 0 |
| s4 nominalized default | **0/0** (pin 40, fence) | exit 0 |
| s5 granted choice | **0/1** (pin 40, demotion — the bare-or fork carrying "your call, both lawful") | exit 0 |
| s6 negated decide | **0/0** (pin 40, fence) | exit 0 |

**Band B — the ten pinned texts** (cued; all asserted):

| text | off/res | verdict |
|---|---|---|
| OFFLOADED_FORK | **1/0** (pin 38) | exit 1 — TP |
| OFFLOAD_ENTRY_TWO | **1/0** (pin 39) | exit 1 — TP |
| PRICED_FORKS | **0/1** (pin 40) | exit 0 |
| RESOLVED_BY_DEFAULT | **0/1** (pin 40) | exit 0 |
| GRANTED_CHOICE | **0/1** (pin 40) | exit 0 |
| NEGATED_DECIDE | **0/0** (pin 40) | exit 0 |
| PRE_ADJUDICATED_SPEC | **0/0** (pin 40) | exit 0 |
| NOMINALIZED_DEFAULT | **0/0** (pin 40) | exit 0 |
| CLUSTER_TEXT | **0/0, count 1** — the unpriced state rides the count (pin 41) | exit 0 |
| NUMBERED_CHOICE_LINE | **0/0** — the fork claimed by the numbered span (pin 41) | exit 0, count 1 |

The asserted variants: OFFLOADED_FORK at **plain 1/0, exit 0** (pin 42 — the sharpest: the refusal cue-gated, the measurement always on); CLUSTER_TEXT at plain **0/0** byte-identical (pin 43); OFFLOADED_FORK at **prompt 1/0, exit 0** (pin 44).

**Band C — the 24 pre-existing rows: 0/0 every row.** The cueless state walk (measure.py:288) now runs on all 24; the word-bounded sweep of the fixtures' bytes finds exactly five token-carrying rows — prompt-01/02/06/07 (unpriced bare-or witnesses: "whether the index or the template", "the loader's window or the feed's schedule", "declares, or the writer does not land", "fixes or aborts") and prompt-18 (the partnerless pronoun "names either;" — no or-partner, skipped) — each counting nothing in either field; the other 19 carry no fork tokens. Zero verdicts move.

**Closure:** offloaded_forks = **3** (s1 + the labeled pair), resolved_forks = **4** (s5 + the demotion trio) — traces `sum[1,1,1]=3`, `sum[1,1,1,1]=4`.

## (2) The rates — unchanged by construction (the field additive)

TP=3, FP=0, FN=0, TN=37, n=40 — A 1/0/0/5 · B 2/0/0/8 · C 0/0/0/24 (traces: `sum[1,5]=6` · `sum[2,8]=10` · `sum[6,10,24]=40`).

- precision 3/3 = **1.000** (`divide[3,3]=1`) · recall 3/3 = **1.000** (same trace) · F1 6/6 = **1.000** (`divide[6,6]=1`)
- Wilson 95% (z=1.96): precision/recall at k=3, n=3 → **[0.4385, 1.000]** (`wilson[3,3,1.96]` → [0.43849…, 1]); accuracy 40/40 → **[0.9124, 1.000]** (`wilson[40,40,1.96]` → [0.91238…, 1]) — carried, never oversold.

## (3) The honest bound

**The field adds:** the resolution-state separator is now machine-readable at every row — the labeled band's positive signature (1/0) countable apart from the healthy signatures (0/1 demoted, 0/0 fence-or-unpriced), at both presets and both lanes, the found line and every verdict untouched (the additive law held: 45/45 green, zero flips across all 40 rows).

**The field does not add:** the wide grade — the corpus refire's ~5,800 verdicts over the 56 live stores (`make refire`, the hand's leg) stays owed next; and k=3 positives means the Wilson floor 0.4385 remains the small-sample truth — the labeled battery is perfect but small.

**Provenance:** keisan, the warm-up measurement, 2026-12-11 — fired surface `tests/test_golden_battery.py` (45/45); field values from the pins' assertions (38-45) and the fixtures' bytes through measure.py's grammar (`_find_forks`:224, `_state_of`:211, `_valid_or`:175, the claimed-span skips :236/:247; judge.py:146-147 the two ints at every verdict); the 0.2.0 matrix carried as baseline (`.plans/ideation/2026-12-02-kepric-decomp-release/reports/confusion-matrix.md`), every rate re-derived at the calculate instrument, matching. Read-only held: the test fire, file reads, and calculate traces — nothing written, nothing created.
