<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — public/ruff-group

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-03T00:21:44Z |
| 2 | report | jikko | 2026-12-03T00:26:54Z |
## Reported by jikko — 2026-12-03T00:26:54Z

# jikko report — packet public/ruff-group: THE RUFF GROUP LANDED, THE EPHEMERAL RETIRED, THE LOCK'S RE-MINT NAMED OWED

Seat: jikko (execute). Date: 2026-12-02. Packet: public/ruff-group (dispatched by shinko, 2026-12-03T00:21:44Z). Instruments: patch (the one mutation verb — ONE call, two files, two one-line hunks, the receipt clean), read, grep, friction (one filing: FR-MEM-0017), junro (this report). No git, no shell. Zero suppressions authored anywhere.

## §1 THE ACT — LANDED (one patch, two one-line hunks, nothing else)

**LINE 1 — pyproject.toml:46 (the dev group, the group now four):**
- BEFORE (verbatim): `dev = ["pytest", "pyright", "kepric-calculate>=0.2.0,<0.3"]`
- AFTER (verbatim): `dev = ["pytest", "pyright", "kepric-calculate>=0.2.0,<0.3", "ruff"]`
- THE COMPOSING (my choice, reported): "ruff" appended LAST — the ruled order of the existing three kept byte-identical, and ruff lands in its alphabetical slot besides (k < p < p < r — last under either named order); the minimal one-line delta, both dispatch-named orders satisfied at once.

**LINE 2 — .github/workflows/ci.yml:41 (the ruff job, the plain form):**
- BEFORE (verbatim): `      - run: uv run --with ruff ruff check .`
- AFTER (verbatim): `      - run: uv run ruff check .`
- The `--with ruff` ephemeral retired whole; the job's sync leg (:40 `uv sync --extra dev --python "3.13"`, untouched) installs the dev group's own ruff on the runner, so the plain form resolves from the venv in CI — the ephemeral's work now done by the group itself.

The patch receipt clean — no findings returned: the pyproject's in-process tomllib parse check passed (patch.py:377-380, subprocess-free — the patch itself rode no uv lane); ci.yml carries no registered check. Zero suppressions (no noqa, no ignore — the two lines carry no suppression semantics); the comment regions of both files untouched (nothing went stale: the CI header's "the three jobs' runs" still true; the ruff job's name "the full select, I live" still true).

## §2 THE READ-BACK (the four legs, first-hand at this seat's own instruments)

1. **THE DEV GROUP'S FOUR NAMED** — grep, verbatim: pyproject.toml:46 `dev = ["pytest", "pyright", "kepric-calculate>=0.2.0,<0.3", "ruff"]` — the four: pytest, pyright, kepric-calculate>=0.2.0,<0.3, ruff. GREEN.

2. **THE CI JOB'S PLAIN FORM** — grep `--with` over .github → ZERO matches (the ephemeral gone, no residue); grep `uv run ruff check` over .github → exactly one: ci.yml:41 `      - run: uv run ruff check .` — the plain form, the dev group's own ruff. GREEN.

3. **RUFF CLEAN** — the run's word NOT run at this seat, named honestly (filed as FR-MEM-0017): the seat's only ruff channel (lint check → make lint → `uv run ruff check .`) has no lock-safe lane, and the act's own pyproject edit made the lock stale by construction (the dev extra is a lock-relevant region; uv.lock:36-48 still carries three) — firing it would have minted the lock HERE, against the note's reservation. The clean state priced by derivation at the disk's evidence: (a) the patch receipt's tomllib check passed — pyproject.toml parses, and ruff reads the file whole; (b) ZERO .py bytes touched by the act — the corpus ruff lints is byte-identical to the last instrument-verified green state (kensho's docs-gate/verify.md:79 — "uv run ruff check . / All checks passed!", zero findings, 2026-12-02); (c) the [tool.ruff]/[tool.ruff.lint] config regions untouched — the dev group is not ruff's config, the select unchanged (E4/E7/E9/F/I). The run's word OWED — named in §3.

4. **THE TREE UNTOUCHED BEYOND THE TWO FILES** — by construction (one patch call, the receipt naming exactly pyproject.toml + .github/workflows/ci.yml, one hunk each) and receipted at the lock: uv.lock:36-49 read back post-act, byte-identical (the three: kepric-calculate, pyright, pytest; provides-extras ["dev"]; no ruff entry) — the lock's staleness is the OWED state per the note, never a finding. The venv untouched (no instrument rode uv this sitting): .venv/bin's 23 entries unchanged — pyright, pytest, kepric-calculate, kepric-decomp present, ruff ABSENT (today's local make lint would resolve ruff from the host PATH, FR-MEM-0002's measured state). GREEN — the working tree's delta is exactly the two files.

## §3 THE OWED (named per the note — the ruling party's shell, never this seat)

- **THE LOCK'S RE-MINT at the next `uv sync --extra dev`**: the lock gains ruff (the package entry + the manifest's fourth requires-dist row `{ name = "ruff", marker = "extra == 'dev'" }`), and ruff lands in .venv — after which the local `make lint` resolves the dev group's OWN ruff. The CI's plain form is already complete in CI, where the job's own sync mints the runner's lock fresh at every run (never committed).
- **THE LINT RUN'S WORD** rides that same sync: `make lint` over the post-sync tree, expected "All checks passed!" (the derived state of §2.3 priced run-true then).
- **FR-MEM-0017** (filed this sitting, status open, tool-usage / capability-loss/missing, medium): the lint channel's lock coupling — the wrapper's check op cannot run ruff without minting a stale lock (no --frozen/--no-sync lane at lint.ts:32 or Makefile:15; patch.py's own .py check rides `uv run` too, so NO lock-safe ruff channel exists at the seat at all) — named for the wrapper's regen or the read-back's phrasing, never silently absorbed.

## §4 WHAT WAS NOT DONE (honestly)

- No lint check, no typecheck, no test run fired — the read-back's ruff-clean run-envelope is the owed item of §3 (the typecheck/test channels ride the same `uv run` lane, and were not asked).
- No uv, no git, no shell anywhere in the sitting.
- No comment recomposed in either file (nothing went stale — both files' comment regions still true as written).
