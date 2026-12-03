<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — public/walk-test

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-03T01:41:56Z |
| 2 | report | jikko | 2026-12-03T01:52:55Z |
## Reported by jikko — 2026-12-03T01:52:55Z

# jikko report — packet public/walk-test: THE WALK BECOMES A TEST (amendment 77's sitting 2)

Amendment 77 read first-hand at the store's heart (.junro/junro.json:635-638 — the ruling party's scripts/ deletion, sitting 2's scope reduced by the act); amendment 76 beside it (the unify ruling's two-sitting decomposition); moho's sources read whole (reports/public/walk.md the script source; dist/walk-log.txt the fired evidence, 108 lines — every ask's output bytes taken from it). scripts/ verified ABSENT at the disk BEFORE the act (the tree root's listing + a glob over scripts/** — both empty of it); nothing re-created. ONE patch, three files, six hunks; no git, no shell, zero suppressions.

## THE TEST'S SHAPE — tests/test_walk.py BORN (450 lines, the marker-gated e2e walk)

pytest.mark.walk on the module (pytestmark); eleven test functions in walk order — the asks, the doc-drift pin, the byte-proof the last.

THE FIXTURE (module-scoped, `walk_lane` -> the Walklane carrier): the wheel by glob (dist/kepric_decomp-*.whl — absent -> the assert fails loud with the teaching line "run make walk or uv build first", never a skip); a fresh throwaway venv under pytest's tmp home (tmp_path_factory.mktemp("kepric-decomp-walk") — cleaned by pytest at the session's close, never /tmp hardcoded); the wheel pip-installed into it (the venv's own `python -m pip install <wheel>` — the fired log's proven shape at this tree); the console script's dir prepended to the child PATH (subprocess env=); the throwaway ground INSIDE the same tmp home — the effort dir + .junro/ + moho's junro.json guess verbatim (the stranger's record, proven readable at all three branches by the fired walk) + the empty dir; the record's sha256 at birth (hashlib).

THE ASKS (subprocess.run, exact argv lists, never shell strings; every expected output an inline literal, the fired log's bytes verbatim):
- 1a/1b — both entry forms (the console script + `python -m kepric_decomp`), the thin text: exit 0, IDENTICAL outputs (each against the pass verdict, then against each other).
- ASK 2 — the fat ask (the multi-line text ONE argv element): exit 1, the found line citing the three items verbatim.
- 3a/3b/3c — the three accept branches (the effort dir, the .junro/ dir, the junro.json file): identical outputs, exit 0.
- 4a — `python -m kepric-decomp`: Python's own "No module named kepric-decomp", exit 1.
- 4b — `--max_p`: exit 1 doctrine-shaped, "unrecognized arguments: --max_p" as Found content.
- 4c — `--file` at a nonexistent path: exit 2 (the operational lane).
- 4d — `--store` at the empty dir: exit 1, "a directory with no .junro/ effort record".
- 4e ×2 — the cue flip: 0 cues-off pass, 3 cues-on refusal.
- 4f — `--cues "apply all eight items"`: exit 1, "8 work items counted from the apply-all declaration" — THE FIXED RENDER (no dangling colon — amendment 76's sitting 1, the battery pin's literal).

THE BYTE-PROOF — the record's sha256 after the asks, asserted identical to the birth hash: the never-writer law proven inside the test.

THE LOG ARTIFACT — ask() rewrites dist/walk-log.txt as each ask fires (the argv echoed shlex-joined — amendment 75's quoting artifact dead; the output; the [exit N] marker), the byte-proof and the "=== THE WALK FIRED WHOLE ===" close at the walk's end: the walk run leaves the evidence on disk.

THE DOC-DRIFT PIN — the quickstart's console-script ask grepped FROM README.md at test time (the Quickstart section located, the `kepric-decomp "..."` command extracted, fired as written): the pass verdict the honest shape; the section or the command absent, or the example gone fat -> the test fails. One honest ask, never brittle.

## THE OTHER FILES

pyproject.toml — [tool.pytest.ini_options]: the walk marker registered + addopts deselecting it by default (the CI's plain battery run never touches it; make walk's -m walk overrides — argparse's last -m wins); the stale "NO [project] table" comment recomposed to the [project]-era truth. [tool.pyright]: include = ["src", "tests", "fixtures"] — the "scripts" entry retired with the directory (amendment 77's named stale entry).

THE ONE DEVIATION FROM THE DISPATCH'S LITERAL, priced first-hand: the dispatch composed `addopts = ['-m "not walk"']`; the tree's pytest (9.2.0, locked) reads TOML addopts lists AS-IS — one argv token per element, no per-element shlex (read at the installed source: _pytest/config/__init__.py:2042-2043, the "toml (ini mode) ... a list ready to use" comment :2020-2033) — so the quoted single-element form would pass the quotes into the -m value and break every run. Composed as the two-token TOML list: `addopts = ["-m", "not walk"]` — the intent (deselect walk by default) carried exactly, the spelling corrected to the tree's own pytest's handling.

Makefile — the walk target (uv build + uv run pytest -m walk — the tag-gate's one command; .PHONY updated); the :17 stale comment (the birth-era "via uvx — NO [project] table" rationale) recomposed to the [project]-era truth (a dev-dep at the [project] table's extra).

scripts/ — NOTHING: the directory absent (verified), never re-created.

## THE READ-BACK (the split, honestly stated)

- scripts/ ABSENT — verified at the disk.
- lint: GREEN — "uv run ruff check . / All checks passed!"
- typecheck: 0 errors, 0 warnings, 0 informations — the include retired, the new test file typed clean under strict.
- plain pytest (the addopts proof): "16 passed, 11 deselected" — the battery's 16 green; the walk's ELEVEN tests collected (the module imports clean) and DESELECTED by the default addopts — the deselect effective, the marker registered, the CI's plain battery run never touching the walk.
- THE WALK'S OWN GREEN — OWED AT THE RULING PARTY'S make walk, named as the expected shape of the owed run: the stale wheel at dist/ (kepric_decomp-0.1.0, built BEFORE sitting 1's render fix) carries the dangling colon at the 4f edge, so the test's FIXED-render assertion would mismatch the installed bytes; the fresh build at make walk carries the fix and the walk goes green. NOT run at this seat — the no-shell law bars uv build; the dispatch's resolution prices exactly this split. dist/walk-log.txt left as it stands (the script era's fired evidence — the test overwrites it at its own run).

## FINDINGS

1. THE MAKEFILE HEADER'S STALENESS, unnamed by the ruling, left untouched: lines 1-8 still open "the birth Makefile (§5(b)1): the lint wrapper's targets" and say "with no package sources yet the legs pass clean by construction" — both birth-era now (the [project] table and the sources exist; the file carries the walk target the header does not name). Amendment 77 named exactly TWO stale comments (Makefile:17 + the pyproject "NO [project] table" note) — both recomposed; the header is a third surface outside the dispatch's scope, named here for a ruling, never edited unilaterally.
2. PROCESS, honestly recorded: the patch's first fire REFUSED at a hunk-count checksum (the pyright hunk's post-image miscounted 7 for 8) — the parse refused, the tree untouched, the corrected header applied clean on the second fire. Zero findings at the apply; zero suppressions anywhere.
