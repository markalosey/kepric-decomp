<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — harness/fire-watch

**Route:** strategies (executing) | **Events:** 4 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T04:44:34Z |
| 2 | report | tansa | 2026-12-18T04:47:03Z |
| 3 | result | shinko | 2026-12-18T04:47:10Z |
| 4 | report | shinko | 2026-12-18T13:45:30Z |
## Reported by tansa — 2026-12-18T04:47:03Z

# THE HARNESS FIRE-WATCH — THE LIVE READ (packet harness/fire-watch, 2026-12-18)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the lockstep growth (both files 8→9→10→11 across the watch — the incremental receipts and the run log performing live); the order verified (loads()'s band-first, per-row strategy → whole → decomposed-per-item; row 1's per-item-split pick with 4 items → exactly 4 decomposed runs — the pairing working as designed, the decomposed arm firing the model's own items); the attempts 11/11 at 1 (no rework, the serve healthy); no deaths, no timeouts, no instant-refusals. THE CONVENOR'S READ OF THE DEVIATIONS: both honest and both mine — (a) the strategy lane's 13.3s mild above band; (b) the decomposed lane at 12.7-52.6s against the ~2-8s estimate: the decomposed asks are REAL EXECUTION asks (unpinned, thinking on, the model genuinely doing each item's work — long completions), never small asks; the total-duration estimate updated at the ruling desk (~2-4h at the observed pace).]

THE RETURN VERBATIM:

**THE HARNESS FIRE-WATCH — dist/harness-runs.log + dist/harness-receipts.jsonl (read-only; standing at final read — the fire is LIVE: both files grew in lockstep 8→9→10→11 lines across the watch)**

**(1) THE COUNTS** — total **11** lines. Per-lane: **strategy 2** (lines 1, 7), **whole 2** (lines 2, 8), **decomposed 7** (lines 3–6, 9–11). Per-family: **band 11** (bundle/stall/healthy: 0 — not yet reached; band is first in loads() order ✓). Order **verified**: two rows of the same store label, each row strategy → whole → decomposed-per-item; row 1's strategy receipt picked `per-item-split` with 4 items → exactly 4 decomposed runs; row 2's decomposed lane in flight (R-1, R-2, R-3 so far). All 11 lines match the shape `{lane} {family} {label} attempt={N} {elapsed}s`; label = the band's store name `2026-10-27-r1-r3-completions`.

**(2) THE ATTEMPTS** — **11/11 attempt=1**; none >1; **no attempt=3**. The rework loop never fired.

**(3) THE ELAPSED** — strategy: min 4.0 / median 8.65 / max 13.3 · whole: min 7.8 / median 10.35 / max 12.9 · decomposed: min 12.7 / median 13.1 / max 52.6. **No line ≥300s** (no transport timeout). **No line <0.5s** (no instant death).

**(4) THE TAIL** (lines 9–11, verbatim — where the fire stands):
```
decomposed band 2026-10-27-r1-r3-completions attempt=1 52.6s
decomposed band 2026-10-27-r1-r3-completions attempt=1 37.5s
decomposed band 2026-10-27-r1-r3-completions attempt=1 13.1s
```

**(5) THE RECEIPTS** — line count **11 == the run log's 11** ✓ (equal at every read; identical mtimes). FIRST (line 1): lane **strategy**, family **band**, label `2026-10-27-r1-r3-completions`, attempt **1**, finish **stop**, death **null**, thinking **true**, pick **"per-item-split"** (4 items). LAST (line 11): lane **decomposed**, family **band**, label `2026-10-27-r1-r3-completions`, attempt **1**, finish **stop**, death **null**, thinking **true**, pick **null**.

