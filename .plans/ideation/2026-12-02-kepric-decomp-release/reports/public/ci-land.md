<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — public/ci-land

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T23:59:58Z |
| 2 | report | jikko | 2026-12-03T00:05:48Z |
## Reported by jikko — 2026-12-03T00:05:48Z

# jikko report — packet public/ci-land: THE CI LANDING + THE RELEASE WORKFLOW + THE ONE-BYTE CURE

Amendment 68's two rulings read first-hand before the act (the store's route record, .junro/junro.json:590-592 — the prompt-19 cure + the CI workflow's landing ruled together, the ci-write step riding the patch-granted hand). ONE patch, three files, three hunks, zero findings from the apply; the disk is the truth.

## 1 — THE THREE ARTIFACTS

- `.github/workflows/ci.yml` — BORN, 52 lines.
- `.github/workflows/release.yml` — BORN, 68 lines.
- `README.md` — ONE BYTE CURED at :143 (the prompt-19 quote's apostrophe).

## 2 — ci.yml's SHAPE (the CI per the calculate form)

- TRIGGER: push + pull_request, branches [main] (:10-14).
- THE GATE JOB `battery` (:17-30): the golden battery via `uv run pytest`; THE matrix over the floor's pythons ["3.11", "3.12", "3.13"] (:23) with fail-fast false — requires-python >=3.11's own range, 3.13 the measured runtime; the floor verified at the runtime, never assumed.
- `ruff` (:32-41): the full select with I live.
- `pyright` (:43-52): 0/0/0.
- THE UV FORM: actions/checkout@v4, astral-sh/setup-uv@v6 at the pinned version "0.9.5" (:28), `uv sync --extra dev` (:29, :40, :51), the three jobs' runs.

## 3 — release.yml's SHAPE (the publish shape, landed for the setup window)

- TRIGGER: push of the tag "v*" ONLY (:12-15) — never fires until the tag (the walk-gates-the-tag law).
- THE CHAIN: `build` (uv build — the wheel + the sdist; upload-artifact carries dist/) → `wheel-test` (needs build) → `publish` (needs wheel-test).
- `wheel-test` (:33-54): the built wheel installed into a fresh env (uv venv --python "3.13" /tmp/wheel-env + uv pip install dist/*.whl pytest), the battery pytested against it — the wheel's own proof.
- `publish` (:56-68): the trusted-publisher OIDC form — `permissions: id-token: write` (:60-61), `environment: pypi` (:62), pypa/gh-action-pypi-publish@release/v1, zero secrets.
- THE NAMES the collaborator's PyPI declaration carries, all present: owner markalosey, repo kepric-decomp (this tree's GitHub home), workflow release.yml (the filename itself), environment pypi (the job's own key) — carried at the header comment (:1-8) and the job.

## 4 — THE ONE-BYTE CURE, before/after

- BEFORE (README:143, the born deviation kensho's docs-gate finding 2 named): `the semicolon is prose's own join` — U+0027, the straight form.
- AFTER (README:143, the landed byte): `the semicolon is prose’s own join` — U+2019, the fixture's own typographic byte.
- THE LAW HELD: the README serves the fixture (fixtures/prompt-19-semicolon-shards.txt:5), never the reverse. Every other byte of the quoted sentence untouched.

## 5 — THE READ-BACK (fired at this seat's own instruments)

- THE TWO WORKFLOWS READ WHOLE — the composition's own parse: the structure valid, the keys named (name/on/jobs; uses/with/run/needs/permissions/environment/strategy/matrix/fail-fast), 2-space indentation, zero tabs, the version strings and "v*" quoted, the ${{ matrix }} expression well-formed. 52 + 68 lines, every line accounted.
- THE QUOTE BYTE-TRUE, the grep pair: the typographic pattern `prose’s own join` now matches README:143 AND the fixture:5 — the two returned lines IDENTICAL byte for byte; the straight pattern `prose's own join` matches NO README line anymore (its only remaining carriers are the store's own records — togo's composition and the verify report — never the README's bytes).
- RUFF CLEAN: the check instrument's own word — `uv run ruff check .` → "All checks passed!" (I live, the full select).
- THE TREE UNTOUCHED BEYOND THE THREE ARTIFACTS: the .github enumeration (the read tool — glob's dot-rooted false-empty named, FR-MEM-0006's known class) carries exactly workflows/ci.yml + workflows/release.yml; README.md's delta is the one line; the patch's own report: 3 files, 3 hunks, nothing else.

## 6 — THE COMPOSITION CHOICES, NAMED HONESTLY (the precedent walled, every choice priced)

1. THE PINNED VERSION "0.9.5" — the tree's own measured uv (.venv/pyvenv.cfg:3 `uv = 0.9.5`), the version that authored the lock and every runtime word this arc. The calculate precedent's own pin number is WALLED from this seat: the sibling tree sits outside the read wall (the external reads refused at the probe), and no record at this store carries the number. Conservative choice, reported.
2. THE RUFF JOB'S RUN: `uv run --with ruff ruff check .` — the dispatch's `uv run ruff check .` kept whole with `--with ruff` inserted. THE REASON, priced at the lock's own bytes: the dev extra carries pytest + pyright + kepric-calculate ONLY (uv.lock:38-47) — NO ruff; the local green rides the host's globally-installed ruff through uv run's PATH fall-through, a machine-local fact a fresh runner does not carry. Without the overlay the ruff job dies at command-not-found and the CI's first run cannot be green (the docs-gate's condition 4). No pyproject edit made — the tree-untouched law held; the dev-extra question is a ruling's, never this seat's unilateral call.
3. THE MATRIX RIDES THE BATTERY JOB (the brief's own form, kepric-decomp-brief.md:105 — "the matrix running the golden battery via pytest (THE gate job) + the ruff job + the pyright job (the static jobs)"); ruff + pyright single runs at the measured runtime 3.13 (`--python "3.13"` pinned for determinism).
4. THE SYNC CARRIES `--python` (the battery job's sync at ${{ matrix.python-version }}): uv's own interpreter selection would otherwise pick the runner's system python and the matrix would not verify the floor — the pin makes the matrix load-bearing.
5. THE WHEEL-SUITE'S MECHANICS: the battery copied to /tmp/wheel-suite OUTSIDE the repo — the pytest config's `pythonpath = ["src"]` (pyproject:100) would otherwise shadow the installed wheel with the source tree; the fresh venv's own pytest binary runs there, the wheel the only kepric_decomp on the path. The proof is the wheel's, not the tree's.
6. THE ARTIFACT STEPS (upload/download @v4): the chain's connective tissue — the dispatch names the jobs; the artifacts carry dist/ between them.
7. THE ACTION TAGS (checkout@v4, setup-uv@v6, artifacts@v4, gh-action-pypi-publish@release/v1 — the PyPI action's documented stable pin): composition choices, the precedent walled; named for the coordinator's eye.

## 7 — WHAT WAS NOT DONE (the honest state)

- NO git — the land is the collaborator's lane (the seat carries no git).
- NO push — the CI's first run on GitHub Actions is the docs-gate's condition 4, a later act riding the land; this sitting lands the bytes only.
- NO PyPI trusted-publisher declaration — the collaborator's; the workflow's names now serve it (the setup window's precondition met).
- NO tag — the walk-gates-the-tag law; release.yml never fires until the tag exists.
- NO gallery in the CI — the drift/re-fire lane is ruled release-scoped, never the CI gate.
- NO pyproject change — ruff's absence from the dev extra priced at §6(2), never unilaterally added.

Provenance: jikko (execute), packet public/ci-land, amendment 68's rulings (junro.json:590-592); 2026-12-02.
