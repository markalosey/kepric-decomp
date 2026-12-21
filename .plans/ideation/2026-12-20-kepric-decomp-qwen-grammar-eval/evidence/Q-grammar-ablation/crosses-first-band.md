# The first crossing — the noise band from the real two fires (the collaborator's hand, 2026-12-21)

- The instrument: crosses.py (packet build/b8); the run: the collaborator's shell; the band landed at dist/harness-band.json.
- The output verbatim below; the reading follows.

## The output (verbatim)

```
archive 2026-12-18T16:58:14.907003+00:00.jsonl is the canonical's own fire (the same receipts, the same run) — not crossed
runs: 2026-12-18T04:43:03.431538+00:00 vs 2026-12-18T16:58:14.907003+00:00
join_grain: label-grain (pre-cure fire)
pairs: matched 162 | fire_a_only 0 | fire_b_only 0 | diffs 0
signal_deltas: per_ask_empty_rate a=0.03098106712564544 b=0.03098106712564544 delta=0.0
  per_key_any_empty_rate a=0.05970149253731343 b=0.05970149253731343 delta=0.0
  rework a=18 b=18 delta=0
  skips a=None b=0.943069306930693 delta=None
  picks a={'per-item-split': 50, 'staging-discipline': 46, 'class-split': 1} b={'per-item-split': 50, 'staging-discipline': 46, 'class-split': 1}
  agreement a={'agree': 3, 'disagree': 5, 'denominator': 8} b={'agree': 3, 'disagree': 5, 'denominator': 8}
```

## The reading (shinko)

**THE HEADLINE: ZERO DIFFS ACROSS 162 MATCHED PAIRS.** Every crossed field identical between the two fires — the picks histograms (per-item-split 50 / staging-discipline 46 / class-split 1, both), the agreement (3/5/8, both), the per-ask empty rate (0.03098 = 18/581, both), the per-key any-empty (0.0597, both), rework (18, both). **The serve's outputs are deterministic across runs at temperature 0 seed 0 — the run-to-run noise band on every crossed signal is 0.0.** The wave-read-2 drift census's "weak byte-determinism datum" is now the full crossing's finding: 162 pairs, zero diffs. P10's dedicated form stays queued (cheap, rigorous) but the band's answer is already in: run-to-run variance contributes nothing at these settings.

- The own-run decline worked exactly as built: fire 2's own archive (byte-identical to the canonical) declined by rule and named in the read — without jikko's catch, the band would have been the identity artifact.
- The join grain named honestly: label-grain (pre-cure fire) — fire 1's ordinal-less receipts joined at (family, label, lane); 162 keys matched, zero a-only, zero b-only (both fires ran the same battery).
- The skips delta=None honestly carried: fire 1's pre-cure receipts cannot produce the skip read (the counter's structural blindness); no data never a verdict.
- **The consequence for the arms:** any arm-vs-arm difference in the crossed signals escapes a ZERO band by construction — the matched-row separations are real, not noise; the within-fire Wilson bounds (sampling noise across rows) remain the guard rails' instrument.
