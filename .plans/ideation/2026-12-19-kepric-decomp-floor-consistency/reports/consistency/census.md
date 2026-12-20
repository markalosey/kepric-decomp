<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — consistency/census

**Route:** floor-consistency (composed) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-20T01:26:08Z |
| 2 | report | tansa | 2026-12-20T01:31:47Z |
## Reported by tansa — 2026-12-20T01:31:47Z

# THE FLOOR-CONSISTENCY CENSUS — every Python-version naming surface in the kepric-decomp tree, verbatim, marked against the ruled floor/matrix

Packet consistency/census, effort floor-consistency (the store at .plans/ideation/2026-12-19-kepric-decomp-floor-consistency/), question Q-floor-consistency. Reported by tansa (探査 — discover), read-only by design. The tree: /Users/marklosey/projects/kepric/kepric-decomp. Dated 2026-12-19 (the ledger's UTC stamps read 2026-12-20).

The consistency anchor (the ruled form every surface is marked against): requires-python = ">=3.12" (pyproject.toml:27) + the ruled matrix {3.12, 3.13, 3.14} (pyproject.toml:21-26's comment, re-baselined 2026-12-17) + the swept CI matrix (ci.yml:23, the sweep's apply at commit b8dd0b9, CI #22/#23 green). The collaborator's ruling (2026-12-19): "We need to make everything consistent and proper."

The marking convention (the dispatch's own): consistent (reads the ruled form) or lagging (must move). The stores' records under .plans/ are history, append-only — EXCLUDED from the consistency lens, never rewritten (their hits are the anchor's provenance, cited at their paths).

Instruments: kaidoku raw (the tree's true bytes, exact numbered lines, EOL disclosed) — every package-surface file read WHOLE; kaidoku locate (the content index) for the wide lens; junro query for the store's records; absence established by the raw lane's refusal (the honest absent). DISCLOSED: the locate lane indexes markdown and the stores' records, NOT .yml/.toml/.py/.lock files — the raw reads are the lens's evidence for those classes (and every such file the census names was read whole or at its cited slices; uv.lock's four slices + the ci-floor sweep's whole-read receipt corroborate the rest of the lock).

## §1 — pyproject.toml (147 lines, read whole)

- :21-26 (the ruled-matrix comment), verbatim: "# The ruled package floor — the matrix {3.12-3.14}, re-baselined 2026-12-17 at" / "# the kiroku-migration window (the collaborator's ruling \"move it up to 3.12\":" / "# the family's harness plane — kepric-kiroku at >=3.12 — joined at this tree," / "# the 3.11 split retired); the release's >=3.11 floor (the Q-release-repack" / "# ruling, amendment 55's broken-window cure) superseded at the owner's" / "# standing precedent." — CONSISTENT (the ruled form's own record: the matrix {3.12-3.14}, the 3.11 split retired, the >=3.11 floor superseded).
- :27 — `requires-python = ">=3.12"` — CONSISTENT (THE DECLARATION — the anchor itself, stands untouched).
- :33-42 — the classifiers, verbatim: `classifiers = [` · :34 `"Development Status :: 4 - Beta",` · :35 `"Environment :: Console",` · :36 `"Intended Audience :: Developers",` · :37 `"Operating System :: OS Independent",` · :38 `"Programming Language :: Python :: 3",` · :39 `"Programming Language :: Python :: 3 :: Only",` · :40 `"Programming Language :: Python :: 3.12",` · :41 `"Programming Language :: Python :: 3.13",` · :42 `]` — **LAGGING: :40 and :41 carry 3.12 and 3.13 and NO "Programming Language :: Python :: 3.14" exists while the ruled matrix is {3.12, 3.13, 3.14}** — the known candidate lag CONFIRMED first-hand (kensho's observation at the ci-floor readback stands).
- :24 — "the release's >=3.11 floor (the Q-release-repack" (continuing :25-26: "ruling, amendment 55's broken-window cure) superseded at the owner's / standing precedent.") — CONSISTENT (history named AS SUPERSEDED — the comment's own word — never a support claim; the sweep marked the same text at-floor).
- No other version claims: :44 `dependencies = []` (no markers); :59 the dev extra — package-version bounds only (`kepric-calculate>=0.2.0,<0.3`, `kepric-kiroku[knowledge]>=0.2.0,<0.3` — never interpreters); :64 `harness = []` (a marker extra); :133-147 `[[tool.uv.index]]` + `[tool.uv.sources]` — registry routing (kepric Gitea index, default=false, explicit=true), NO interpreter pin.

## §2 — .github/workflows/ci.yml (52 lines, read whole)

- :2-3 (the leading comment), verbatim: "# push and PR to main; the matrix over the floor's pythons (3.12, 3.13, 3.14 —" / "# requires-python >=3.12's own range, re-baselined 2026-12-17, 3.13 the measured runtime) running the" — CONSISTENT: the swept ruled form stands. The pre-sweep sub-floor text (the matrix ["3.11", "3.12", "3.13"] and "requires-python >=3.11's own range" — the ci-floor census §1's verbatim record) is GONE from the live tree: the sweep's apply receipt names ci.yml lines 2, 3, 23 as the only lines touched (.plans/ideation/2026-12-19-kepric-decomp-ci-floor/reports/sweep/apply.md — history, cited).
- :23 — `python-version: ["3.12", "3.13", "3.14"]` — CONSISTENT — the swept ruled form CONFIRMED standing first-hand (the dispatch's confirmation ask, answered from the live bytes).
- :29 — `uv sync --extra dev --python ${{ matrix.python-version }}` — CONSISTENT (the matrix's consumer; all three legs at-floor).
- :40 / :51 — `uv sync --extra dev --python "3.13"` (the ruff and pyright jobs) — CONSISTENT (3.13 ∈ the matrix — "the measured runtime" per :3's ruled comment).
- No `actions/setup-python` anywhere in the tree; the `astral-sh/setup-uv@v6` pins pin the uv TOOL ("0.9.5" at :28, :39, :50), never an interpreter. ci.yml:23 is the ONLY python-version input in the whole tree.

## §3 — .github/workflows/release.yml (84 lines, read whole)

- :49 — `uv venv --python "3.13" /tmp/wheel-env` — CONSISTENT (the wheel-test's interpreter pin at 3.13 — the measured runtime, within the ruled matrix; release.yml's single interpreter pin).
- :50 — `uv pip install --python /tmp/wheel-env dist/*.whl pytest` — a venv PATH (the env minted at 3.13 at :49), not a version request.
- :27 — `uv build` — no interpreter request (resolves per requires-python).
- release.yml's own header comment (:1-9) names no versions; the "measured runtime" ruling lives at ci.yml:3. No other version naming anywhere in the file — no lag in release.yml.

## §4 — uv.lock (534 lines; the head :1-60, the slices :286-294 / :365-380 / :505-534 read first-hand; the ci-floor sweep census §5's whole-read receipt — 2026-12-20, the same bytes — corroborates no other version-bearing text)

- :3 — `requires-python = ">=3.12"` — CONSISTENT (the mirror, byte-identical to pyproject.toml:27).
- :372 — `{ name = "typing-extensions", marker = "python_full_version < '3.13'" }` (referencing 0.37.0's conditional dependency, :365-377) — the ONLY Python-version-tied marker in the lock — CONSISTENT: a resolution marker INSIDE the >=3.12 envelope (installs typing-extensions only below 3.13), never a floor claim, never a sub-floor request.
- :290 — `{ name = "colorama", marker = "sys_platform == 'win32'" }` (pytest 9.2.0's conditional dependency) — a PLATFORM marker, not a Python version (named for completeness).
- :518-524 — tantivy 0.27.0's wheels carry cp311-abi3 tags (e.g. :518 `.../tantivy-0.27.0-cp311-abi3-macosx_10_12_x86_64.macosx_11_0_arm64.macosx_10_12_universal2.whl`) — the live tree's only 3.11-bearing artifact strings — CONSISTENT (abi3 stable-ABI artifact tags of a RESOLVED DEPENDENCY — kepric-kiroku[knowledge]'s index leg — compatible 3.11+, artifact compatibility, never an interpreter request of the package).
- The other wheel tags (the sweep's whole-read receipts): markupsafe cp312-cp315 (:129-233), rpds-py cp312+ (:385-484), pyyaml cp312-cp315 (:307-362) — artifact tags, never requests; ruff's and typing-extensions' wheels are py3-none (version-free, :505-509, :532-534).

## §5 — README.md (204 lines, read whole)

- :5 — the badge row; the Python badge, verbatim: `[![Python](https://img.shields.io/pypi/pyversions/kepric-decomp.svg)](https://pypi.org/project/kepric-decomp/)` — PyPI-DRIVEN (serves the PUBLISHED classifiers). Marking: CONSISTENT BY CONSTRUCTION — a derived mirror, not a claim: it renders the live PyPI metadata (0.3.0, live at PyPI 2026-12-18 — the strategies store's release/publish receipt, .plans/ideation/2026-12-11-kepric-decomp-strategies/reports/release/publish.md), which carries the pre-completion classifier set; it completes automatically at the next release's publish — the propagation the route's own title names "honestly named for the next release" (the release timing the collaborator's own call, never assumed). No edit is owed at README.md for the classifier lag.
- :17 — "Public PyPI, Python 3.12 or newer, **zero dependencies** — the package's dependency list is empty, and the whole engine is Python's standard library. Nothing to resolve, nothing to drift." — CONSISTENT (the at-floor claim, matching >=3.12 exactly; no 3.11 support claim).
- :189 — "- **Changed:** the Python floor re-baselined to 3.12 — the 3.11 support retired at the family's harness plane." — CONSISTENT (the retirement mention — the README's ONE 3.11 naming, and it names 3.11 RETIRED).
- No other version claims; the "What changed in 0.3.0" section (:183-190) mirrors the CHANGELOG's 0.3.0 entry — consistent. The CI badge at :5 names ci.yml (the swept workflow) — consistent.

## §6 — CHANGELOG.md (read WHOLE: 40 lines, 5,315 bytes, EOL LF) — the structure and the convention

- The form: `# Changelog` (:1), then version sections NEWEST-FIRST, each `## <semver> — <YYYY-MM-DD>`: :3 `## 0.3.0 — 2026-12-18` · :13 `## 0.2.1 — 2026-12-11` · :21 `## 0.2.0 — 2026-12-11` · :34 `## 0.1.1 — 2026-12-03` · :38 `## 0.1.0 — 2026-12-03`.
- NO Unreleased/next-version section exists — nothing rides between :1 and :3; the file's convention carries entries ONLY under dated, versioned release sections (each entry minted at its release).
- The 0.3.0 entry's form: a one-line prose summary (:5 — "One additive surface, one advisory extension, a support floor, and an optional component — the renderer and harness arcs."), then labeled bullets with bold class labels: :7 **Added:** (the strategy field) · :8 **Added (advisory):** (counted_items) · :9 **Measured:** (the battery 58/58, the gallery, the refire) · :10 **Changed:** (the floor re-baseline) · :11 **Added:** (the harness extra). The 0.2.x entries share the shape (**Added:** / **Added (cued preset):** / **Measured:** / **Unchanged:**); the 0.1.x entries are bare bullets without the summary line.
- The version-claim content: :10 — "- **Changed:** the Python floor re-baselined to `>=3.12` — the 3.11 support retired at the family's harness plane." — CONSISTENT (accurate history; the tree's second and last 3.11 naming, again RETIRED).
- WHERE A METADATA CHANGE (THE CLASSIFIER COMPLETION) PROPERLY RIDES, per the file's own convention: a NEW dated version section (the `## <version> — <date>` form) minted for the change, carrying a labeled bullet — the file's own precedent is 0.3.0's :10, the floor re-baseline (a metadata change) riding as a **Changed:** bullet under the release's dated section. There is NO Unreleased section to park it in; the convention's form is: the bullet lands under the next version's section at the change's ship. (Structural observation beside it: the README's "What changed in 0.3.0" section :183-190 mirrors the CHANGELOG's 0.3.0 entry — the two docs' established mirroring.)

## §7 — the wide lens (the phrases '3.11' / '3.12' / '3.13' / '3.14' / 'python-version' / 'requires-python' across the live tree's package surface)

- **src/ — all 16 modules read WHOLE, zero Python-version claims**: __init__.py (51), __main__.py (26), command.py (148), configure.py (57), judge.py (215), check.py (166), measure.py (329), py.typed (1 — the empty marker), harness/__init__.py (24), harness/probe.py (134), harness/fires.py (442), harness/loads.py (345), harness/serves.py (171), harness/scores.py (370), harness/strategy.gbnf (13), harness/strategy-ask.md (17). The version literals present are the PACKAGE's, never Python's: __init__.py:51 `__version__ = "0.3.0"` (the ONE dynamic version source — never hand-synced); probe.py:50-52's probe text names 0.3.0/0.2.2 (package versions); serves.py:107 names "the qwen4 at llamacpp.kepric.io" (the model serve, not a Python claim). CONSISTENT — no claims, no interpreter requests; resolution rides requires-python.
- **tests/ — the three test files read WHOLE, zero Python-version claims**: test_golden_battery.py (1,226 lines — the 58-pin battery), test_walk.py (486 — the marker-gated e2e walk), test_refire.py (366 — the marker-gated corpus re-fire). The interpreter namings are generic: test_walk.py:252 `[sys.executable, "-m", "venv", str(venv_dir)]` — the host interpreter at test time, no version request. CONSISTENT. (No other test file is named by any workflow, config, or doc in the tree: release.yml:55 runs tests/test_golden_battery.py; the walk/refire markers ride pyproject's pytest table.)
- **Makefile** (62 lines, whole): zero version literals; every uv invocation unpinned (:20 `uv run ruff check .`, :23 `uv run pyright`, :51 `uv build`, :52 `uv run pytest -m walk`, :54 `uv run pytest -m refire`, :56 `uv run python fixtures/run_gallery.py`, :59 `uv run python -m kepric_decomp.harness.probe`, :62 `uv run python -m kepric_decomp.harness.fires`) — CONSISTENT (no interpreter request anywhere).
- **.githooks/pre-commit** (94 lines, whole): zero version claims; :36 `python3 -c` — the host interpreter, no version request. CONSISTENT.
- **fixtures/** — manifest.json (572 lines, whole: the 30 rows' lane/preset/band/count/strategy/command metadata — zero version naming; the commands are generic `python -m kepric_decomp --file ... --lane ...`), README.md (69 lines, whole — zero claims), run_gallery.py (105 lines, whole — zero claims). The 30 corpus .txt texts are the corpus's DATA (hand-authored dispatch texts; the manifest their ruled spec) — no row's subject or metadata names a Python version. CONSISTENT.
- **CONTINUATION.md** (31 lines, whole) — zero claims. **LICENSE** (21 lines, whole — the MIT text) — zero claims. **opencode.json** (549 lines, whole — the seat-permission config) — zero Python-version claims (the model id "asi1/asi1-ultra-1m" throughout — not a Python version). **AGENTS.md** — the sweep's receipt: no Python-version support claim (the cycle-generated scaffold emission; also excluded from the sdist).
- **.gitignore** (232 lines, whole): :89 — `# .python-version` — the stock Python template's COMMENTED-OUT pyenv entry (the 'python-version' phrase's one wide-lens catch beyond the enumerated surfaces): the file is not ignored (commented) and is absent everywhere probed (§8). CONSISTENT (a stock-template comment, not a claim). Its uv section (:98-102) also leaves `# uv.lock` commented — uv.lock IS tracked (consistent with the Makefile's guard-plans law).
- **.opencode/** — the derived harness surfaces (cycle-generated from hikari, never hand-edited — the regen law; excluded from the sdist at pyproject:86): outside the package's naming surface; no version claim surfaced at the locate lane. Excluded from the lens per the dispatch's own enumeration (the package surface).

## §8 — the absences (first-hand raw-lane refusals: "the file is absent" — absence is data)

- .python-version — ABSENT at the root, src/, tests/, fixtures/ (probed first-hand); the sweep also probed scripts/ and .venv/ — ABSENT (its §3 receipt; scripts/ itself absent at this tree).
- uv.toml, tox.ini, noxfile.py, .tool-versions, mise.toml, .mise.toml — ALL ABSENT (probed first-hand; the ruling's "uv/tox/mise config" leg finds no surface to move).
- .github/workflows/publish.yml, .github/workflows/pypi-publish.yml — ABSENT: exactly TWO workflow files exist (ci.yml + release.yml, both read whole).
- docs/README.md — ABSENT (no docs/ directory; corroborated by the sweep §7 and the tree's own docs censuses).
- scripts/generation/clarity_scaffold.py — ABSENT at this tree (the generator lives at hikari, per the regen headers).

## §9 — the verdict (the named lags, or the none-found receipt)

1. **THE CONFIRMED LAG — pyproject.toml:33-42, the classifiers**: the list ends at :41 "Programming Language :: Python :: 3.13"; NO "Programming Language :: Python :: 3.14" — against the ruled matrix {3.12, 3.13, 3.14} (:21-26's comment) and the swept CI matrix (ci.yml:23). The known candidate lag (kensho's observation at the ci-floor readback) is CONFIRMED first-hand. This is the ONE lag the census found. The effort's own gate names the cured form, verbatim: "every Python-version naming surface verified consistent with the ruled floor >=3.12 and matrix {3.12, 3.13, 3.14} — zero lags (the classifiers {3.12, 3.13, 3.14})" (gate G-CONSISTENT-FLOOR, condition 1).
2. **No other lag — the receipt is explicit**: every other surface verified consistent (§1-§7) or absent (§8). The tree's complete 3.11 naming set: pyproject.toml:24 (the superseded-floor history), README.md:189 + CHANGELOG.md:10 (the retirement mentions — 3.11 named RETIRED), uv.lock:518-524 (tantivy's cp311-abi3 artifact tags) — none a support claim. The complete python-version input set: ci.yml:23's matrix alone. The complete requires-python set: pyproject.toml:27 + uv.lock:3, byte-identical at ">=3.12".
3. **The one derived mirror**: README.md:5's Python badge — PyPI-driven; it renders the published 0.3.0 classifier set (live at PyPI 2026-12-18) and completes at the next release's publish — the propagation "honestly named for the next release" (the route's own framing); no edit owed at README.md.

The metadata's end-to-end state: the floor declaration and its lock mirror stand swept and consistent; the CI matrix stands swept and consistent (the confirmation ask answered from the live bytes); the docs' claims stand at-floor and accurate; the classifiers are the single surface left to move — the gate's own cured form naming the target set {3.12, 3.13, 3.14}.

Provenance: tansa (discover), packet consistency/census, effort floor-consistency, question Q-floor-consistency; the reads at kaidoku raw/locate + junro query; the sweep's receipts cited at the ci-floor store (.plans/ideation/2026-12-19-kepric-decomp-ci-floor/reports/sweep/) as history, never rewritten. The tree is the truth; this census points at it. 2026-12-19.
