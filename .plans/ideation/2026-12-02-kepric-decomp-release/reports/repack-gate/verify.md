<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — repack-gate/verify

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T23:12:30Z |
| 2 | report | kensho | 2026-12-02T23:16:52Z |
## Reported by kensho — 2026-12-02T23:16:52Z

THE REPACK-GATE'S VERIFICATION LEG — kensho's report (packet repack-gate/verify, 2026-12-02). Seat: kensho (verify). Instruments: my own — lint (check + typecheck), test, read, grep, glob, calculate (one probe op), friction (five ledger reads), junro (this filing). NO git at my seat, no shell; every prior claim priced before this report carried it.

## THE COMPOSED CONDITIONS — QUOTED VERBATIM (the store's route record, .junro/junro.json, the gates map's repack-gate entry; the add-gate amendment at the record carries the same four byte-identical)

repack-gate (type: deterministic-check), conditions:

1. "the [project] table per the calculate form field by field (Q-release-repack's ruling carried; v0.1.0 the fresh line per H9; the ruled floor; the cycle broken by construction — no [packet] extra, no clarity-core edge; dependencies = [] present-and-empty; both entry forms; py.typed; ONE dynamic version source; the sdist carries tests/, the wheel never; .plans/ .opencode/ .github/ excluded) (kensho verifies)"

2. "the riders closed as the one act's legs: the hook's invocation fix + ONE-act wiring live (a staged .py firing the pre-commit at the resolved pyright form; FR-MEM-0002+0005 closed), the dev-extra carrying kepric-calculate + the wrapper's cross-project invocation resolving (FR-MEM-0008 closed), the isort return (the convenor's patch.py regen + the select edit; FR-MEM-0001 closed), the check-op widening (FR-MEM-0004 closed) (kensho verifies)"

3. "make check + make typecheck + the golden battery green at the repacked tree (0/0/0) (kensho verifies)"

4. "the one-act's width true to the ruling, every rider's closure named at the ledger (hyoka assesses)"

Conditions 1-3 are kensho-named and priced below; condition 4 is hyoka's leg, not priced here.

## CONDITION 1 — THE [PROJECT] TABLE — VERDICT: GREEN, every field at its line (pyproject.toml read whole)

- name = "kepric-decomp" :17; dynamic = ["version"] :18; requires-python = ">=3.11" :19 (the ruled floor — the lock's own line agrees: uv.lock:3 `requires-python = ">=3.11"`, the uv warning's cure)
- license = "MIT" :20 + license-files = ["LICENSE"] :21; authors = [{ name = "Mark A Losey" }] :22-24; classifiers :25-35 (nine rows); keywords :36
- dependencies = [] :37 — PRESENT AND EMPTY (the zero-dependency law as identity)
- [project.urls] Homepage = "https://github.com/markalosey/kepric-decomp" :39-40; [project.scripts] kepric-decomp = "kepric_decomp.command:main" :42-43; [project.optional-dependencies] dev = ["pytest", "pyright", "kepric-calculate>=0.2.0,<0.3"] :45-46 — the dev group's three; NO [packet] extra, no clarity-core edge — the cycle broken by construction
- [build-system] requires = ["hatchling"] :13, build-backend = "hatchling.build" :14
- ONE dynamic version source: [tool.hatch.version] path = "src/kepric_decomp/__init__.py" :48-49 + __init__.py:37 `__version__ = "0.1.0"` — v0.1.0 the fresh line, never hand-synced anywhere else
- THE WHEEL'S LEAN (the hatch targets' bytes): [tool.hatch.build.targets.wheel] packages = ["src/kepric_decomp"] :51-52 — the package only, py.typed measured inside the package dir (src/kepric_decomp/py.typed, glob-confirmed), NEVER tests, NEVER fixtures
- THE SDIST: include :55-65 (src, tests, fixtures, README.md, LICENSE, CONTINUATION.md, Makefile, pyproject.toml, uv.lock — the sdist carries tests/); exclude :66-78 — .plans :67, .opencode :68, .github :69, opencode.json :70 (among them, verbatim), .githooks :71, .venv, .ruff_cache, .pytest_cache, __pycache__, .env, .envrc
- BOTH ENTRY FORMS: the console script :42-43 + src/kepric_decomp/__main__.py (read whole, 26 lines: `from .command import main` / `raise SystemExit(main())`); command.main measured at command.py:91
- THE BUILD (receipt 1, priced at the disk): dist/ read — 3 entries: kepric_decomp-0.1.0-py3-none-any.whl + kepric_decomp-0.1.0.tar.gz + .gitignore (`*` — never tracked); both names carry 0.1.0; the wheel dialect py3-none-any, the sdist tar.gz. Byte sizes not readable at this seat's instruments (the binary-read refusal class — tansa's receipt 1 quoted the same refusals); named, never a stain on the build.

