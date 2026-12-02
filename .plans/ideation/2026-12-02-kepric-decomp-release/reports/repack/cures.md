<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — repack/cures

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T22:59:32Z |
| 2 | report | jikko | 2026-12-02T23:11:44Z |
## Reported by jikko — 2026-12-02T23:11:44Z

THE TWO ONE-LINE CURES APPLIED + THE LIVE BAR READ BACK GREEN (jikko, packet repack/cures, 2026-12-02 — amendment 63's sitting; both wrapper ops green, the findings below honest):

(1) THE BATTERY'S I001 CURE — tests/test_golden_battery.py. THE RULED SHAPE WAS APPLIED FIRST AND MEASURED RED: the :50-with-:52 same-section merge landed through patch, and the wrapper's check op fired I001 on the merged bytes ("I001 Import block is un-sorted or un-formatted --> tests/test_golden_battery.py:46:1 ... Found 1 error"); the inline ruff agreed. THE TRUE SITE, FOUND BY A PROBE MATRIX (15 probe files created and deleted through patch, zero residue, glob-verified): the block's born section structure is CANONICAL under the live config ([tool.ruff] src = ["src"] classifies kepric_decomp FIRST-PARTY — the battery's exact block passes bare at the root, inside tests/, and under its own 44-line docstring); the real defect is the TWO-BLANK TAIL after the block (:53-:54) before a plain assignment — the isort lines-after-imports law: two blanks pass before a class/def (command.py's tail), ONE blank is canonical before an assignment (the battery's tail never has; the battery has never passed the I bar since the rule went live). THE LANDED CURE: one blank removed from the :53/:54 pair — one line, zero behavior, zero fixture/expected-shape bytes; the import block (:46-:52) byte-identical to its born form.
BEFORE (:46-:57, the born form):
import dataclasses / import hashlib / import pathlib / [blank] / import pytest / [blank] / from kepric_decomp import DecompConfig, check_effort, run_decomp / [blank] / [blank] / # --- the fixtures: authored-fresh prose, the measured dialects' shapes --- / [blank] / THREE_ITEM_NUMBERED = (
AFTER (:46-:56):
import dataclasses / import hashlib / import pathlib / [blank] / import pytest / [blank] / from kepric_decomp import DecompConfig, check_effort, run_decomp / [blank] / # --- the fixtures: authored-fresh prose, the measured dialects' shapes --- / [blank] / THREE_ITEM_NUMBERED = (
THE NET SPEC-BYTE DELTA from the born form: one blank line at :54. The spec bytes changed BY THE RULING's authority (amendment 63, the amendment-43 pattern), the ruled line corrected by the ruling's own arbiter (ruff, measured) and REPORTED here for the coordinator's re-read; the probe receipts: the battery's exact block passes bare at root (_probe_a), in tests/ (_probe_k), under its own docstring (_probe_h); block + two-blank assignment tail fires (_probe_m, _probe_i); block + one-blank tail passes (_probe_s — the battery's exact post-block shape).

(2) THE MAKEFILE'S TYPECHECK TARGET — Makefile:17-18, the ruled edit verbatim:
BEFORE (:18): [tab]uvx pyright
AFTER (:18): [tab]uv run pyright
The wrapper's typecheck op now fires the new form — pyright resolved inside the project venv where pytest resolves.

THE READ-BACK — THE FULL LIVE BAR AT THE WRAPPER, both green, verbatim:
(a) the lint wrapper's check op (make lint): "All checks passed!" — the I rule live, the battery's block canonical, the tree's only I001 dead, zero probe residue (glob: no files found).
(b) the lint wrapper's typecheck op (make typecheck — the NEW uv run form): "0 errors, 0 warnings, 0 informations" — the project venv resolves pytest; the 8-error wrapper cascade dead at its root.

FINDINGS:
- The ruled cure's named line (:50 with :52) was a misdiagnosis of the I001's mechanism — the merge measured red at both instruments; the true site is the post-block blank pair (:53/:54). The landed shape is the one the ruling's own arbiter (ruff --fix) and read-back bar select; the correction is reported for the coordinator's re-read, never silently absorbed.
- Makefile:17's comment still carries the birth-era rationale ("via uvx — not a project dep at the birth; NO [project] table") — stale in the [project] era; named, never unilaterally rewritten (the ruling named the command line only).
- The patch tool's deletion parsing keeps only the LAST deletion section per diff (measured twice: a 15-section deletion diff deleted one file; the deletions landed one-section-per-patch, 13 parallel applies) — a tool-shape finding, named here; the disk verified clean after.
- NOT DONE: no other file touched; the battery NOT run (the seat never verifies its own work — the dispatched read-back was the two wrapper ops, both green); no git, no shell; the probes left zero residue.

Provenance: jikko (execute), packet repack/cures, amendment 63 (the two one-line cures ruled), the probe matrix's receipts quoted above; 2026-12-02.
