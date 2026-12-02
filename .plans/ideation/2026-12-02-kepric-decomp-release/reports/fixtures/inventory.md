<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — fixtures/inventory

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T19:05:39Z |
| 2 | report | tansa | 2026-12-02T19:06:47Z |
## Reported by tansa — 2026-12-02T19:06:47Z

TANSA INVENTORY — packet fixtures/inventory — the disk state priced before the decomposition (2026-12-02). Instruments: read (directory census + pyproject.toml), glob (name census). NO git, no shell, no writes outside this report.

(1) fixtures/ at the tree root: ABSENT.
- Direct read of /Users/marklosey/projects/kepric/kepric-decomp/fixtures returned "File not found".
- The root listing (21 entries) carries no fixtures/ entry: .env, .envrc, .git/, .githooks/, .gitignore, .opencode/, .plans/, .pytest_cache/, .ruff_cache/, .venv/, AGENTS.md, CONTINUATION.md, HUMAN.md, LICENSE, Makefile, opencode.json, pyproject.toml, README.md, src/, tests/, uv.lock.
- Consequences, per the ask's sub-items: manifest — absent (row count: none to report); fixtures README — absent (sections: none to report); runner — absent (not present in any census).

(2) pyproject.toml [tool.pyright] include state: NOT extended to cover the runner.
- Section at line 8 ([tool.pyright]); the include line, verbatim (line 9): include = ["src", "tests"]
- The list carries only "src" and "tests" — no "fixtures", no runner path, no third entry.

(3) Corpus-shaped residue from the stalled sittings: NONE FOUND.
- Whole-tree name census (glob): **/*fixture* — No files found; **/*Fixture* — No files found; **/*corpus* — No files found; **/*manifest* — No files found; **/*runner* — No files found; **/fixtures/** — No files found (no fixtures/ directory exists anywhere in the tree, not only at the root).
- Store home: .plans/**/*fixture* — No files found.
- Directory census (direct reads, every root-exposed directory): tests/ = __pycache__/, test_golden_battery.py (the battery only); src/ = kepric_decomp/; src/kepric_decomp/ = __init__.py, __main__.py, __pycache__/, check.py, command.py, configure.py, judge.py, measure.py, py.typed (the package modules only — no runner, no manifest, no corpus data); .opencode/ = the opencode tooling home (node_modules/, package-lock.json, package.json, plugins/, prompts/, scripts/, tools/, tsconfig.json, .gitignore); .plans/ = ideation/, state/; .plans/ideation/ = 2026-12-01-kepric-decomp-birth/, 2026-12-02-kepric-decomp-release/ (the efforts' record home); .githooks/ = pre-commit.
- Nothing fixture-shaped exists outside fixtures/ — and fixtures/ itself does not exist. No file at any unexpected path.

(4) VERDICT: NOTHING LANDED.
- The corpus is wholly absent from the disk: no fixtures/ directory, no manifest, no fixtures README, no runner, no residue at any unexpected path, and pyproject.toml's [tool.pyright] include was never extended. jikko's two sessions (fresh + resumed) left zero disk state — their empty returns were accurate; the stall is not a report-only gap. The decomposition would fire against a corpus that does not yet exist: the state is build-from-zero, priced.
