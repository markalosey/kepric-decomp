<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — cure-b2

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-22T17:34:22Z |
| 2 | report | jikko | 2026-12-22T17:46:26Z |
## Reported by jikko — 2026-12-22T17:46:26Z

CURE-B2 COMPLETE — THE CELL SELECTOR (jikko, 2026-12-22).

FILES: src/kepric_decomp/harness/arms.py + tests/test_arms.py alone — no other file touched (parses.py/referees.py are other packets', untouched).

THE CHANGE: main(argv=None) parses optional cell names (None = sys.argv[1:]; none/empty = all five, the standing form); the new module-private _select (the roster-order law: selection always A,B,C,C+plan,D, never argv's; duplicates collapse) refuses unknown names through parses.refuses() — the three-line Expected/Found/Next-action form, the legal set built from CELLS — caught at the entry, printed whole (single REFUSED prefix), exit 1, nothing fired. arms() gains cells: tuple[str,...] | None = None; selected = _select(cells) precedes all IO; the fire loop iterates the selected cells, rows in loads' order within each. Summary still computed from this fire's receipts; the cure-b1 run print stands; pre-flight/banner/homes untouched.

FIXTURES (4): one cell fires just that cell's rows (arms all "B"); multiple cells roster order at BOTH surfaces — argv reversed ["D","B"] pinned at main through a stubbed arms, cells=("D","B") pinned at the real fire (B block then D); the unknown-cell three-line refusal (exit 1, Expected line carries "A, B, C, C+plan, D", runs log never created); no argument all five (main([]) → CELLS; the standing fire unchanged).

CHOICES (conservative, reported): empty tuple at cells = the standing all-five form (the dispatch rules None; empty treated the same lane); the parse refusal printed via print(refused) — the refuses() message already carries the REFUSED prefix, so the entry never doubles it.

FINDINGS FIXED IN-TURN: three patch refusals before landing — a count checksum (my +25 vs the body's 24), a phantom blank context line at arms.py:481 (function docstrings carry no field blanks; re-read fresh), and the tests docstring's line-13 wrap (re-anchored T1 at 14). Nothing landed until the fourth apply; no partial states.

VERIFY (verbatim): pytest — "157 passed, 16 deselected in 0.31s"; ruff — "All checks passed!"; pyright — "0 errors, 0 warnings, 0 informations". Zero ignores; stdlib-only (sys added); no live asks — the FakeServe/stub lanes only.
