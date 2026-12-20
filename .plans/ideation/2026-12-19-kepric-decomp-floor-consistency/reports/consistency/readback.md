<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — consistency/readback

**Route:** floor-consistency (composed) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-20T01:33:08Z |
| 2 | report | kensho | 2026-12-20T01:37:56Z |
## Reported by kensho — 2026-12-20T01:37:56Z

THE FLOOR-CONSISTENCY READ-BACK — VERIFICATION (kensho, packet consistency/readback, effort floor-consistency, question Q-floor-consistency). Tree: /Users/marklosey/projects/kepric/kepric-decomp, 2026-12-19. Verification only — this seat judged and changed nothing; this report through the packet report lane is the only write.

UNDER TEST (packet consistency/apply, jikko, read-back green): pyproject.toml :42 "Programming Language :: Python :: 3.14", added after the 3.13 classifier — the classifiers now carry the full ruled matrix {3.12, 3.13, 3.14}; nothing else touched.

THE GATE'S OWN TEXT (route record, locator gate:G-CONSISTENT-FLOOR, read verbatim): condition 1 — "every Python-version naming surface verified consistent with the ruled floor >=3.12 and matrix {3.12, 3.13, 3.14} — zero lags (the classifiers {3.12, 3.13, 3.14})"; condition 2 — "the landing's tracked-ref comparison reports sync success on main"; type: deterministic-check. This read-back verifies condition 1 plus the file-validity and standing-bar asks; condition 2 is the landing's, outside this read-back.

BAR 1 — THE SUCCESSOR CONSISTENCY SWEEP: GREEN — ZERO LAGS. Every naming surface read verbatim (kaidoku raw, whole files):

§1 pyproject.toml (148 lines, 5826 bytes, EOL LF, read whole — one line beyond the census's 147, the applied line itself):
- :21-26 the ruled-matrix comment: "# The ruled package floor — the matrix {3.12-3.14}, re-baselined 2026-12-17 at the kiroku-migration window (the collaborator's ruling "move it up to 3.12": the family's harness plane — kepric-kiroku at >=3.12 — joined at this tree, the 3.11 split retired); the release's >=3.11 floor (the Q-release-repack ruling, amendment 55's broken-window cure) superseded at the owner's standing precedent."
- :27: requires-python = ">=3.12" — the ruled floor.
- :33-43 the classifiers: "Programming Language :: Python :: 3" (:38), ":: 3 :: Only" (:39), ":: 3.12" (:40), ":: 3.13" (:41), ":: 3.14" (:42) — the full ruled matrix present; no 3.11-or-lower, no strays; the applied line sits exactly after the 3.13 sibling.
- No other Python-version naming anywhere in the file (whole read over every table: build-system, project, urls, scripts, extras, hatch, pyright, ruff, pytest, uv index/sources).

§2 .github/workflows/ci.yml (52 lines, read whole):
- :2-3 the comment: "the matrix over the floor's pythons (3.12, 3.13, 3.14 — requires-python >=3.12's own range, re-baselined 2026-12-17, 3.13 the measured runtime)".
- :23 the matrix: python-version: ["3.12", "3.13", "3.14"] — the full ruled matrix.
- :40/:51 the ruff/pyright jobs' uv sync at "3.13" — pins inside the matrix, consistent.

§3 .github/workflows/release.yml (84 lines, read whole):
- :49 the 3.13 pin: uv venv --python "3.13" (the wheel-test job's fresh env) — within the matrix {3.12, 3.13, 3.14}, above the floor — consistent (a build pin, never a floor claim). No other version naming in the file.

§4 uv.lock (534 lines, EOL LF; :1-10 read):
- :3: requires-python = ">=3.12" — the mirror of pyproject's floor — consistent.

§5 README.md (204 lines, read whole):
- :5 the badge: [![Python](https://img.shields.io/pypi/pyversions/kepric-decomp.svg)] — the PyPI pyversions badge, served from the classifiers (now 3.12/3.13/3.14) — no hard-coded version claim, consistent and tracking the matrix.
- :17 the floor claim: "Public PyPI, Python 3.12 or newer, zero dependencies" — the 3.12 floor, consistent.
- :189 the retirement mention: "**Changed:** the Python floor re-baselined to 3.12 — the 3.11 support retired at the family's harness plane." — history, consistent.

§6 CHANGELOG.md (40 lines, read whole):
- :10 the retirement named: "**Changed:** the Python floor re-baselined to `>=3.12` — the 3.11 support retired at the family's harness plane." (the 0.3.0 entry, 2026-12-18) — history, consistent. No Unreleased section — the convention exclusion held.

§7 THE ABSENCES — ALL HOLD. Probed at the tree root via kaidoku raw; each probe refused verbatim "REFUSAL: the file is absent": .python-version, uv.toml, tox.ini, noxfile.py, .tool-versions, mise.toml, .mise.toml — seven refusals, seven absences. (No glob lane rides this pack; the probes cover the ruled candidate paths at their conventional root locations.)

§8 THE WIDE LENS (kaidoku locate over the content index: "requires-python", "python-version", "3.11", "Programming Language"): every live-tree hit falls inside the enumerated surfaces; all other hits ride .plans/ records (the record home, not the package surface). No unnamed naming surface; no lag. The mtimes corroborate the one-file story: pyproject.toml 1797730352 (fresh, the apply); ci.yml 1797728904, README 1797640592, uv.lock 1797562558, release.yml 1796264588 — all older, untouched by this apply.

BAR 2 — THE CHANGED FILE'S VALIDITY: GREEN. pyproject.toml parses clean — the classifiers list well-formed (quoted entries, trailing commas, 4-space indent, closing bracket at :43); the new :42 line "Programming Language :: Python :: 3.14", format-matched to its siblings :40/:41 in shape (indent, quoting, comma). The receipt: every standing run is uv-mediated (Makefile :19-20 "uv run ruff check ."; :22-23 "uv run pyright") and uv loads pyproject.toml at every invocation — all three ran green below.

BAR 3 — THE LOCAL STANDING BAR: GREEN — zero errors, zero warnings. Exactly what ran through the pack's fixed-argv lanes, and what each returned, verbatim:
1. make lint (Makefile lint target, uv run ruff check .): returned "uv run ruff check ." then "All checks passed!" — exit clean, zero findings.
2. make typecheck (Makefile typecheck target, uv run pyright): returned "uv run pyright" then "0 errors, 0 warnings, 0 informations" — zero errors, zero warnings.
3. The pytest battery (the test lane, all): returned "75 passed, 16 deselected in 0.13s" — 75 passed, 0 failed, 0 warnings (the 16 deselected are the marker-gated walk/refire tests, ruled-deselected by pyproject :132's addopts — the CI plain battery's own shape).

VERDICT: GREEN on all three bars — the applied consistency sweep stands: zero lags across every Python-version naming surface, the changed file valid and format-matched, the standing bar at zero errors and zero warnings. G-CONSISTENT-FLOOR's condition 1 verified; the read-back closes green and gates the landing (condition 2 — the landing's tracked-ref sync — rides the landing, outside this read-back).
