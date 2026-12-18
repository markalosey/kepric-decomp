<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — harness/schema-cure

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T04:17:20Z |
| 2 | report | jikko | 2026-12-18T04:26:18Z |
## Reported by jikko — 2026-12-18T04:26:18Z

# THE HARNESS SCHEMA-CURE — THE JOIN WHOLE, ONE RECORD'S OWN SHAPE THE LAST REFUSAL (packet harness/schema-cure, 2026-12-18)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the applies whole (the surface-bearing list-join + the suffix lookup landed; the roster loop rebuilt; the v2 probe deleted); the pin's refusal verbatim (KeyError 'effect' at FR-MEM-0180 — the singular record); the member's dump-scan honest (every other roster handle's records carry all four fields — 0180's the exception). THE DATUM: hikari's FR-MEM-0180 is a CORRECTION entry (the FR-MEM-0179 correction, 2026-10-31) — per their corrections-as-new-entries law it carries the three-field core without effect; the mine's normalized pull composed the quad; the raw record's truth is three. THE RECORD-TEXT CURE: the effect clause rendered when present, the floor at three, the 0180 exception named — dispatched next, the schema-cure chain's last mile.]

THE RETURN VERBATIM:

**REPORT — harness/schema-cure (jikko), compact per the RETURN line**

**The applies (2 receipts, zero findings):**
- `src/kepric_decomp/harness/loads.py` — 3 hunks landed: the module docstring's Provenance rider; `_ledger_entries` → `_ledger_records` + `_record_of` (the surface-bearing list-join, the triage stubs skipped; the suffix sub-index a→0, b→1); the roster loop's lookup rebuilt (`_record_of(ledgers[ledger], handle)`).
- `tests/test_hikari_records.py` — deleted whole (82 lines, byte-exact). Nothing committed; no cure beyond the composed diff.

**The pin — NOT green: a record still refuses (returned verbatim, not cured).** `tests/test_harness.py`: **1 failed, 12 passed** (expected 13 passed). The refusal:

```
src/kepric_decomp/harness/loads.py:300: in loads
    text = _record_text(entry)
src/kepric_decomp/harness/loads.py:269: KeyError
E       KeyError: 'effect'
E       Failed: the corpus is ABSENT at a seat that can see the family trees — a finding, never a skip: 'effect'
```

The refusing record, pinned from the dump (dist/hikari-records.txt, the probe's on-disk artifact): **FR-MEM-0180's friction record at hikari's ledger** — the FR-MEM-0179 correction entry (2026-10-31, shinko, tool-usage). It carries `surface` (admitted by the datum's record test) but **no `effect` field**; it is the handle's only surface-bearing record → index 0 at the unsuffixed join → `_record_text`'s four-verbatim-fields requirement refuses it. The full dump scanned: every other roster handle's records carry all four fields — 0179a/0179b, 0187b, 0195b, 0407a, 0531a, 0543b, 0063a's sub-indexed records included — **0180's is the singular refusal**. The corpus counts (band ≥21 / bundle 10 / stall 29 / healthy 19) were never reached: `loads()` stops at the first refusal; no counts to name.

**The whole suite:** `1 failed, 70 passed, 16 deselected` — the one failure is the corpus pin; the probe's test gone (the count back to the pins + battery).

**Lint:** ruff — all checks passed; pyright — 0 errors, 0 warnings, 0 informations. Zero suppressions.

No serve fired. The landing (commit) is the convenor's act.