**(6) THE VERDICT** — **matches expectations on shape, order, attempts, and receipts** (all attempt=1; no deaths — finish `stop`, death `null` on first and last receipts; receipts count == log count). **Deviations named plainly**: (a) line 7's strategy run at **13.3s** sits above the ~2–10s strategy band; (b) **all 7 decomposed runs (12.7–52.6s) sit above the ~2–8s decomposed band** — the slow ones are row 2's item splits (52.6s, 37.5s). Mid-run as expected: band family only, row 2's decomposed lane in flight.
## Reported by shinko — 2026-12-18T13:45:30Z

# THE HARNESS FIRE — THE BATTERY CLOSED, THE FIRST FLOOR-MODEL RECEIPT (packet harness/fire-watch, the close, 2026-12-18)

[Filed by the convenor from the ruling party's verbatim close — shinko. THE FIRE: `make fire` at the hand, G-HARNESS-FIRE's own law; the probe first (on=clean off=clean chosen=thinking-on — the thinking form re-earned per battery), then 581 asks whole: the band's 39 rows over 9 stores (307 runs), the bundle 10 (72), the stall 29 (183), the healthy 19 strategy-only (19) — all four families in loads() order, the per-row grammar intact throughout. THE MECHANISM'S EXERCISE: 6 retry stacks all held at the attempt=3 bound (the baseline-repair whole; three vitals decomposed items; the stall-0107 decomposed; the stall-0061 strategy ~36s empty-items stack); 15 transport-timeout deaths, every one receipted as data, the run never crashed, never padded. THE RECEIPTS RETAINED: dist/harness-receipts.jsonl (581 lines, the canonical home) + the per-run archive — the fire's raw evidence whole. THE SUMMARY (stdout at close, carried verbatim below) — the first floor-model receipt.]

THE SUMMARY VERBATIM (the hand's terminal, the score of the 581 receipts): agreement — band 3/8 (agree 3, disagree 5, denominator 8; the bundle/stall/healthy denominators 0 by construction); the blind_spot_band — class-split 1, per-decision-split 0, per-item-split 36, staging-discipline 33 (70 gate-null must-fire rows' forced picks — the 33 staging picks the size-key datum, the renderer's named follow-up EARNED); the silence_band — per-item-split 10, staging-discipline 9, class-split 0, per-decision-split 0 (the healthy 19's forced picks — the fork-shaped strategies invisible); the families — band: whole 39 asks / 3 transport deaths / rework 3 / per_row 1-of-9 struck (the label grain — defect named) vs decomposed 231 asks / 9 deaths / rework 9 / per_row 1-of-9; improves FALSE (equal at the store grain); bundle: 0-vs-0 whole (10 asks) and decomposed (52 asks), all counters zero, improves FALSE (the null result — the serve does not reproduce the failure surface); stall: whole 29 asks, ALL CLEAN (0 struck — the historically-fatal one-shot compositions all completed), decomposed 123 asks / 3 deaths / per_row 1-of-28 struck (0107's stack; the 29th row — 0061, no items — absent from the decomposed lane), improves FALSE (decomposed ADDED exposure — the compounding risk, via the serve); model_empties 0 IN ALL SIX LANES (every empty a transport death — the model never went empty); skips 0 everywhere (STRUCTURAL — the unpinned receipts carry no items, the counter blind by composition, named); the vacuous_note carried.

THE CONVENOR'S READ-BACK (the defects the summary itself exposes, named for the grade): (1) the per-row grain's label-collision — the band's 39 rows keyed by store label, collapsed to 9 (the receipt lacks a row ordinal; the band's per-row rates are per-store rates); (2) the skip counter's structural blindness (skips_of never sees items on the unpinned lanes — the 0s structural, the vacuous candidates unpriceable by the counters, shindan's raw lane only); (3) the strategy lane's empties uncounted (the 0061 empty-items stack — the battery's only model-side empty-ish event — invisible to the four signals by the scorer's routing). THE GRADE'S STANDING: the empty/rework signals transport-driven (the non-evidential clause live); the distributions evidential (the agreement, the blind-spot, the silence bands); the defects named before keisan's grade fires — never after.
