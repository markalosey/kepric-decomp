<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — cure-b1

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-22T17:31:04Z |
| 2 | report | jikko | 2026-12-22T17:33:38Z |
## Reported by jikko — 2026-12-22T17:33:38Z

Cure B1 complete — all green. arms.py: +503 print(f"run: {run}", flush=True) after the run mint (the fire's first stdout, before the pre-flight hashes); main() mints the run, passes arms(run=run), +print(f"close: {run}") after the summary print (~3 lines; flush per the fire-print idiom; the main mint the "equivalent" so the close names the run). tests/test_arms.py: +test_the_run_print_first (capsys) — pinning out[0] == "run: first-run" and out[1] the pre-flight B hash line. Choices: docstrings untouched (the ~3-line scope); no other file touched. Findings fixed: none — the patch applied clean. THE VERIFICATION (verbatim): pytest: 153 passed, 16 deselected in 0.35s; pyright: 0 errors, 0 warnings, 0 informations; ruff: All checks passed!
