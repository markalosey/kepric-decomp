<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — harness/roster-cure

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T04:05:26Z |
| 2 | report | jikko | 2026-12-18T04:08:24Z |
## Reported by jikko — 2026-12-18T04:08:24Z

# THE HARNESS ROSTER-CURE — THE RENAMES LANDED, THE BLOCKER MIGRATED TO THE HIKARI SCHEMA (packet harness/roster-cure, 2026-12-18)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the two renames landed (the anchor corrected from the disk — :77-78, not the composed :76-77; BAND_STORES still nine); the scratch probe deleted byte-exact (the annotated line 41 honored); the pins fired and the corpus pin FAILED AGAIN — at a NEW cause: the record-shape mismatch (hikari's ledger schema vs the composed _record_text). The finding: loads() reached _record_text (both renamed hearts found, the joins composed — the join-shape cured), and hikari's FR-MEM-0047 record carries kind/handle/date/status — NOT the surface/attempted/happened/effect quad our schema carries. The hikari-records probe follows; the schema cure rides its verbatim.]

THE RETURN VERBATIM:

**APPLY RECEIPTS**
1. `src/kepric_decomp/harness/loads.py` — first invocation REFUSED on the anchor (dispatch said :76-77; the disk holds the entries at :77-78, `"kepric-input",` at :76); header corrected mechanically from the disk (`@@ -77,2 +77,2 @@`, bodies governing) → **APPLIED, 1 hunk** — `"junro-visual-replay"` → `"noesis-presentation-prep/junro-visual-replay"`, `"friction-triage"` → `"2026-11-30-friction-triage"`; BAND_STORES still nine.
2. `tests/test_locate_stores.py` → **APPLIED — 1 file deleted** (the scratch probe, 60 lines minus-prefixed byte-exact from the disk, line 41 the annotated form).

**THE PINS** (`uv run pytest tests/test_harness.py`): **12 passed, 1 failed — NOT the expected 13 passed / 0 skipped.** The corpus pin `test_the_corpus_counts_at_the_family_machine` failed; **the band's loaded total NOT reached** — `loads()` refused mid-read. A store still refuses → returned verbatim, NOT cured:

```
entry = {'kind': 'triage', 'handle': 'FR-MEM-0047', 'date': '2026-11-30', 'status': 'triaged', ...}
KeyError: 'surface'  (src/kepric_decomp/harness/loads.py:224, _record_text)
Failed: the corpus is ABSENT at a seat that can see the family trees — a finding, never a skip: 'surface'
```

The refusal is record-shape, not join-shape: `loads()` reached `_record_text` — both renamed hearts were found and the joins composed; the FR-MEM-0047 triage record inside the loaded band lacks the `surface` field `_record_text` demands. Priced at the convenor's seat; no decision taken here.

**WHOLE SUITE** (`uv run pytest tests/`): **70 passed, 1 failed, 16 deselected** — the same single failure.

**LINT**: `ruff check .` → "All checks passed!"; `pyright` → "0 errors, 0 warnings, 0 informations" — zero findings, zero suppressions.

No serve fired; nothing committed — the landing is the convenor's act.
