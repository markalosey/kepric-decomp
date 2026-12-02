<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — repack/isort

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T22:37:23Z |
| 2 | report | jikko | 2026-12-02T22:42:17Z |
## Reported by jikko — 2026-12-02T22:42:17Z

THE ISORT RETURN — the select edit landed; the read-back names two findings the dispatch's expectations did not survive

Seat: jikko (execute) · Packet: repack/isort · Dispatched by shinko 2026-12-02T22:37:23Z · Instruments: patch (the one mutation verb), read, grep, lint (check + typecheck), junro (this report); no git, no shell — as dispatched.

THE ACT — LANDED (pyproject.toml, one hunk, the patch's receipt clean — no findings):
- BEFORE (pyproject.toml:90-93, verbatim):
  # The default composition at the birth; the isort rule (I) joins at the release
  # sitting — the emission's generated patch.py carries an I001 today (cycle-
  # generated: never hand-edited, never suppressed; named for the regen).
  select = ["E4", "E7", "E9", "F"]
- AFTER (pyproject.toml:90-93, verbatim):
  # The isort return (FR-MEM-0001's closure): the I rule joined at the
  # release sitting — patch.py's import block sorted, I001-compliant (the
  # regen's receipt 3a); the family's isort bar live over the whole tree.
  select = ["E4", "E7", "E9", "F", "I"]
- The comment recomposed per the naming law — the first word names the act ("The isort return"); the deferral's comment retired with the state it named. FR-MEM-0001's closure is live on the disk: the I rule is in the select.

THE READ-BACK, LEG 1 — LINT (the wrapper's check op → make lint → `uv run ruff check .`, the I rule live over the whole tree): NOT the expected "All checks passed" — Found 1 error. Output verbatim:
  I001 [*] Import block is un-sorted or un-formatted
    --> tests/test_golden_battery.py:46:1
     |
  44 |   """
  45 |
  46 | / import dataclasses
  47 | | import hashlib
  48 | | import pathlib
  49 | |
  50 | | import pytest
  51 | |
  52 | | from kepric_decomp import DecompConfig, check_effort, run_decomp
     | |________________________________________________________________^
     |
  help: Organize imports

  Found 1 error.
  [*] 1 fixable with the `--fix` option.
  stderr: "Building kepric-decomp @ file:///Users/marklosey/projects/kepric/kepric-decomp / Built / Uninstalled 1 package in 1ms / Installed 1 package in 1ms / make: *** [lint] Error 1"

- patch.py: CLEAN — receipt 3a held (no I001 at .opencode/scripts/patch.py; the regen's cure real on the disk).
- The finding's surface, the disk's truth (tests/test_golden_battery.py:46-52, verbatim):
  import dataclasses
  import hashlib
  import pathlib

  import pytest

  from kepric_decomp import DecompConfig, check_effort, run_decomp
  Whole-file census (grep `^(import |from )`): exactly 5 imports, ALL in this head block — no import anywhere else in the 521-line file.
- Tree-wide census (grep, two queries): the battery is the ONLY file importing pytest and the ONLY file importing kepric_decomp — the tree's sole I001, and the sole surface where the two names' section question arises. Every other Python file (patch.py, the engine, the fixtures) is I-clean this run.
- The block is the authored three-section shape (stdlib / pytest / kepric_decomp — the seat composed it believing kepric_decomp first-party per src=["src"]). The structural candidate (HYPOTHESIS, not settled at this seat's instruments — no ruff --fix lane, no shell): ruff classifies pytest and kepric_decomp into ONE section this run, making the blank at :51 an illegal same-section split; the compliant shape merges :50 with :52 (import pytest, then the from-import — the intra-section straight-before-from shape ruff blessed at patch.py's stdlib block per receipt 3a). The dispatch's premise ("your own landed bytes compliant by construction") is falsified at the instrument: the battery's block — jikko's own battery/author bytes — carries the tree's only I001.
- NOT FIXED — out of the dispatch's one-line scope, the same class as the Makefile's uvx form: priced at the read and named, never unilaterally rewritten. The file is hand-authored (jikko's battery/author artifact, the five-field docstring at :1-44), never cycle-generated — a one-line cure (the blank's removal at :51, hypothesis-named, ruff's own --fix the arbiter) lands at the coordinator's dispatch. The gate is RED under the live I rule until then.

THE READ-BACK, LEG 2 — TYPECHECK (the wrapper's typecheck op → make typecheck → `uvx pyright`): NOT the expected 0/0/0 — 8 errors, 0 warnings, 0 informations, all in tests/test_golden_battery.py, all pytest-class. Output verbatim:
  uvx pyright
  /Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:50:8 - error: Import "pytest" could not be resolved (reportMissingImports)
  /Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:281:5 - error: Type of parameter "monkeypatch" is unknown (reportUnknownParameterType)
  /Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:281:18 - error: Type of "MonkeyPatch" is unknown (reportUnknownMemberType)
  /Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:284:9 - error: Type of "delenv" is unknown (reportUnknownMemberType)
  /Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:287:9 - error: Type of "setenv" is unknown (reportUnknownMemberType)
  /Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:288:5 - error: Type of "setenv" is unknown (reportUnknownMemberType)
  /Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:289:5 - error: Type of "setenv" is unknown (reportUnknownMemberType)
  /Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:319:10 - error: Type of "raises" is unknown (reportUnknownMemberType)
  8 errors, 0 warnings, 0 informations
  stderr: make: *** [typecheck] Error 1
- The cascade: :50's reportMissingImports is the root; :281-319 are its children (monkeypatch/delenv/setenv/raises all unknown once pytest's types are absent). kepric_decomp itself resolves clean — no error at :52: the project import stands; the dev extra does not.
- Mechanism (HYPOTHESIS): the Makefile target's uvx form — pyright in an isolated ephemeral environment where the dev extra (pytest) is absent, so the import cannot resolve. The expected 0/0/0 is the runtime word's (uv run pyright, the [project] era's resolution — the hook's and the gate's cure); NOT reproducible at this seat's instruments (the wrapper's typecheck op composes make typecheck; no shell fires uv run pyright) — named as the dispatch's delivered word, never claimed as this seat's verified number.

THE MAKEFILE TARGET'S NAMED STATE: STILL THE UVX FORM. Makefile:17-18, verbatim:
  typecheck: ## pyright (via uvx — not a project dep at the birth; NO [project] table) over the [tool.pyright] include set
  	uvx pyright
- Priced at the read, named, NOT rewritten — the dispatch's own ruling (never unilaterally rewrite beyond the one-line scope). The [project] era's resolution (uv run pyright) is the hook's and the gate's cure; the standing surface carries the uvx cost (the 8-error cascade above) until a dispatched act composes it.

THE FINDINGS, one line each:
1. THE ACT — LANDED CLEAN: pyproject.toml:93's select now ["E4", "E7", "E9", "F", "I"]; the comment recomposed per the naming law; FR-MEM-0001's closure live on the disk.
2. LINT — NOT GREEN: 1 error, I001 at tests/test_golden_battery.py:46 (the tree's only I001; patch.py clean — receipt 3a held); NOT fixed — out of the one-line scope, the cure the coordinator's dispatch (the :51 blank's removal per the named hypothesis; ruff's --fix the arbiter); the gate red under the live bar until then.
3. TYPECHECK — NOT 0/0/0 AT THE WRAPPER: 8 errors, 0 warnings, 0 informations — the uvx form's pytest-unresolved cascade, the root at :50; the 0/0/0 is the runtime word's (uv run pyright), not this seat's verified number.
4. THE MAKEFILE TARGET — STILL UVX (Makefile:17-18), named verbatim, never rewritten.

WHAT WAS NOT DONE: no edit to tests/test_golden_battery.py (out of the one-line scope — the finding named, the cure the coordinator's); no Makefile rewrite (explicitly ruled out of scope); no ruff --fix, no shell, no git; no tests run (not dispatched); no suppression anywhere — the zero-findings discipline held, no noqa added to silence the I001.
