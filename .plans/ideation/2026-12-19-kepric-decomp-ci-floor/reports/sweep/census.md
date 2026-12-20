<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — sweep/census

**Route:** ci-floor (composed) | **Events:** 5 | **Reports:** 4

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-20T00:50:57Z |
| 2 | report | tansa | 2026-12-20T00:58:11Z |
| 3 | report | tansa | 2026-12-20T00:58:22Z |
| 4 | report | tansa | 2026-12-20T00:58:35Z |
| 5 | report | tansa | 2026-12-20T00:58:44Z |
## Reported by tansa — 2026-12-20T00:58:11Z

# THE CI-FLOOR CENSUS — every interpreter request, pin, resolution, and declaration in the kepric-decomp tree (PART 1/4)

Packet sweep/census, effort ci-floor (the store at .plans/ideation/2026-12-19-kepric-decomp-ci-floor/), question Q-ci-floor. Reported by tansa (探査 — discover), read-only by design. Dated 2026-12-19 (the ledger's UTC stamps read 2026-12-20). PARTS 2-4 continue this report (append-only pieces).

The context, from the store's own records: the CI on the pushed main (eb6d544, 2026-12-18) failed — uv resolved the job's requested interpreter to Python 3.11.14, incompatible with the project's requires-python >=3.12. The ruling at Q-ci-floor's record (actor shinko, ruled_at 2026-12-20), verbatim: "Python 3.11 is retired — no support restore, no declaration move. The project's declaration stands: requires-python >=3.12, correct and untouched. The cure is the propagation sweep: every CI-surface interpreter request (the workflows' python-version inputs and matrices, the version-pin files, the uv/tox/mise config, the classifiers' and docs' support claims) moves to the declared floor; the declaration never moves to the requests."

The marking convention (the dispatch's own): sub-floor = at/below 3.11 — must move; at-floor = >=3.12 — stands.

The instruments: kaidoku raw (the tree's true bytes, exact numbered lines, EOL disclosed) — every config/workflow/doc file read WHOLE; kaidoku locate (the content index) for the markdown sweep; junro query (question, packets) for the store's records; absence established by the raw lane's refusal (the honest absent). The tree: /Users/marklosey/projects/kepric/kepric-decomp.

The deliverable's divergence, named first (FR-MEM-0052): the dispatch names the evidence file at .plans/ideation/2026-12-19-kepric-decomp-ci-floor/.junro/evidence/Q-ci-floor/census.md, "created with your patch tool." This seat's mounted pack carries NO patch tool — the discovery seat is read-only by design (opencode.json's tansa row, the measured proof: "patch": "deny" at opencode.json:470, "write": "deny" at :482; the granted surface: kaidoku, junro packet report, friction, calculate, test, web). The census therefore rides THIS packet's report events (the append-only packet ledger) + the standing projection at <store>/reports/sweep/census.md — the family's standing workaround (FR-MEM-0016/FR-MEM-0039's class: "the seat's return is the artifact, the convenor persists it"), filed this turn as FR-MEM-0052 (open). The convenor's patch lane persists these bytes to the evidence home.

## §1 — THE WORKFLOWS (.github/workflows/) — the complete read

Exactly TWO workflow files exist, both read whole: ci.yml (52 lines, EOL LF) and release.yml (84 lines, EOL LF). Corroboration: the CI-landing report (release store, reports/public/ci-land.md:51, 2026-12-03) enumerated .github first-hand — "the .github enumeration ... carries exactly workflows/ci.yml + workflows/release.yml"; probes of publish.yml and pypi-publish.yml — ABSENT; no record at any store names a third workflow.

ci.yml — name: CI (ci.yml:8); triggers: push + pull_request to main (:10-14):

- ci.yml:2-3 (comment), verbatim: "# push and PR to main; the matrix over the floor's pythons (3.11, 3.12, 3.13 —" / "# requires-python >=3.11's own range, 3.13 the measured runtime) running the" — SUB-FLOOR CLAIM: a comment, not a request; it names 3.11 a floor python and asserts "requires-python >=3.11", stale against pyproject.toml:27's actual ">=3.12". The tree's only sub-floor text besides the matrix entry.
- ci.yml:23 (matrix), verbatim: `python-version: ["3.11", "3.12", "3.13"]` — the "3.11" entry: SUB-FLOOR — the one request that resolves 3.11 (must move). The "3.12" entry: at-floor. The "3.13" entry: at-floor.
- ci.yml:29 (battery job's sync), verbatim: `uv sync --extra dev --python ${{ matrix.python-version }}` — THE REQUESTING LINE, the matrix's consumer: sub-floor at the 3.11 leg, at-floor at the 3.12/3.13 legs.
- ci.yml:40 (ruff job), verbatim: `uv sync --extra dev --python "3.13"` — at-floor.
- ci.yml:51 (pyright job), verbatim: `uv sync --extra dev --python "3.13"` — at-floor.

No `actions/setup-python` anywhere in the tree. The `astral-sh/setup-uv@v6` invocations (ci.yml:26, :37, :48) pin the uv TOOL's version ("0.9.5" at :28, :39, :50) — never an interpreter. The `python-version` matrix key at ci.yml:23 is the ONLY python-version input in the whole tree.

release.yml — name: Release (release.yml:11); trigger: push of tags "v*" ONLY (:13-16) — never fires on a main push:

- release.yml:49 (wheel-test), verbatim: `uv venv --python "3.13" /tmp/wheel-env` — at-floor.
- release.yml:50, verbatim: `uv pip install --python /tmp/wheel-env dist/*.whl pytest` — a venv PATH (the env minted at 3.13 at :49), not a version request.
- release.yml:27 (build), verbatim: `uv build` — no interpreter request (resolves per requires-python).

No sub-floor anywhere in release.yml.

## §2 — THE FAILING JOB, NAMED WITH THE EVIDENCE

The CI workflow's `battery` job — "the golden battery — pytest (THE gate job)" (.github/workflows/ci.yml:17-30) — the matrix leg at python-version "3.11".

The chain, every link on disk: the pushed main (eb6d544, 2026-12-18) fires `on: push: branches: [main]` (ci.yml:10-12) → the battery job's matrix at ci.yml:23 carries "3.11" → the sync step at ci.yml:29 runs `uv sync --extra dev --python 3.11` → uv resolves the request to Python 3.11.14 → 3.11.14 is incompatible with the project's `requires-python = ">=3.12"` (pyproject.toml:27, mirrored at uv.lock:3) → the leg fails. `fail-fast: false` (ci.yml:21) lets the 3.12/3.13 legs run green, so the run's red is the battery (3.11) leg alone.

The exclusions, priced: release.yml fires only on tag pushes v* (release.yml:13-16) — not this run (and the v0.3.0 release chain went green: the strategies store's release/publish report, 0.3.0 live at PyPI, 2026-12-18); the ruff and pyright jobs pin "3.13" (ci.yml:40, :51) — green; no other workflow exists (§1). The tree's ONLY request that resolves 3.11 is ci.yml:23's "3.11" matrix entry, consumed at ci.yml:29.

[PART 2/4 continues: §3 .python-version, §4 pyproject, §5 uv.lock, §6 absent configs, §7 docs, §8 origin URL.]
## Reported by tansa — 2026-12-20T00:58:22Z

# THE CI-FLOOR CENSUS (PART 2/4 — continues the report; §3 through §8)

## §3 — .python-version — ABSENT EVERYWHERE (absence is data)

Raw-lane probes, each refused "the file is absent": .python-version (repo root) — ABSENT · src/.python-version — ABSENT · tests/.python-version — ABSENT · fixtures/.python-version — ABSENT · scripts/.python-version — ABSENT · .venv/.python-version — ABSENT.

No version-pin file anywhere probed: uv's resolution carries no .python-version input; the CI's interpreter requests are the workflow --python flags alone (§1).

## §4 — pyproject.toml (read whole: 147 lines, 5780 bytes, EOL LF)

- :27 — `requires-python = ">=3.12"` — THE DECLARATION — at-floor; per the ruling it stands untouched ("the declaration never moves to the requests").
- :21-26 (comment, verbatim): "# The ruled package floor — the matrix {3.12-3.14}, re-baselined 2026-12-17 at / # the kiroku-migration window (the collaborator's ruling \"move it up to 3.12\": / # the family's harness plane — kepric-kiroku at >=3.12 — joined at this tree, / # the 3.11 split retired); the release's >=3.11 floor (the Q-release-repack / # ruling, amendment 55's broken-window cure) superseded at the owner's / # standing precedent." — the tree's own record of the ruled matrix {3.12-3.14} (reported as found; the ci.yml matrix ["3.11","3.12","3.13"] is stale against it — no 3.14 leg — named here as evidence for the sweep's composer, never a decision at this seat).
- The classifiers (:33-42), verbatim: :34 "Development Status :: 4 - Beta" · :35 "Environment :: Console" · :36 "Intended Audience :: Developers" · :37 "Operating System :: OS Independent" · :38 "Programming Language :: Python :: 3" · :39 "Programming Language :: Python :: 3 :: Only" · :40 "Programming Language :: Python :: 3.12" (at-floor) · :41 "Programming Language :: Python :: 3.13" (at-floor). No 3.11 classifier (retired); no 3.14 classifier.
- :44 `dependencies = []` — no markers. :59 `dev = ["pytest", "pyright", "kepric-calculate>=0.2.0,<0.3", "ruff", "kepric-kiroku[knowledge]>=0.2.0,<0.3"]` — NO Python-version markers (the bounds are package versions, not interpreters). :64 `harness = []` — a marker extra, zero third-party.
- [tool.uv] (:133-147): NO interpreter pin or preference — no `requires`, no `python-preference`, no `python-downloads`. What exists: `[[tool.uv.index]]` name="kepric", url="https://gitea.kepric.io/api/packages/mlosey/pypi/simple/", publish-url="https://gitea.kepric.io/api/packages/mlosey/pypi", default=false, explicit=true (:138-142) and `[tool.uv.sources]` `kepric-kiroku = { index = "kepric" }` (:147) — registry routing, never an interpreter request.

## §5 — uv.lock (read whole: 534 lines, EOL LF)

- :3 — `requires-python = ">=3.12"` — the lock's own declaration — at-floor (mirrors pyproject.toml:27).
- The only Python-version-tied marker in the lock: :372 `{ name = "typing-extensions", marker = "python_full_version < '3.13'" }` (referencing's conditional dependency) — a resolution marker INSIDE the >=3.12 envelope (installs typing-extensions only below 3.13), never a sub-floor request. (uv.lock:290's `sys_platform == 'win32'` is a platform marker, not a Python version.)
- Wheel tags — tantivy's cp311-abi3 (:518-524), markupsafe's cp312-cp315 (:129-233), rpds-py's cp312+ (:385-484), pyyaml's cp312-cp315 (:307-362) — are artifact compatibility tags of resolved wheels, never interpreter requests; checked, none requests an interpreter.

## §6 — THE OTHER CONFIG SURFACES — ALL ABSENT (absence is data)

Raw-lane probes, each refused "the file is absent": uv.toml — ABSENT (the [tool.uv] blocks live in pyproject.toml, §4) · tox.ini — ABSENT · noxfile.py — ABSENT · .tool-versions — ABSENT · mise.toml — ABSENT · .mise.toml — ABSENT.

The ruling's "uv/tox/mise config" leg finds NO surface to move: the tree's interpreter requests live in the workflows alone.

## §7 — README.md, CHANGELOG.md, AND THE DOCS SURFACES (each read whole)

No docs/ directory exists (probe: docs/README.md absent; the tree's own docs censuses — release store reports/docs-census.md, strategies store reports/warmup/release-docs.md — grade the docs surfaces as README.md, CHANGELOG.md, pyproject [project], __init__.py docstring, AGENTS.md, fixtures/manifest.json: no docs/ named).

- README.md:5 — the badge row: CI badge `[![CI](https://github.com/markalosey/kepric-decomp/actions/workflows/ci.yml/badge.svg)](https://github.com/markalosey/kepric-decomp/actions/workflows/ci.yml)` (names ci.yml — the failing workflow); Python badge `[![Python](https://img.shields.io/pypi/pyversions/kepric-decomp.svg)](https://pypi.org/project/kepric-decomp/)` — PyPI-driven (serves the classifiers, §4) — at-floor by construction.
- README.md:17 — "Public PyPI, Python 3.12 or newer, **zero dependencies** — the package's dependency list is empty, and the whole engine is Python's standard library. Nothing to resolve, nothing to drift." — at-floor claim; no 3.11 mention.
- README.md:189 — "- **Changed:** the Python floor re-baselined to 3.12 — the 3.11 support retired at the family's harness plane." — at-floor; the README's ONE 3.11 mention, and it names 3.11 RETIRED (no support claim).
- README.md:204 — "MIT — see [LICENSE](LICENSE). The repository lives at https://github.com/markalosey/kepric-decomp." (the origin URL, §8).
- CHANGELOG.md:10 (the 0.3.0 section, 2026-12-18) — "- **Changed:** the Python floor re-baselined to `>=3.12` — the 3.11 support retired at the family's harness plane." — at-floor; the same retired-3.11 naming.
- CONTINUATION.md (31 lines, read whole) — no Python-version claims.
- fixtures/README.md (69 lines, read whole) — no Python-version claims.
- src/kepric_decomp/__init__.py (51 lines, read whole, the provenance block) — no Python-version claims.
- AGENTS.md — the scaffold's cycle-generated emission (the standing laws + the ruled goal line); no Python-version support claim.
- Makefile (62 lines, read whole) — every uv invocation UNPINNED (:20 `uv run ruff check .`, :23 `uv run pyright`, :51 `uv build`, :52 `uv run pytest -m walk`, :54 `uv run pytest -m refire`, :56 `uv run python fixtures/run_gallery.py`, :59 `uv run python -m kepric_decomp.harness.probe`, :62 `uv run python -m kepric_decomp.harness.fires`) — no interpreter request anywhere; resolution rides the project's requires-python.
- .githooks/pre-commit (94 lines, read whole) — `uv run pyright $STAGED_PY` (:83) unpinned; the stamp check's `python3 -c` (:36) is the host interpreter, no version request. No interpreter pin.
- scripts/generation/clarity_scaffold.py — ABSENT at this tree (the generator lives at hikari, per the regen headers).

Docs verdict: NO sub-floor support claim anywhere in the tree's docs — every claim is at-floor, and the tree's two 3.11 mentions (README.md:189, CHANGELOG.md:10) name the retirement.

## §8 — THE ORIGIN URL (for the live-CI observation later)

- pyproject.toml:47 — `Homepage = "https://github.com/markalosey/kepric-decomp"`
- README.md:204 — "The repository lives at https://github.com/markalosey/kepric-decomp."
- The CI badge's deep path (README.md:5): https://github.com/markalosey/kepric-decomp/actions/workflows/ci.yml — the failing workflow's live runs.

[PART 3/4 continues: §9 the working-note convention.]
## Reported by tansa — 2026-12-20T00:58:35Z

# THE CI-FLOOR CENSUS (PART 3/4 — continues the report; §9)

## §9 — THE WORKING-NOTE CONVENTION (the previous stores' roots, .junro/ excluded)

Method note, honestly: this pack's read lanes are file-scoped (kaidoku path/raw; no directory-enumeration verb mounted at this seat) — the root listings below are reconstructions from the content index's paths (locate) + direct raw probes of candidate names; the probes' absences are data.

- Birth store root (.plans/ideation/2026-12-01-kepric-decomp-birth/): working-note.md EXISTS — "The working note — the kepric-decomp birth (the rulings spine)", 70 lines, born at harness/reconcile (shinko, 2026-12-02). The root also carries the stage directories — discover/, understand/, profile/, synthesize/, compose/ — and reports/ (.junro/ excluded here).
- Release store root (.plans/ideation/2026-12-02-kepric-decomp-release/): NO working-note file — working-note.md, rulings-spine.md, working-notes.md each probed ABSENT. The root carries reports/ only (.junro/ excluded).
- Strategies store root (.plans/ideation/2026-12-11-kepric-decomp-strategies/): NO working-note file — the same three probes ABSENT. The root carries reports/ only (.junro/ excluded).

The convention, measured: the rulings-spine/working-note file is birth-store-specific — one file, named `working-note.md`, titled "the rulings spine"; the later stores keep their memory in the store records + the reports projections. CONTINUATION.md:30 corroborates: "read the working note at the birth store first (the rulings spine)".

The most recent one (the only one): the birth store's working-note.md. Its shape: append-only — born sections (The effort / The five ruled questions / The emission / The gates / The LIST fold / The friction ledger / The laws that bind / The next acts) followed by DATED APPENDS at the tail, each headed "## THE <NAME> APPEND (shinko, 2026-12-02 — the finding; the append-only law's form — the lines above stand as born, never edited)". The most recent entries (:57-70): THE CORRECTION APPEND (:57), THE CLOSING APPEND (:62), THE CENSUS CORRECTION APPEND (:69).

The head ~30 lines, verbatim (working-note.md:1-30):

    # The working note — the kepric-decomp birth (the rulings spine)

    Born at harness/reconcile (shinko, 2026-12-02). The effort's memory, append-only: this note grows; corrections are appends, never edits. The store's records are the truth; this note points at them.

    ## The effort
    - The store: this directory (.plans/ideation/2026-12-01-kepric-decomp-birth) — the tree: /Users/marklosey/projects/kepric/kepric-decomp, branch main.
    - The birth: the decomposition gate's public home, rewritten from scratch at the new tree (zero bytes carried from the old package at kepric-clarity — READ-ONLY REFERENCE, never copied).
    - The input chain (the evaluate stage, five ungated legs): tansa's census → shindan's behavioral profile → rikai's mechanisms → togo's brief (synthesize/kepric-decomp-brief.md, §1-§9, §9's amendments governing) → hyoka's adversarial pass. G-EVALUATION closed at the checkpoint.

    ## The five ruled questions (the checkpoint, 2026-12-02 — the store's question records carry the resolutions verbatim)
    - Q-purpose — the goal line (the README's byte-verbatim constant): "To keep every dispatch one-sized: a zero-dependency decomposition gate that counts the work items a text bundles, refuses the fat ones doctrine-shaped — Expected, Found, Next-action, the measured count and the list dialects that produced it named as evidence — reads the effort record but never writes a byte of it, and returns the same output for the same inputs, every time."
    - Q-determinism — PURELY DETERMINISTIC: the LLM lane whole dies; the README's "Deterministic" claim UNCONDITIONAL; same inputs, same bytes, every time.
    - Q-scope — THE DEFAULTS WHOLE: the density gate (schema-compatible at the seam), the store-aware check (the three accept branches), the presets (env-proof; "meikai" renamed to a public word), the CLI. The deaths: the LLM lane, the [packet] extra + the attach glue, the tau arithmetic, the typo lexicon, the hardcoded 17-verb list, the banner chrome, the O(n^2) dedup, the solutions axis, from_env's twelve-var surface, the hand-synced version sources. The found-line law + the exit law adopted.
    - Q-arch — THE CALCULATE ARC WHOLE, THE CONVENOR FIRES: the derived-view harness (the adapter kepric-decomp-seats.yaml + the TargetSpec extension at hikari's clarity_scaffold.py), the emission tracked at this tree; the three gated units (foundations → harness → tool-grants); the collaborator's-hand era ends at the git instrument's first land; the release effort composes at its own store, never inside this route.
    - Q-inversion — THE AMENDED CHOREOGRAPHY: the public release gates the plan; hikari's row swap (the bounded pins >=0.1.0,<0.2; the index block + sources retired whole); tane's own act (named, never unilateral); ONE clarity-workspace sitting (meikai's re-source + the glue re-authored, never byte-copied); the bounded-pin discipline at every row. The release shape (Q6) adopted whole.

    ## The emission (the convenor's maiden voyage)
    - scaffold-emit target=kepric-decomp: 34 artifacts at this tree (opencode.json, AGENTS.md carrying the ruled goal line, the ten wrappers, the 13 seat prompts, the friction engine, the pre-commit hook). THE RECEIPT: scaffold-check PASS 34/34, byte-matches a fresh regen — recorded at the store's amendment records; kensho's harness/verify read it and enumerated the 34 first-hand: 34/34 present, zero missing.
    - The emission regenerates from hikari (uv run python scripts/generation/clarity_scaffold.py --target kepric-decomp, from hikari main's root); the cycle-generated surfaces (.opencode/, AGENTS.md, opencode.json, .githooks/) are never hand-edited — the fix is a re-run request, never an edit.

    ## The gates
    - G-EVALUATION — GREEN (the checkpoint, 2026-12-02): the five legs landed; the brief amended per the adversarial pass.
    - foundations-gate — GREEN (2026-12-02): kensho's conditions 1-4 (the pyproject parses; make lint/typecheck exit 0 certified; the guard pinned + its substance first-hand green; the friction home live) — the guard's runtime word delivered by the ruling party's sanctioned make check run (amendment 28, verbatim: guard-plans PASS — .plans/ is tracked-never-ignored; no broad generic .gitignore entry swallows a real path); hyoka's conditions 5-6 (the goal line byte-verbatim across all sources; the first land carried the store). The land: aef901ea (the git instrument's first land at this tree — the collaborator's-hand era's end).
    - harness-gate — IN FLIGHT (this increment): kensho's conditions 1-3 PASS (the receipt read from the record + the 34 enumerated first-hand; the wrapper set verified routed — the cross-project forms quoted at junro.ts:99 / git.ts:53; the LIST's state verified at both first-hand packs); conditions 4-5 (the working note born; the derived-view law held) — hyoka's assessment, then the close.
    - tool-grants-gate — PENDING: the eight single-ask probes at the seats' first dispatches (keisan one calculate op; tansa one census; rikai one mechanism read; togo one brief; shindan one state report; suisen one recommendation; hansei one retro; moho one blind walk at the born surface) + the final land (the era's closing anchor).

    ## The LIST fold (the session-start law — recorded at this increment)
    - shinko's pack verified first-hand (the session start): junro (query status/question/packets, dispatch, result, report, record-amendment, close-gate), git (drift, land), friction (find, write, triage) — the visible surface matches the pin's shinko row exactly; patch/question/task granted and exercised (question/task live this session; patch's exercise lands at the seats' edits); web granted, unexercised this birth.
    - kensho's pack verified first-hand (its own fold at harness/verify): 8 tools, exact match against both pins (opencode.json's row + the seat prompt's table); the granted-but-unexercised named honestly (calculate prices at keisan's probe; test is sourceless at the birth).
    - jikko's and hyoka's packs exercised live at their dispatches (jikko: patch, lint, friction — FR-MEM-0001/0002; hyoka: reads, friction — FR-MEM-0005); the remaining seats' probes ride tool-grants.

[PART 4/4 continues: §10 the one-table summary, §11 the read-back and provenance.]
## Reported by tansa — 2026-12-20T00:58:44Z

# THE CI-FLOOR CENSUS (PART 4/4 — the report's close; §10 and §11)

## §10 — THE CENSUS IN ONE TABLE (the sweep's whole input)

| # | Location | Current value (verbatim or state) | Marking |
|---|---|---|---|
| 1 | .github/workflows/ci.yml:23 | matrix `python-version: ["3.11", "3.12", "3.13"]` — the "3.11" entry | SUB-FLOOR (must move) |
| 2 | .github/workflows/ci.yml:29 | `uv sync --extra dev --python ${{ matrix.python-version }}` | the requesting line — sub-floor at the 3.11 leg |
| 3 | .github/workflows/ci.yml:2-3 | the header comment: "the floor's pythons (3.11, 3.12, 3.13" + "requires-python >=3.11's own range" | sub-floor CLAIM (stale comment) |
| 4 | .github/workflows/ci.yml:23 | the "3.12" and "3.13" matrix entries | at-floor |
| 5 | .github/workflows/ci.yml:40, :51 | `uv sync --extra dev --python "3.13"` (the ruff and pyright jobs) | at-floor |
| 6 | .github/workflows/release.yml:49 | `uv venv --python "3.13" /tmp/wheel-env` | at-floor |
| 7 | .python-version (root, src/, tests/, fixtures/, scripts/, .venv/) | — | ABSENT (all six probes) |
| 8 | pyproject.toml:27 | `requires-python = ">=3.12"` | at-floor — THE DECLARATION, stands |
| 9 | pyproject.toml:21-26 | the ruled-matrix comment {3.12-3.14}, the 3.11 split "retired" | at-floor (the tree's own record) |
| 10 | pyproject.toml:38-41 | classifiers: Python :: 3, :: 3 :: Only, :: 3.12, :: 3.13 | at-floor (no 3.11 classifier) |
| 11 | pyproject.toml:44/:59/:64 | dependencies=[], the dev extra, harness=[] | no Python-version markers |
| 12 | pyproject.toml:133-147 | [[tool.uv.index]] + [tool.uv.sources] | NO interpreter pin |
| 13 | uv.lock:3 | `requires-python = ">=3.12"` | at-floor |
| 14 | uv.lock:372 | `marker = "python_full_version < '3.13'"` (typing-extensions under referencing) | a resolution marker inside the floor — not a request |
| 15 | uv.toml / tox.ini / noxfile.py / .tool-versions / mise.toml / .mise.toml | — | ALL ABSENT |
| 16 | README.md:17 / :189 / :5 | "Python 3.12 or newer" / "the 3.11 support retired" / the badges | at-floor claims (no sub-floor claim) |
| 17 | CHANGELOG.md:10 | "the Python floor re-baselined to `>=3.12` — the 3.11 support retired" | at-floor claim |
| 18 | Makefile / .githooks/pre-commit | uv invocations unpinned | no interpreter request |
| 19 | docs/ | — | ABSENT (no directory) |
| 20 | scripts/generation/clarity_scaffold.py | — | ABSENT at this tree (the generator lives at hikari) |

The sub-floor set — the sweep's whole input: ci.yml:23's "3.11" matrix entry (consumed at ci.yml:29 — the failing leg), plus the stale sub-floor comment at ci.yml:2-3. Everything else in the tree stands at-floor, is absent, or carries no request.

## §11 — THE READ-BACK AND PROVENANCE

This census rides the sweep/census packet's report events (4 append-only pieces, this the last); the standing renderer projects the report chain to <store>/reports/sweep/census.md. The read-back (this seat's own instrument, the raw lane) confirms the projection's bytes; the packet ledger's report events are read through the junro query family (the governed .junro/ heart refuses the raw lane by name — junro records through the junro query family, the family's own law).

The dispatched evidence path — .junro/evidence/Q-ci-floor/census.md — cannot be born at this seat (no patch tool; FR-MEM-0052, open): the convenor's patch lane persists these bytes there, the family's standing workaround.

Provenance: tansa (discover), packet sweep/census, effort ci-floor, question Q-ci-floor; the reads at kaidoku raw/locate + junro query; the friction FR-MEM-0052 (the deliverable-lane divergence, filed this turn); 2026-12-19 (the ledger's UTC stamps read 2026-12-20). The tree is the truth; this census points at it.
