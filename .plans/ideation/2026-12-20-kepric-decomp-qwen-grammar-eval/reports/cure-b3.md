<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — cure-b3

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-22T17:47:30Z |
| 2 | report | jikko | 2026-12-22T17:55:16Z |
## Reported by jikko — 2026-12-22T17:55:16Z

cure-b3 done — THE APPEND-CANONICAL.

Files touched (2, no others): src/kepric_decomp/harness/arms.py; tests/test_arms.py.

arms.py: _write now reads the existing dist/arm-receipts.jsonl (if present) and writes those rows + this fire's, whole, at the close (newline-guarded); the summary unchanged (referees on this fire's in-memory receipts alone). All "regenerated per fire" docstring law (module Purpose/Re-run/Touches, _write, arms' Purpose/Re-run) superseded by the accumulated-across-fires law; cure-b3 provenance added.

tests/test_arms.py: the homes fixture updated to the accumulated contract — a prior canonical row (run "prior-run", arm "A") written before the fire; pins prior row present byte-exact, the fire's rows after it, both run fields in the canonical, and the summary's A asks == 2 (prior row NOT counted). New fixture test_the_absent_canonical_no_prior: no prior → canonical == the run's archive (the standing form).

Verification (verbatim): pytest — 158 passed, 16 deselected in 0.33s; ruff — All checks passed!; pyright — 0 errors, 0 warnings, 0 informations.

Findings fixed: two patch refusals on mis-anchored hunks (arms.py hunk at 516→517; tests hunk at 13→14) — the transaction reversed both times, re-anchored and applied. Zero ignores, stdlib-only, no live asks. Not done: nothing beyond the dispatch; parses.py/referees.py untouched (other packets').
