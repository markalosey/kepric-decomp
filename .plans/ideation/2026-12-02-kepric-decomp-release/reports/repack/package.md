<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — repack/package

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T22:23:02Z |
| 2 | report | jikko | 2026-12-02T22:28:24Z |
## Reported by jikko — 2026-12-02T22:28:24Z

THE [PROJECT]-LESS ERA'S END — the packaging one-act's tree-side whole landed (jikko, packet repack/package, 2026-12-02; the ruled shape read first-hand before the act: Q-release-repack's resolution + the repack stage's purpose + amendment 55's broken-window ruling at the store's heart; ONE file touched — pyproject.toml, the hunk at lines 1-7 only, the tool region riding untouched).

§1 THE [project] TABLE — each field at its landed line (pyproject.toml):
- name = "kepric-decomp" :17
- dynamic = ["version"] :18 + [tool.hatch.version] path = "src/kepric_decomp/__init__.py" :48-49 — ONE dynamic source, __version__ = "0.1.0" at __init__.py:37 (already true, measured)
- requires-python = ">=3.11" :19 — the calculate precedent's floor, THE UV WARNING'S CURE (proven at the read-back: the fresh run's lane carried no warning)
- license = "MIT" :20 + license-files = ["LICENSE"] :21 — the PEP 639 expression form; NO License classifier (the classifier beside the expression is the deprecated class — the broken-window ruling held by construction)
- authors :22-24 — { name = "Mark A Losey" } (the LICENSE:3 holder, the GitHub home's owner; NAME-ONLY — no email evidence on disk, none invented: my conservative choice, reported)
- classifiers :25-35 — nine rows: Development Status 4 Beta (the fresh line), Environment Console, Intended Audience Developers, OS Independent, Py3 + Py3-Only + 3.11/3.12/3.13 (3.11 the ruled floor; 3.13 the measured runtime at .venv/pyvenv.cfg 3.13.9; 3.14/3.15 unmeasured, unwidened — my composition, reported)
- urls :39-40 — Homepage = the GitHub home (https://github.com/markalosey/kepric-decomp); ONE row, the dispatch's "urls = the GitHub home" verbatim — no Issues/Repository rows invented
- keywords :36 — ["decomposition", "dispatch", "gate", "density", "one-ask", "cli"] (composed from the goal line's own vocabulary — my composition, reported)
- dependencies = [] :37 — PRESENT AND EMPTY (the zero-dependency law as identity)
NO [project] field beyond the ruled set: the table carries exactly the nine ruled scalars (no description, no readme — the ruled shape's own absence, named); the [project.*] sub-tables are exactly three (urls, scripts, optional-dependencies). The cycle broken by construction: no [packet] extra, no clarity-core edge.

§2 THE ENTRY FORMS: [project.scripts] kepric-decomp = "kepric_decomp.command:main" :42-43 (main measured at command.py:91); the module form standing at __main__.py:23-26 — both forms ruled, both now declared.

§3 THE DEV GROUP: [project.optional-dependencies] dev = ["pytest", "pyright", "kepric-calculate>=0.2.0,<0.3"] :45-46 — the three riders' cure: pytest (the test runner — the 8 pytest-resolution type errors' cure), pyright (the hook's leg: uv run pyright resolving from this sitting), kepric-calculate (FR-MEM-0008's cure, the wrapper's local invocation; the sibling's bounded pin).

§4 THE BUILD SYSTEM: [build-system] requires = ["hatchling"] :13, build-backend = "hatchling.build" :14 — the calculate form.

§5 THE TARGETS (the exact hatch config lines, this seat's composing):
- wheel :51-52 — packages = ["src/kepric_decomp"]: the package + py.typed by construction (py.typed measured inside the package dir), NEVER tests, NEVER fixtures — the lean law.
- sdist include :55-65 — src, tests, fixtures + the standing files README.md, LICENSE, CONTINUATION.md, Makefile, pyproject.toml + uv.lock stays (the calculate precedent priced it; carried explicitly).
- sdist exclude :66-78 — .plans, .opencode, .github, opencode.json (THE CENSUS'S BUILD FINDING CLOSED at :70 — the harness's grants never ship; tansa's identity-census §4 named exactly this), .githooks, .venv, .ruff_cache, .pytest_cache, __pycache__, .env, .envrc.
- the include list is the primary gate (the grants out by construction); the exclude list the census's finding made explicit — both named, the read-back's grep satisfied.

§6 THE TOOL TABLES BYTE-IDENTICAL: [tool.pyright] :80-84 (include = ["src", "tests", "fixtures"] — already true), [tool.ruff] :86-87, [tool.ruff.lint] :89-93 (select unchanged — the isort edit NOT landed, per the dispatch: the I select edit RIDES THE REGEN'S RECEIPT, never this sitting), [tool.pytest.ini_options] :95-100. The hunk touched lines 1-7 only; the region diffed against the birth's lines 8-28 — identical, byte for byte.

§7 THE READ-BACK (the dispatch's own instruments, fired):
- the fresh ruff run: "uv run ruff check . → All checks passed!" — the pyproject parses (ruff reads the whole file), zero findings, NO uv warning in the lane (the requires-python window closed — amendment 55's cure proven at the run's own output).
- the grep leg: every ruled field at its line (§1-§5); opencode.json in the excludes :70.
- UV'S OWN LANE (the run's side effect — the disk's truth, named): uv.lock re-minted by the run's inexact sync — requires-python ">=3.11" :3 (the old assumed ">=3.13" lowered to the ruled floor), the project locked editable at 0.1.0 :32-34 (hatchling built the metadata clean — the table validated at the build tier), provides-extras = ["dev"] :49, requires-dist's bounded kepric-calculate ">=0.2.0,<0.3" :45 RESOLVED FROM PUBLIC PYPI (kepric-calculate 0.2.0, registry https://pypi.org/simple :26 — the sibling's public publish confirmed in the lock's own bytes). The venv: the editable install landed (kepric_decomp-0.1.0.dist-info + _editable_impl_kepric_decomp.pth at site-packages) — the entry point's target live at the venv tier; the dev extras locked but NOT installed (uv's default sync carries the base only: dependencies = []) — the extras' installation is the gate's riders-verify leg (uv sync --extra dev / uv run --extra dev at the verify), never this seat's own verification.

§8 WHAT WAS NOT DONE (honest):
- the isort select edit — NOT landed (rides the regen's receipt; the follow-up sitting after hikari's root regen, per the dispatch's own ruling).
- the hook's invocation fix + ONE-act wiring (FR-MEM-0002+0005) and the check-op widening (FR-MEM-0004) — NOT this dispatch's bytes: the dispatch's tree-side shape is the pyproject whole; those riders are the one-act's other named legs at their own sittings.
- no build fired (the build rides the CI's release chain, never a seat's shell); no git, no shell; the battery and typecheck NOT run at this seat (the seat never verifies its own work — kensho's riders-verify owns the 0/0/0 at the repack-gate).
- GAPS NAMED: (a) the pytest table's comment :96-99 ("legal at the [project]-less tree … NO [project] table is born here") now reads stale against the landed table — kept byte-identical per the dispatch's ruling; its cure rides the isort follow-up sitting's region (or a ruled comment edit), named never silently absorbed. (b) authors name-only, the classifiers' minor set, the keywords — this seat's compositions, reported here for the fold.

THE [PROJECT]-LESS ERA'S END, STATED: the birth's ruling ("NO [project] table by ruling: the packaging fields are the release effort's act") is answered at its own ruled act — the release effort's table has landed; the tree is a package (editable at 0.1.0, one dynamic source, floored >=3.11, zero-dependency by identity, both entry forms, the wheel lean, the sdist corpus-carrying with the grants never shipping). The one-act's remaining legs (the riders' closures, the 0/0/0 verify) stand at the repack-gate's own sittings.
