<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — harness/hikari-records

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T04:08:54Z |
| 2 | report | jikko | 2026-12-18T04:11:46Z |
## Reported by jikko — 2026-12-18T04:11:46Z

# THE HARNESS HIKARI-RECORDS — THE SCHEMA'S TRUTH, THE PROBE'S OWN JOIN DEFECT NAMED (packet harness/hikari-records, 2026-12-18)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the datum whole (37 sections: 29 records + 8 absent); the keys union (20 fields — the full quad PRESENT in the friction-kind records); the three-shape variance (the 26 uniform triage stubs; the 3 friction records diverging on session/workaround); the two exemplars verbatim. THE PROBE'S OWN DEFECT NAMED AT THE CONVENOR'S READ: the dict-join kept the LAST entry per handle — hikari's ledger appends triage state-records after the full friction records, so the 26 stubs superseded the full records in the dump (the full records almost certainly exist earlier in the file; the 3 friction exemplars — never superseded — prove the shape); and the 8 absent are all letter-suffixed handles (0063a, 0179a/b, 0187b, 0195b, 0407a, 0531a, 0543b) — a NAMING question (the mine cited them; the raw ledger may carry different suffixed forms), never certain absence. THE V2 PROBE: all-entries-per-handle + the stem scan — dispatched next.]

THE RETURN VERBATIM:

**APPLY** — `tests/test_hikari_records.py`, 1 hunk (new file). The verbatim fire refused at the header (header said `+52`, body carried 65 post-image lines) — count corrected mechanically to `+1,65`, bodies governing, no body change. 7 pyright findings rode the applied edit (all `Unknown` propagation from the untyped `entries = {}` / `lines = []` literals) — fixed in-turn with two annotations only, `entries: dict[str, object]` and `lines: list[str]` (zero behavior change); the fix hunk landed clean, zero findings.

**FIRE** — `1 passed in 0.02s`.

**THE DATUM** — `dist/hikari-records.txt`: 102 lines, 12,500 bytes, LF — 37 sections: 29 records + 8 ABSENT.

**(a) KEYS UNION (20, alphabetical)** — `attempted, cause, date, detectability, disposition, effect, failure_mode, friction_type, handle, happened, kind, member, namespace, session, severity, status, surface, timestamp, tree_origin, workaround`

**(b) PER-HANDLE VARIANCE** — NO, not one key set. Three shapes: the 26 `kind:"triage"` records share exactly `{date, disposition, handle, kind, status, timestamp, tree_origin}` (uniform); the 3 `kind:"friction"` records diverge and differ among themselves — **FR-MEM-0587** (18 keys — uniquely carries `session`), **FR-MEM-0589** (17 — `workaround`, no `session`), **FR-MEM-0596** (16 — neither `session` nor `workaround`).

**(c) TWO EXEMPLARS VERBATIM** (as they appear in the file):
- **FR-MEM-0047** (line 2): `{"date": "2026-11-30", "disposition": "fixed-in-corrective-actions", "handle": "FR-MEM-0047", "kind": "triage", "status": "triaged", "timestamp": "2026-11-30T20:52:44.012714+00:00", "tree_origin": "main"}`
- **FR-MEM-0107** (line 26): `{"date": "2026-11-30", "disposition": "fixed-in-corrective-actions", "handle": "FR-MEM-0107", "kind": "triage", "status": "triaged", "timestamp": "2026-11-30T20:52:57.224443+00:00", "tree_origin": "main"}`

**(d) THE ABSENT — 8**: FR-MEM-0063a, FR-MEM-0179a, FR-MEM-0179b, FR-MEM-0187b, FR-MEM-0195b, FR-MEM-0407a, FR-MEM-0531a, FR-MEM-0543b — every one letter-suffixed.

**LINT** — `uv run ruff check .` → All checks passed — zero findings at the scratch file.

**NOT DONE** — no serve fire (held per the dispatch); nothing committed (the landing is the convenor's act); no junro write (this message is the report, per the RETURN line).
