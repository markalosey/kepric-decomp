<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — harness/pins

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T02:57:13Z |
| 2 | report | jikko | 2026-12-18T03:03:57Z |
## Reported by jikko — 2026-12-18T03:03:57Z

# THE HARNESS PINS — APPLIED AND FIRED, FOUR COMPOSITION DEFECTS CAUGHT (packet harness/pins, 2026-12-18)

[Filed by the convenor from the member's verbatim return — shinko. THE PINS' OWN CATCH: four failures, each a defect at the CONVENOR'S composition, none at the member's apply — the seam pin's in-process form (blind by construction: the file's own imports load the harness), the grammar pin's raw byte-form (the GBNF escapes the members), and TWO REAL ONES: scores.py's improves() reading the nested _rate dict as a scalar (every score() call would TypeError — the unit tests' purpose proven at the first fire), and the staging-at-null-gate-no-bridge case composed as "disagree" against the ruling's null-rows-exit (the blind-spot band's size-key datum). The member's discipline: the one lint cure made (the unused import removed), the design calls refused and named — exactly the one-item law's line. THE CURES: two new sized items at the convenor's composition (scores.py's two hunks; the test file's two form fixes), the re-fire riding the second. The corpus pin's skip named honestly (the seats tree-confined by design — the pin green at the hand's fire, the family machine).]

THE RETURN VERBATIM:

**APPLY** — `tests/test_harness.py`, new file, 1 hunk. First apply refused on the header (said +297, body carries 450) — corrected mechanically to `@@ -1,0 +1,450 @@`, applied verbatim. One patch-correct cure same-session: the composed diff's `improves` import unused (ruff F401 / pyright reportUnusedImport) — removed, zero suppressions. Nothing else touched; nothing committed.

**PINS — NOT all green: 8 passed, 4 failed, 1 skipped (13 collected).** The four failures, named:
- **seam pin** — the composed in-process form can't observe the seam: the pins file's own module-scope harness imports put `kepric_decomp.harness` in `sys.modules` before any test runs, so the assertion fails by construction (the `__all__` arm never reached; the core's `__all__` does equal `["DecompConfig","check_effort","run_decomp"]`, `src/kepric_decomp/__init__.py:48`). Composition defect — the seam needs a subprocess form; not patch-correct.
- **grammar pin** — the members are GBNF-escaped in `strategy.gbnf:6-7` (`"\"class-split\""` — the JSON-quote literals), so the raw byte-form `"class-split"` is absent; the schema-enum half holds. Composition form defect.
- **score pin + improves pin** — a real defect the pins caught, in `scores.py` (not the test file): `improves` (`scores.py:268-281`) reads `per_row["rate"]` as the scalar, but `_lane_score:243` stores the full `_rate` dict there (scalar at `["rate"]["rate"]`) — the None-exit can never fire and **every** `score()` call raises `TypeError: '<' not supported between instances of 'dict' and 'dict'`, whatever the receipts. Outside this item (one-item law; Touches: tests/test_harness.py alone) — named for the convenor.
- One further composition-vs-map tension, named: `test_score`'s r1 (pick `staging-discipline`, gate null, no task-refusal) tallies `"disagree"` per `agreement_of`'s ruled map — not the blind-spot band — so that expectation fails even post-cure.

**SKIP (named)** — `test_the_corpus_counts_at_the_family_machine`: the composed skip-loudly form fired (`FileNotFoundError|KeyError` at `loads()`/`healthy()`), contradicting the dispatch's corpus-is-here. Local half verified present (FR-MEM-0014 reads clean at `.plans/state/friction-ledger.jsonl`, all four fields); the family trees are unreachable from this seat (kaidoku tree-confined by refusal; the friction cross-tree read is the coordinator's union lane by refusal) — the exact `{error}` rides the pytest skip line, which the seat's fixed-argv runner doesn't surface.

**WHOLE SUITE** — 71 collected: **66 passed, 4 failed (the pins above), 1 skipped, 16 deselected** (refire/walk markers per the addopts); the prior 58 all green. Red whole is the pins' four, nothing else.

**LINT** — `ruff check .`: all checks passed; `pyright`: 0 errors, 0 warnings, 0 informations; zero suppressions.

No serve fired — no network anywhere. Nothing committed — the landing is the convenor's act. Cures beyond the one lint fix were NOT made: the seam/grammar pin forms and the `scores.py` `improves` shape are design calls, not patch-correct mechanics.