## CONDITION 2 — THE RIDERS CLOSED AS THE ONE ACT'S LEGS — VERDICT: GREEN at the functional tier, each rider priced first-hand

(a) THE HOOK'S INVOCATION FIX + ONE-ACT WIRING LIVE (FR-MEM-0002+0005): .githooks/pre-commit read whole (39 lines) — :28 verbatim `PYRIGHT_OUT=$(uv run pyright $STAGED_PY 2>&1)` — a staged .py firing the pre-commit at the resolved pyright form; the wiring priced first-hand: .git/config:8 verbatim `	hooksPath = .githooks` (tab-indented as on disk); the invocation RESOLVING priced at my own instrument — the wrapper's typecheck op fired `uv run pyright` and returned "0 errors, 0 warnings, 0 informations": the [project]-era resolution proven live (FR-MEM-0002's debt — the uv run form now spawns).

(b) THE DEV-EXTRA CARRYING KEPRIC-CALCULATE + THE WRAPPER'S CROSS-PROJECT INVOCATION RESOLVING (FR-MEM-0008): pyproject:46 carries kepric-calculate>=0.2.0,<0.3; THE LOCK'S OWN BYTES: uv.lock:24-26 — name = "kepric-calculate", version = "0.2.0", `source = { registry = "https://pypi.org/simple" }` — PUBLIC PYPI, the artifacts at files.pythonhosted.org (:27 sdist, :29 wheel), the bounded pin at :45 `">=0.2.0,<0.3"`; MY OWN CALCULATE PROBE — the engine answered at this seat, the trace verbatim: {"op": "sum", "args": {"values": "[24, 15, 22]"}, "result": 61} (the probe's arithmetic self-describes this report's facts: 24 corpus texts + 15 battery pins + 22 format lines) — the wrapper routed, the deterministic trace came back; keisan's re-probe receipt corroborates ({"op": "sum", "args": {"values": "[34, 5, 28, 7]"}, "result": 74, reports/repack/keisan-reprobe.md).

(c) THE ISORT RETURN (FR-MEM-0001): pyproject:93 `select = ["E4", "E7", "E9", "F", "I"]` — the I rule live; patch.py's compliance priced FIRST-HAND: my own check op ran `uv run ruff check .` over the whole tree — .opencode/scripts/patch.py included, the FR-MEM-0001 finding's own surface — and returned "All checks passed!": the regen's receipt 3a held at my instrument (the tree I001-free with I live); tansa's receipt 3a (patch.py:57-65 sorted, all 8 imports in the head block) corroborated.

(d) THE CHECK-OP WIDENING (FR-MEM-0004): NOT CARRIED at the regen — priced first-hand: my own wrapper's check op composes make lint (the run's own header: "uv run ruff check ."); the ledger entry read first-hand: FR-MEM-0004 — status triaged, disposition EARNED-LATER (the banked closure the record names; tansa's receipt 3b: lint.ts:32 still runArgv(["make", "lint"])). The closure's shape at this gate is the earned-later disposition; the guard's own runtime word owed at its named lane (see NAMED OPEN).

## CONDITION 3 — MAKE CHECK + MAKE TYPECHECK + THE GOLDEN BATTERY GREEN (0/0/0) — VERDICT: GREEN at the 0/0/0 bar; the three instruments' words verbatim, fired at my own seat

- THE WRAPPER'S CHECK OP (make lint, I live): "uv run ruff check . — All checks passed!" — zero findings.
- THE WRAPPER'S TYPECHECK OP (make typecheck — the cured uv run form, Makefile:18): "uv run pyright — 0 errors, 0 warnings, 0 informations" — the full 0/0/0 across the whole tree, the 8 pytest-resolution errors dead at their root.
- THE BATTERY at MY test wrapper: "...............  [100%] — 15 passed in 0.04s" — 15/15.
- THE GUARD-PLANS LEG of make check (Makefile:20-43, a git check-ignore query): no instrument at this seat reaches it (NO git at my seat, no shell; the wrapper's check op composes make lint — the widening not carried, FR-MEM-0004 earned-later — the convenor's dispatch itself routes the check leg to the wrapper's check op). The guard's SUBSTANCE priced by reads, the FR-MEM-0004 precedent's own lane: .plans/ present and read all session (this report's every record citation lives there); the root .gitignore carries NO plans entry (grep: no matches) — the tracked-never-ignored state holds at the read. The guard's own runtime word remains owed at the earned-later lane — named, never silently skipped.

## THE NEW INSTRUMENT STATE — AMENDMENT 64 PRICED FIRST-HAND, THE BATTERY'S SELF-SERVED GREEN NAMED

Amendment 64's note: "A NEW INSTRUMENT STATE: pytest resolving at the project venv means the SEATS' test wrapper now reaches the battery's green — kensho's gates can verify the runtime at their own instruments (the [project]-less era's last instrument wall fallen)." PRICED: my test wrapper fired the battery — 15 passed in 0.04s — THE SEATS' FIRST SELF-SERVED RUNTIME WORD THIS ARC. Every prior runtime word this arc rode the ruling party's ephemeral uv lane (the red at amendment 37, the green at 44, the post-cure green at 45, the corpus fires at 54/56, the one-act's words at 60); this one is my own instrument's word — the [project]-less era's instrument wall fallen, named as such.

## THE IDENTITY CENSUS'S RE-GREP (my own, over the package's Python whole)

- THE FORMAT'S 22 STANDING: src/kepric_decomp — 12 lines, all in check.py, every one the format class (.junro/ heart, junro.json): check.py:6, 7, 42, 45, 48, 114, 120, 125, 127, 128, 133, 147; tests/test_golden_battery.py — 10 lines: :359, :363, :371, :373, :393, :432, :433, :454, :456, :467. Twelve + ten = TWENTY-TWO, all format-class — tansa's census + jikko's re-grep confirmed at my own grep.
- THE API/PROSE/CLI CLASSES ZERO: grep "check_junro|JunroArgumentParser|junro-cues|junro\(\)" over ALL the tree's Python (src, tests, fixtures, .opencode): NO MATCHES.
- THE NEW NAMES STANDING: check_effort (__init__.py:30, command.py:37, the battery's seam import :52), cued() (command.py:121, the battery's pins), --cues (command.py:79-82), DoctrineArgumentParser (command.py:42 — the naming-law name of its act).
- THE LOCKSTEP: fixtures/run_gallery.py:74 `if row["preset"] == "cued"` — the coupling string renamed; zero junro strings in the fixtures' Python (grep: no matches); the manifest's SIX cued rows (prompt-11, 14, 15, 17, 18, 20 — preset "cued", their commands carrying --cues) + the status field's re-open-by-ruling named verbatim (manifest.json:6).

## THE CORPUS FROZEN (the subject's state, priced at the disk)

fixtures/ glob-counted: 24 .txt texts (task-01..03 + prompt-01..21) + manifest.json + README.md + run_gallery.py; manifest.json read whole (445 lines): "n": 24, "shape": "3 task-tier texts + 21 prompt-tier texts", status "frozen 2026-12-02" with the register-balance judgment green and the identity re-open named. THE GALLERY GREEN THREE TIMES — the ruling party's runtime words at the record, cited as such (my seat has no shell; the runner is not a pytest surface): amendment 54 ("24 rows, 0 flips" — the local fire), amendment 56 (the frozen manifest's re-fire, "24 rows, 0 flips"), amendment 59 (the renamed gallery, "24 rows, 0 flips").

