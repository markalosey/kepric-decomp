<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — publish/wheel-test-scope

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-03T02:22:33Z |
| 2 | report | jikko | 2026-12-03T02:23:33Z |
## Reported by jikko — 2026-12-03T02:23:33Z

# jikko report — packet publish/wheel-test-scope: THE WHEEL-TEST'S PYTEST STEP SCOPED TO THE BATTERY

ONE ask, one session, one dispatch. Amendment 81 read first-hand before the act (the store's route record, .junro/junro.json:655-657 — the scope drift priced from the chain's first live fire: build GREEN, wheel-test FAILED at the bare-tests walk, publish never fired, the gating held). ONE patch, one file, one hunk, one line, zero findings from the apply; the disk is the truth.

## 1 — THE STEP'S BEFORE/AFTER (.github/workflows/release.yml:55, the wheel-test job's pytest step)

- BEFORE: `cd /tmp/wheel-suite && /tmp/wheel-env/bin/pytest tests` — the bare `tests` walk: all 27 collected in the pyproject-less copy (no addopts there, the walk's deselect never fired), the walk's fixture found no dist/, eleven setup errors, the battery's 16 green beside them.
- AFTER: `cd /tmp/wheel-suite && /tmp/wheel-env/bin/pytest tests/test_golden_battery.py` — THE BATTERY ONLY, the file named explicitly; the job's composed purpose verbatim, now true at the invocation too (the step's own standing name :51 "pytest the battery against the installed wheel").
- THE FORM at the file's own style: the fresh-env pytest (`/tmp/wheel-env/bin/pytest`) kept — never `uv run` (no project at /tmp/wheel-suite to ride; the pyproject-less environment is the whole point).

## 2 — THE SCOPE'S REASONING (amendment 81's two lanes, the fix pins their separation)

- THE WALK = the tag-gate's LOCAL instrument (make walk at the tree where dist/ lives — pyproject.toml:111 `addopts = ["-m", "not walk"]` governs there, the marker registered :108-109); never the publish chain's leg.
- THE BATTERY = the chain's leg — the wheel's own proof, the golden battery against the installed wheel.
- The two lanes were conflated in the job's silent default (the bare `tests`); the explicit file scoping needs no pyproject's deselect in the pyproject-less environment — the walk test never collected there now.

## 3 — THE READ-BACK'S FINDINGS (this seat's own instruments)

- THE SCOPED STEP AT ITS LINE: release.yml:55 — grep confirms the battery's file named and the bare `pytest tests` gone from the wheel-test job (the job's only pytest invocation now carries tests/test_golden_battery.py).
- THE WHEEL-TEST'S OTHER STEPS BYTE-IDENTICAL: :39-50 (checkout, setup-uv pinned "0.9.5", download-artifact dist, the install step's uv venv + uv pip install) and :51-54 (the step's name, mkdir, cp -r tests) — the patch's one hunk changed exactly :55; the copy step stays whole (the battery rides tests/'s own conftest — the copy keeps it present; the amendment scopes the invocation, never the copy).
- THE STANDING JOBS BYTE-UNTOUCHED: build (:19-32), publish (:57-69), release (:71-84) — the patch's diff carried one file, one hunk, one line; the file still 84 lines, one line modified in place.
- THE CI'S ci.yml BYTE-UNTOUCHED: read whole (52 lines, the standing form) — :30 `uv run pytest`, the push/PR chain's plain run keeps the deselect at the tree, pyproject present there (its own environment); the file never in the patch's diff.
- RUFF CLEAN: `uv run ruff check .` — All checks passed!

## 4 — WHAT WAS NOT DONE (the honest ledger)

- NO re-tag fired — the tag's delete/re-fire is the collaborator's hand per amendment 81's choreography, never this seat's.
- No other file touched; no git, no shell; zero suppressions.
