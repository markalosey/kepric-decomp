<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — release/readback

**Route:** release-031 (composed) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-20T01:54:02Z |
| 2 | report | kensho | 2026-12-20T02:02:17Z |
## Reported by kensho — 2026-12-20T02:02:17Z

THE 0.3.1 RELEASE READ-BACK — VERIFICATION (kensho, packet release/readback, effort release-031, question Q-release-031). Tree: /Users/marklosey/projects/kepric/kepric-decomp, 2026-12-19. Verification only — this seat judged and changed nothing in the tree; this report is the store's only write from this seat (plus one friction entry at the member ledger: FR-MEM-0054, the lane-gap finding's governed home).

BAR 1 — THE STANDING BAR: GREEN — zero errors, zero warnings. Exactly what ran through the pack's fixed-argv lanes, each verbatim return:

1. make lint (the Makefile :19-20 lint target — `uv run ruff check .`): returned verbatim —
"uv run ruff check ."
"All checks passed!"
Zero findings.

2. make typecheck (the Makefile :22-23 typecheck target — `uv run pyright`): returned verbatim —
"uv run pyright"
"0 errors, 0 warnings, 0 informations"
Zero errors, zero warnings (informations zero too).

3. The battery (the test lane, op all — the engine .opencode/scripts/test_runner.py fires `uv run pytest tests -q`): returned verbatim —
"........................................................................ [ 96%]"
"...                                                                      [100%]"
"75 passed, 16 deselected in 0.16s"
75 passed, 0 failed, 0 warnings. The 16 deselected are the marker-gated walk/refire suites (the walk file probed alone: 12 deselected — the refire remainder 4), ruled-deselected by pyproject.toml :132's addopts ["-m", "not walk and not refire"] — the CI plain battery's own shape, never a warning.

BAR 2 — THE METADATA WHOLE: GREEN at every first-hand leg; the version-probe leg UNRUN — no lane (named loudly, never padded).

(a) THE ONE SOURCE, VERBATIM (kaidoku raw, the tree's true bytes): src/kepric_decomp/__init__.py — 51 lines, EOL LF, mtime 1797731590 (the apply's touch):
:50 "# The ONE dynamic version source — never hand-synced anywhere else."
:51 __version__ = "0.3.1"
The comment intact; the literal 0.3.1; the file still 51 lines — a pure literal swap.

(b) THE DYNAMIC CHAIN, CONFIGURED AND WHOLE (pyproject.toml, 148 lines read whole): :18 `dynamic = ["version"]`; :67-68 `[tool.hatch.version]` + `path = "src/kepric_decomp/__init__.py"` — hatch reads :51, the one source; NO static version field anywhere in the file. uv.lock's root entry read first-hand (:80-101) — `source = { editable = "." }`, version-free, mtime 1797562558 untouched; the lock's only version-shaped rows are dev pins on OTHER family packages (kepric-calculate/kepric-kiroku ">=0.2.0,<0.3"). No second version source exists.

