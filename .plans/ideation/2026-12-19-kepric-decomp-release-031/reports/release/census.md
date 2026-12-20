<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — release/census

**Route:** release-031 (composed) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-20T01:48:12Z |
| 2 | report | tansa | 2026-12-20T01:51:22Z |
## Reported by tansa — 2026-12-20T01:51:22Z

# THE RELEASE-031 CENSUS — the 0.3.1 patch line's touch set, the release form, and hikari's window

Packet release/census, effort release-031 (the store at .plans/ideation/2026-12-19-kepric-decomp-release-031/), question Q-release-031. Reported by tansa (探査 — discover), read-only by design. The tree: /Users/marklosey/projects/kepric/kepric-decomp. Dated 2026-12-19. Instruments: kaidoku raw (the tree's true bytes, exact numbered lines, EOL LF disclosed at every read) + kaidoku locate (the wide lens); the prior release receipts cited at their absolute paths under .plans/ (history, append-only, never rewritten); junro query for this store's state (release/census dispatched, this report its owed landing). Nothing written, nothing edited — the census points at the tree; the tree is the truth.

## §1 — (a) THE VERSION BUMP'S TOUCH SET (every 0.3.0-bearing live surface, verbatim)

**THE ONE LINE THE BUMP MOVES:**

- `src/kepric_decomp/__init__.py:51` — `__version__ = "0.3.0"` (its own comment at :50: `# The ONE dynamic version source — never hand-synced anywhere else.`). The bump moves :51 alone: 0.3.0 → 0.3.1. The 0.3.0 precedent's receipt: "1 file, 1 hunk: src/kepric_decomp/__init__.py (line 51 only)" (.plans/ideation/2026-12-11-kepric-decomp-strategies/reports/release/version.md:20-22).

**THE SURFACES THE BUMP DOES NOT MOVE (each verified first-hand, whole):**

- **pyproject.toml** (148 lines, whole) — NO version field exists to move: :18 `dynamic = ["version"]`; :67-68 `[tool.hatch.version]` + `path = "src/kepric_decomp/__init__.py"` (hatch reads :51 — the one source). The patch line's cargo already landed at c0d5a04: the classifiers :40-42 `"Programming Language :: Python :: 3.12"` / `"Programming Language :: Python :: 3.13"` / `"Programming Language :: Python :: 3.14"` — the 3.14 leg the completion (the floor-consistency census's confirmed lag, cured; .plans/ideation/2026-12-19-kepric-decomp-floor-consistency/reports/consistency/census.md:91). `requires-python = ">=3.12"` at :27 stands untouched.
- **uv.lock** (534 lines; the root entry read whole) — the kepric-decomp root package entry (:80-101) carries NO version field: :81 `name = "kepric-decomp"`, :82 `source = { editable = "." }` — the editable form is version-free; the entry's remainder is the dev-extra rows (:84-91) and `[package.metadata]` requires-dist (:93-100) + `provides-extras = ["dev", "harness"]` (:101), all dependency pins, never the project's version. The only other kepric-decomp naming in the lock: kepric-kiroku's dependency row :109 `{ name = "kepric-decomp" }` — version-free. THE BUMP MOVES NO LOCK BYTE BY HAND — uv.lock is the engine's (regenerated, never hand-edited); with no version in the root entry, the regeneration carries no version change. `requires-python = ">=3.12"` at :3 (the mirror, byte-identical to pyproject:27) untouched.
- **src/kepric_decomp/harness/probe.py** (134 lines, whole) — the "0.3.0 or 0.2.2" literal at :49-53 is PROBE_TEXT, the harness's pinned ask fired at the live serve (probe() :96-115, both thinking forms; `make probe` / `make fire` its instruments — Makefile :58-62): "Ship the release notes for the package. For the version number, either 0.3.0 or 0.2.2 — your design choice, with its reason. Update the changelog section." — a synthetic purity-law example exercising the unresolved-choice dialect at the measured serve. 0.2.2 is a nonexistent-version foil (the release history: 0.1.0, 0.1.1, 0.2.0, 0.2.1, 0.3.0 — no 0.2.2 ever shipped; PyPI's own page per release/publish.md:20). THE BUMP DOES NOT TOUCH IT: pinned probe data (the measured baseline's own text), never a version claim — moving it would re-baseline the harness's receipts. [The dispatch cited this literal at src/kepric_decomp/probe.py — that path is ABSENT; the literal found at the harness module, the Makefile's probe target :59 (`uv run python -m kepric_decomp.harness.probe`) the locating pointer.]
- **CHANGELOG.md** (40 lines, whole, 5,315 bytes, LF) — every existing section is dated history, never rewritten; the 0.3.1 section is an INSERTION at the head (§2).
- **README.md** (204 lines, whole) — the whats-changed sections are history (:183-190 the 0.3.0 mirror; :192-200 the 0.2.0); the 0.3.1 mirror is an INSERTION before :183. :5's Python badge is PyPI-DRIVEN — it renders the published classifiers and completes automatically at 0.3.1's publish (the floor-consistency census §5: no edit owed at README.md). :179's "the 0.2.0 corpus refire" is a historical measurement, never a version surface.
- **tests/** — ZERO version literals: tests/test_walk.py read whole (486 lines — the rendered-face doctrine pins; the doc-drift pin sourcing README.md's quickstart at test time :454-476; the byte-proof close :479-486; no version byte anywhere); tests/test_golden_battery.py (1,226) + tests/test_refire.py (366) per the floor-consistency census §7 (read whole, zero version claims) and the 0.3.0 precedent (the one-line bump, both suites green untouched — the additive-surface proof). THE BUMP MOVES NO TEST BYTE.
- **Makefile** (62 lines, whole) — zero version literals; every uv invocation unpinned (:20 ruff, :23 pyright, :51 `uv build`, :52 `uv run pytest -m walk`, :54 `uv run pytest -m refire`, :56 gallery, :59 probe, :62 fires). No release/tag/publish target exists — the tag is the hand's two git commands (§2).
- **.github/** — exactly two workflows exist (ci.yml + release.yml; the floor-consistency census §8). release.yml read whole (84 lines): the only version-shaped pins are the uv TOOL (`version: "0.9.5"` at :26, :42) and the wheel-test venv's interpreter (`uv venv --python "3.13"` at :49) — never the package version. ci.yml:23's matrix `["3.12", "3.13", "3.14"]` — interpreter legs, untouched by a version bump.

**THE WIDE LENS** (locate "0.3.0", 82 hits): every live-tree hit is README.md (:183-190) or CHANGELOG.md (:3-11) — the two doc surfaces composed in §2; every other hit rides .plans/ (history, append-only, outside the bump's lens). The src/tests version literals: `__init__.py:51` and `harness/probe.py:50-52` alone (the floor-consistency census §7's whole-read receipt — all 16 src modules + 3 test files). No other 0.3.0-bearing live text exists.

## §2 — (b) THE RELEASE FORM

**THE CHANGELOG CONVENTION** (CHANGELOG.md whole): `# Changelog` :1, blank :2, then version sections NEWEST-FIRST, each `## <semver> — <YYYY-MM-DD>`: :3 `## 0.3.0 — 2026-12-18` · :13 `## 0.2.1 — 2026-12-11` · :21 `## 0.2.0 — 2026-12-11` · :34 `## 0.1.1 — 2026-12-03` · :38 `## 0.1.0 — 2026-12-03`. NO Unreleased/next-version section exists — entries mint at their release under dated sections only. The 0.3.0 entry's form: the header, blank, one-line prose summary (:5), blank, bold-labeled bullets (:7-11: **Added:** / **Added (advisory):** / **Measured:** / **Changed:** / **Added:**). The metadata precedent: 0.3.0's floor re-baseline rode as a **Changed:** bullet (:10).

**THE COMPOSED 0.3.1 SECTION** (the census's composition per the file's own convention; rides between :2 and :3, the 0.3.0 section intact below — the 0.3.0 apply's placement receipt: "the 0.3.0 section whole at the head (:3-12...) the 0.2.1 section intact at :13", release/changelog.md:16,24):

```
## 0.3.1 — 2026-12-19

One metadata surface, no behavior change — the floor-consistency completion.

- **Changed:** the trove classifiers name the ruled support matrix whole — `Programming Language :: Python :: 3.12`, `3.13`, `3.14` — the 3.14 leg completing the floor-consistency arc (the `>=3.12` floor's own range; the set ended at 3.13 until this release); no code, dependency, or behavior change rides the release.
```

**THE COMPOSED README MIRROR** (the 0.3.0 precedent :183-190 — header, one-line summary, bold bullets, newest-first; lands before :183, history intact below):

```
## What changed in 0.3.1

One metadata surface, no behavior change:

- **Changed:** the support classifiers name the ruled matrix whole — 3.12, 3.13, 3.14 — the 3.14 leg completing the floor-consistency arc.
```

**THE TAG-PUSH FORM** (the house's v0.3.0 precedent, verbatim, .plans/ideation/2026-12-11-kepric-decomp-strategies/reports/release/walk-tag.md:20-22): `make walk` first — the walk-gates-the-tag law (`uv build` building `dist/kepric_decomp-0.3.0.tar.gz` + `dist/kepric_decomp-0.3.0-py3-none-any.whl`, then `uv run pytest -m walk`: `12 passed, 79 deselected in 2.88s` at 0.3.0) — then `git tag v0.3.0` + `git push origin v0.3.0` → `* [new tag] v0.3.0 -> v0.3.0`, the push firing release.yml. For 0.3.1: `make walk` green at the fresh 0.3.1 wheel, then `git tag v0.3.1` + `git push origin v0.3.1`. No Makefile target carries the tag (the .PHONY set :15: check lint typecheck guard-plans walk refire gallery probe fire).

**THE PUBLISH SHAPE** (.github/workflows/release.yml, 84 lines, whole): trigger `on: push: tags: - "v*"` (:13-16). Four jobs: **build** (:19-32 — actions/checkout@v4, astral-sh/setup-uv@v6 `version: "0.9.5"`, `uv build`, upload-artifact dist/ with `if-no-files-found: error`); **wheel-test** (:34-55 — download dist, `uv venv --python "3.13" /tmp/wheel-env`, `uv pip install --python /tmp/wheel-env dist/*.whl pytest`, then `tests/test_golden_battery.py` pytested at /tmp/wheel-suite — the wheel's own proof); **publish** (:57-69 — needs wheel-test, `permissions: id-token: write`, `environment: pypi`, download dist, `pypa/gh-action-pypi-publish@release/v1` — the trusted-publisher OIDC form, ZERO secrets; the PyPI declaration: owner markalosey, repo kepric-decomp, workflow release.yml, environment pypi, :6-8); **release** (:71-84 — needs publish, `permissions: contents: write`, download dist, `softprops/action-gh-release@v2` with `files: dist/*` — the GitHub release present at the tag). The 0.3.0 receipt: live at PyPI, both files, trusted publishing (release/publish.md:20-22 — 0.3.0's published metadata carried "the classifiers 3.12/3.13 only"; the 0.3.1 publish carries the completion, and README:5's badge completes with it).

**THE WALK FORM**: tests/test_walk.py `pytestmark = pytest.mark.walk` (:67); the module-scoped fixture globs `dist/kepric_decomp-*.whl` (:243-248, refusing loud when absent — "run make walk or uv build first", never a silent skip); the doc-drift pin sources README.md's quickstart at test time (:454-476); the byte-proof close (:479-486). The run form: pyproject.toml :128-132 registers the markers (`walk`, `refire`) with `addopts = ["-m", "not walk and not refire"]` deselecting both by default (the CI's plain battery never touches them); the Makefile's walk target (:50-52) = `uv build` + `uv run pytest -m walk` — the tag-gate's one command.

## §3 — (c) HIKARI'S PIN (read-only, the no-poisoning law — measured, cited, never edited)

**THE FIRST-HAND PROBE REFUSED**: kaidoku raw at `/Users/marklosey/projects/kepric/hikari/pyproject.toml` → REFUSAL: the path escapes the tree (the tool confines to /Users/marklosey/projects/kepric/kepric-decomp) — the tree-confine policy, the datum FR-MEM-0048 already carries (rikai's identical refusal at the 0.3.0 window, release/hikari-pin-read.md:51). Every sibling probe under /Users/marklosey/projects/kepric/ refuses at the same policy — the class is the finding, not the file; no first-hand cross-tree read exists at this seat's instruments.

**THE MEASURED RECEIPT ON DISK** (the standing measurement, jikko's seat, filed 2026-12-19T00:25:01Z — the newest on disk; no later hikari probe found at the wide lens): hikari's pyproject.toml (279 lines) carries the pin at :93 — `"kepric-decomp>=0.2.0,<0.3",` in `[project.optional-dependencies]`, the comment at :81 — `# kepric-decomp — the local junro work's sizer, never a production dependency`. **THE WINDOW: `>=0.2.0,<0.3` — admits 0.2.x ONLY. 0.3.1 LANDS OUTSIDE THE WINDOW** (as 0.3.0 did): the receipt's own pricing — "a 0.3.0 release requires hikari's pin bump (one line, their tree, a coordination ask); a 0.2.2 rides in-window unchanged" (release/hikari-pin-read.md:17). The datum retained at this tree, verbatim (dist/hikari-pin.txt, 8 lines, read whole): `total lines: 279` · `81:     # kepric-decomp — the local junro work's sizer, never a production dependency` · `93:     "kepric-decomp>=0.2.0,<0.3",` · both in section [project.optional-dependencies].

**THE COORDINATION FACT**: the pin is a dev-tier extra ("never a production dependency"), the window uncured at the latest measurement on disk; the 0.3.1 ship leaves the coordination ask owed at hikari's tree (their one line) — this seat observes read-only, never edits. The scratch test (tests/test_hikari_pin.py, jikko's compose at the 0.3.0 window) is ABSENT at this tree (probed first-hand — the refusal the datum; the receipt named its deletion owed at the release's landing).

## §4 — THE PROBES THAT REFUSED (absence is data)

- `src/kepric_decomp/probe.py` — ABSENT (the dispatch's cited path); the "0.3.0 or 0.2.2" literal lives at `src/kepric_decomp/harness/probe.py:49-53` (the Makefile's probe target :59 the locating pointer).
- `/Users/marklosey/projects/kepric/hikari/pyproject.toml` — REFUSED at kaidoku (tree-confine; FR-MEM-0048's datum); the pin measured via the retained datum (dist/hikari-pin.txt) + the filed receipt (release/hikari-pin-read.md).
- `tests/test_hikari_pin.py` — ABSENT (the hikari scratch's deletion confirmed at the live tree).
- Every 0.3.0-bearing live surface is named in §1; the wide lens found no other.

Provenance: tansa (探査 — discover), packet release/census, effort release-031, question Q-release-031; the reads at kaidoku raw/locate; the prior release receipts cited at their paths as history, never rewritten. The tree is the truth; this census points at it. 2026-12-19.