## THE CURES' LINES

- THE BATTERY'S BLANK COLLAPSE (amendment 64's true cure): tests/test_golden_battery.py read — :52 the kepric_decomp import (the block :46-52 byte-identical to its born form), :53 ONE blank, :54 the fixtures comment: the two-blank tail collapsed to one; the file now 520 lines (521 at the pre-cure read — the one-line delta); the probe matrix receipted at reports/repack/cures.md (15 probe files, zero residue).
- THE MAKEFILE'S UV RUN FORM: Makefile:18 verbatim `	uv run pyright` — the cure landed, fired green at my typecheck op. RIDER NAMED OPEN: Makefile:17's stale birth-era comment ("via uvx — not a project dep at the birth; NO [project] table") — the named later-sitting one-liner, never unilaterally rewritten.

## THE BATTERY ON THE RENAMED, CURED BYTES

15 tests counted at the file (the ten pins + pin 12's three store-contract tests + the H11 lane test + the determinism test), all carrying the renamed seam (check_effort/cued()/plain()); my run: 15 passed — the renamed, cured bytes green at my own instrument.

## THE LEDGER'S STATES (read first-hand; the triage axis is hyoka's leg to assess)

FR-MEM-0001: status open, disposition unset. FR-MEM-0002: status open, disposition unset. FR-MEM-0004: status triaged, disposition earned-later. FR-MEM-0005: status triaged, disposition earned-later. FR-MEM-0008: status triaged, disposition earned-later. The riders' FUNCTIONAL closures all verified at the tree (conditions 1-3 above); the ledger's closure-NAMING (condition 4) stands at hyoka's assessment with these states as read.

## NAMED OPEN (the honest tail)

1. CONDITION 4 — hyoka's leg: the one-act's width true to the ruling, every rider's closure named at the ledger (the triage states above; FR-MEM-0001/0002 open with unset dispositions at this read).
2. THE REFIRE INCREMENT (repack/refire, shindan, the refire-gate) — the corpus re-fire over hikari's standing profile: the stage's other increment, open.
3. THE LANDS — the public stage (docs, walk) and the publish stage: downstream of refire-gate + repack-gate green.
4. THE GUARD-PLANS RUNTIME WORD — FR-MEM-0004's earned-later lane (the widening at a future regen, or the convenor's sanctioned make check at the git lane).
5. Makefile:17's stale comment — the named one-liner.
6. The pytest table's stale comment (pyproject:96-99, "NO [project] table is born here") — package.md's named gap (a), kept byte-identical per the ruling.
7. The docs unit's FORMAT-NAMED-AS-FACT sentence (Q-release-identity's owed line) — the public stage's leg.
8. The build's byte sizes — not readable at this seat's instruments (the binary-read refusal class); never a stain on the build.

## THE VERDICT, ONE LINE

The repack-gate's three kensho-named conditions GREEN at first-hand instruments — the [project] table whole field by field, the riders closed at the tree (the hook wired and resolving, the dev-extra live from public PyPI, the I rule live and the tree clean under it, the widening banked earned-later), the 0/0/0 bar live (ruff "All checks passed!" / pyright 0-0-0 / battery 15 passed — the battery's green THE SEATS' FIRST SELF-SERVED RUNTIME WORD THIS ARC); condition 4 (hyoka) and the named opens stand behind this report.