(c) THE VERSION PROBE — NOT RUN, NO LANE: the dispatched probe (uv run python -c "import kepric_decomp; print(kepric_decomp.__version__)") cannot fire at this seat — the pack carries no shell and no python -c lane (the execution lanes: make lint, make typecheck, and the pytest engine alone; the seat's own precedent, consistency/readback 2026-12-20T01:37:56Z, names the same surface; filed FR-MEM-0054). The printed value's verbatim receipt is OWED at a lane that carries it. The nearest first-hand chain this seat serves: the source literal (a) + the chain configuration (b) + the battery's import-clean run (the 75-passed battery imports kepric_decomp at pythonpath=["src"] — the module serves at the runtime). THE PROBE LEG LANDS AS A NAMED GAP, NOT A GREEN.

(d) THE CHANGELOG'S 0.3.1 SECTION, WELL-FORMED (raw, verbatim): CHANGELOG.md — 46 lines (+6 exactly), EOL LF, mtime 1797731590:
:3 "## 0.3.1 — 2026-12-19" — the header, dated per the file's own convention (newest-first, no Unreleased);
:5 "One metadata surface, no behavior change — the floor-consistency completion." — the summary line;
:7 the **Changed:** bullet (the trove classifiers `Programming Language :: Python :: 3.12`, `3.13`, `3.14` — the floor-consistency completion; no code, dependency, or behavior change rides the release).
The section spans :3-8 between the file header (:1-2) and the 0.3.0 entry — byte-identical to the census-composed section (the apply's diff and the live file agree). THE 0.3.0 ENTRY UNTOUCHED: :9 "## 0.3.0 — 2026-12-18", :11 the summary line, :13-17 the five bold-labeled bullets (Added / Added (advisory) / Measured / Changed / Added) — the pre-sweep :3-40 riding at :9-46, the seam byte-identical.

(e) THE README'S MIRROR IN PLACE (raw, verbatim): README.md — 210 lines (+6 exactly), mtime 1797731590:
:183 "## What changed in 0.3.1" — the header;
:185 "One metadata surface, no behavior change:" — the summary;
:187 the **Changed:** bullet (the support classifiers 3.12, 3.13, 3.14 — the 3.14 leg completing the floor-consistency arc).
History intact below: :189 "## What changed in 0.3.0" (the section whole at :189-196), the 0.2.0 history at :198+. :5's badge is PyPI-driven — no edit owed.

(f) THE WIDE LENS — ZERO OTHER 0.3.0-BEARING LIVE TEXT: GREEN. The construction, disclosed whole:
- kaidoku locate "0.3.0" over the content index: 95 hits, EVERY page walked (offsets 0-95). The live-tree hits: README.md and CHANGELOG.md alone — the two intentional history surfaces ((d)/(e)); every other hit rides .plans/ (history, excluded per the lens).
- The index's src/tests blind spot (the index carries no .py docs — a DecompConfig probe returned 150 hits, all .plans/) covered first-hand: __init__.py:51 now 0.3.1 ((a)); the one other src literal — harness/probe.py:49-53's "either 0.3.0 or 0.2.2" — read verbatim: it is PROBE_TEXT, the harness's pinned ask fired at the measured serve (the census's ruling: pinned probe data, never a version claim; moving it would re-baseline the harness's receipts — the bump does not touch it); the two prior independent whole-read receipts (the floor-consistency census §7: all 16 src modules + 3 test files; the release-031 census §1) corroborate zero other version literals in src/ and tests/.
- The remaining live config/docs read first-hand: pyproject.toml (148, whole — no version field), Makefile (62, whole — zero version literals), uv.lock :80-101 (version-free root entry), CONTINUATION.md (31/31 — birth-era handoff history, no version surface), the census's .github/ whole-reads (the only version-shaped pins the uv tool 0.9.5 and the interpreter legs — never the package version).
- The mtimes corroborate the three-edit story: __init__.py / CHANGELOG.md / README.md all at 1797731590 (the apply's single touch); pyproject.toml 1797730352, uv.lock 1797562558, Makefile 1797562383, probe.py 1797560784, test_walk.py 1797005514, CONTINUATION.md 1796192464 — all older, untouched by the sweep (the pre-sweep whole-read receipts remain valid for every untouched file).

BAR 3 — THE BUILD SMOKE: NOT RUN — NO LANE AT THIS SEAT. The dispatch names the build as this seat's fixed-argv act; the pack carries no such act: the execution lanes are make lint, make typecheck, and the pytest engine (argv fixed at [uv, run, pytest, <path>, -q]) — no shell, no uv build. The walk lane probed at the runtime: op one on tests/test_walk.py returned verbatim "12 deselected in 0.01s" — the tree's own addopts deselect the walk, and the engine's fixed argv admits no -m override. THE RECEIPTS:

- THE 0.3.1 ARTIFACTS ARE ABSENT — both probes refused verbatim:
"REFUSAL: the file is absent / Expected: an existing file at the tree / Found: no file at dist/kepric_decomp-0.3.1-py3-none-any.whl / Next-action: check the path — the raw lane reads the tree's real bytes"
"REFUSAL: the file is absent / ... Found: no file at dist/kepric_decomp-0.3.1.tar.gz ..."
The wheel and sdist are NOT minted; the version rides no artifact name yet.

- THE dist/ STATE, NAMED EXACTLY (the walk's fixture globs dist/kepric_decomp-*.whl, sorted()[-1] the newest):
  - dist/kepric_decomp-0.3.1-py3-none-any.whl — ABSENT (the refusal above)
  - dist/kepric_decomp-0.3.1.tar.gz — ABSENT (the refusal above)
  - dist/kepric_decomp-0.3.0-py3-none-any.whl — PRESENT (the stale 0.3.0 wheel: the raw probe found bytes on disk — "UnicodeDecodeError: 'utf-8' codec can't decode byte 0xf4 in position 15" — the operational-failure class proving the file's existence, distinct from the absent class)
  - dist/kepric_decomp-0.3.0.tar.gz — PRESENT (the same class: "byte 0x8b in position 1" — the gzip magic, the sdist's real bytes)
  - dist/walk-log.txt — PRESENT: the 0.3.0 walk's log (111 lines, mtime 1797641375), its :2 reading verbatim "the wheel by glob: kepric_decomp-0.3.0-py3-none-any.whl" — the last walk walked the 0.3.0 wheel
  - dist/hikari-pin.txt — PRESENT: the retained hikari datum (8 lines)

- THE BUILD'S EXIT STATE: none exists — the build never ran at this seat. The build smoke is OWED at a lane that carries it.

THE LANDING'S GATE (the route's own law, read at the route record): "the walk-gates-the-tag law (the blind walk over the built artifact green BEFORE any tag)" — the route's input; the stop-condition "the walk green before the tag". The build+walk fires at the hand's make walk (uv build + uv run pytest -m walk, Makefile :50-52), per the 0.3.0 precedent (release/walk-tag, THE HAND'S RECEIPTS); the tag v0.3.1 waits on it. NOTE for the hand: dist/ carries the stale 0.3.0 pair alongside which the fresh build will land — the walk's fixture takes sorted()[-1], the newest wheel by name, so the fresh 0.3.1 wheel wins the glob; the stale 0.3.0 pair remains resident (uv build does not clean dist/).

FINDING (filed at the friction ledger, the governed home): FR-MEM-0054 — the dispatch's bar-3 build ask and bar-2 probe ask name lanes absent from the verify pack (tool-usage / capability-loss/missing, severity medium, detectability immediate; the dispatch composed against a pack projection broader than the seat's actual function set).

VERDICT, WHOLE: (1) THE STANDING BAR GREEN — ruff "All checks passed!", pyright "0 errors, 0 warnings, 0 informations", the battery "75 passed, 16 deselected" — zero errors, zero warnings. (2) THE METADATA WHOLE GREEN at every first-hand leg — the one source serves 0.3.1 verbatim (:50's comment intact), the dynamic chain configured whole, the CHANGELOG section well-formed with the 0.3.0 entry untouched, the README mirror in place with history intact, the wide lens clean — EXCEPT the version probe, UNRUN (no lane), named not padded. (3) THE BUILD SMOKE NOT RUN — no lane at this seat; the 0.3.1 artifacts absent (both refusals verbatim), the dist/ state named exactly, no exit state to report. THE RELEASE DOES NOT LAND ON THIS REPORT ALONE: the walk's green at the fresh 0.3.1 artifacts remains the tag's gate (the route's own law), and the probe's printed value remains unreceipted until a lane that carries it fires. No green was padded; every gap is named.
