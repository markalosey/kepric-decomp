<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — battery/anatomy-read

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-11T05:32:48Z |
| 2 | report | tansa | 2026-12-11T05:38:36Z |
## Reported by tansa — 2026-12-11T05:38:36Z

THE BATTERY ANATOMY READ (packet battery/anatomy-read, 2026-12-11). [Filed by the convenor from the member's verbatim return — shinko] Totals verified: tests/test_golden_battery.py 558 lines / 16 test functions (first def :135, last :555); fixtures/manifest.json 445 lines / 24 rows (3 task + 21 prompt). The anatomy returned: the import block (:51-57 — from kepric_decomp import DecompConfig, check_effort, run_decomp); the fixture constants + doctrine literals + _assert_doctrine helper (:59-129 — DOCTRINE_KEYS, EXPECTED_CEILING_TWO, FOUND_EMPTY, NEXT_ACTION_PASS/REFUSE_TWO/PROMPT_LANE); the first pin verbatim (pin 1, :132-149 — the section-comment + def + assertion shape); the recent pin (pin 8's unnamed-N edge, :248-273 — the multi-line provenance comment form); the final-25 window :534-558 (the lane pin, then the determinism pin at :555-558 — the append point, anchor context :552-558); the manifest's first row (:60-75 — the 14-field row shape: id, file, lane, preset, band, anatomy, domain, dialects, words, expected_count, expected_exit_code, expected_would_bounce, command, note) and final-8 (:438-445 — the append point: comma after the last row's closing brace at :443, the new object between :443 and :444). The conventions: the append convention per the existing pins ("\n\n# --- <label> ---\n\n\ndef test_<name>() -> None:"); the naming law carried in the pin names. The composition inputs complete.
