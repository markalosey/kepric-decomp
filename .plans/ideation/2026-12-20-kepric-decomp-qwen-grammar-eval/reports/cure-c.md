<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — cure-c

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-22T17:57:24Z |
| 2 | report | jikko | 2026-12-22T18:28:34Z |
## Reported by jikko — 2026-12-22T18:28:34Z

Cure C complete — all green (the report re-filed per the report-op law; the original rode the session message). THE MODULE MAP (src/kepric_decomp/harness/referees.py): _row_key extended to (family, label, ordinal, arm) — the receipts' five-tuple minus run; new _join_key — the arm-free (family, label, ordinal) grain for the matched-row/plan-cost joins (the arms differ by construction); _terminal_of — the within-run max-attempt terminal, then the latest-run-per-key (lexical ISO compare, the across-run selection after the within-run terminal); new _run_counts; referees() adds last_run_wins_note ("last-run-wins per (family, label, ordinal, arm) — re-fired cells supersede their earlier runs") + the per-cell run_counts; the skips_note kept; the whole-cell signals (primary/taxonomy/rework) unchanged, the row grouping + contrasts last-run-wins. THE FIXTURES (tests/test_referees.py): the run param on _receipt; three new pins — two runs of one cell (the contrast flipping on the later run; the earlier run's row out of the denominator), the within-run rework terminal preserved (the later run beating an earlier run's higher attempt), the run-counts note. THE VERIFICATION (verbatim): pytest 161 passed, 16 deselected in 0.32s; ruff All checks passed!; pyright 0 errors, 0 warnings, 0 informations. FINDINGS FIXED IN-TURN: the transport's size limit forced a 3-patch split; the strict patcher caught two pre-image transcription errors and one off-by-one header — all re-read from live bytes and fixed; the split's transient unused-_join_key pyright finding cleared when the callers landed. No other file touched.
