<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — foundations/ground

**Route:** kepric-decomp-birth (executing) | **Events:** 3 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T03:58:54Z |
| 2 | result | shinko | 2026-12-02T04:21:53Z |
| 3 | report | shinko | 2026-12-02T04:22:02Z |
## Reported by shinko — 2026-12-02T04:22:02Z

THE COMPLETION REPORT — foundations/ground (packet foundations/ground, jikko, 2026-12-02; filed by shinko from jikko's session return, verbatim)

Artifacts touched (6 — every edit through one patch; the disk is the truth):

- pyproject.toml (born, 19 lines) — the birth pyproject: [tool.pyright] strict (typeCheckingMode = "strict") with the include set ["src", "tests"] (the future package surface — the family's measured src-layout form: the old package and hikari both src/); [tool.ruff] src = ["src"]; [tool.ruff.lint] select = ["E4", "E7", "E9", "F"]; ZERO suppressions (no ignore, no exclude keys anywhere); NO [project] table.
- Makefile (born, 43 lines) — the lint wrapper's targets: check (lint + guard-plans), lint (uv run ruff check .), typecheck (uvx pyright), and guard-plans — the .plans/ tracked-never-ignored guard as its own named target, pinned inside make check.
- README.md (rewritten, 23 lines) — leads with the RULED GOAL LINE, byte-verbatim at line 3; then the four priced sections (what it does, the refusal doctrine Expected/Found/Next-action, the determinism law unconditional, the check-never-writer contract). No claims beyond the brief's priced ones.
- CONTINUATION.md (born, 26 lines) — the handoff: the birth's state (ground in flight, the land next), the next acts in order (foundations/land → foundations-gate close, kensho 1-4 / hyoka 5-6 → harness → harness-gate → tool-grants + the eight probes and the final land → tool-grants-gate → THE BIRTH DONE), then the release at its own store (v0.1.0, pins >=0.1.0,<0.2) and the §7 inversion.
- .plans/state/friction-ledger.jsonl (born via patch as 0 bytes, then seeded by the friction tool) — the store's home, live with this act's two real filings; never a placeholder.
- LICENSE — standing, verified by read (MIT, "Copyright (c) 2026 Mark A Losey"); no act, per the dispatch.

The read-back's findings and their fixes (both fixed in the same turn, priced at the granted lint instrument):

1. Ruff's I rule fired I001 on the cycle-generated .opencode/scripts/patch.py:57-65 (exit 1) — a file my seat may never hand-edit and may never suppress. Fix: the select composes the default classes only; the isort rule joins at the release sitting (the pyproject's comment names the cause). Re-run: make lint → "All checks passed!" (exit 0).
2. uv run pyright failed to spawn (exit 2) — pyright is no project dependency at the [project]-less birth tree and not on the host PATH. Fix: the recipe composes uvx pyright (the ephemeral tool-run form). Re-run: make typecheck → "0 errors, 0 warnings, 0 informations" (exit 0) — the 0/0/0 bar's own summary string, clean by construction on the sourceless tree.

Remaining read-back verdicts: the goal line is byte-identical to the dispatch's GOAL-LINE block and to the emission's AGENTS.md:4 (both sources cross-checked token-by-token); the pyproject parses (the patch engine's own tomllib check passed silently); the guard names .plans/ explicitly in four named checks; CONTINUATION.md's ordering matches the store's composed route.

Real frictions filed (handles minted by the tool):

- FR-MEM-0001 — make lint over .opencode/scripts/patch.py (tool-usage / interface-cost): the emission's generated file fails the family's isort bar; the I rule deferred to the release sitting.
- FR-MEM-0002 — make typecheck at the birth tree (environment / capability-loss/missing): uv run pyright unresolvable at a [project]-less tree; the emission's pre-commit hook carries the same latent flaw until the release lands [project] — named for the convenor.

Left open (named, never silent):

- The guard (make check → guard-plans) is composed and read-back-verified but NOT run at my seat — git is closed-world denied here; its run rides kensho's gate. Its pass state holds by construction: the stock .gitignore ignores nothing of .plans/ (measured — the 223-line read; census finding 15), and no lib/-env/-venv/-parts/-var/-target/ dir exists at the tree (measured — the directory reads; the uv-created .venv is decided by the template's own .venv entry, outside the guard's named set).
- Two composition choices made conservatively where the spec named the leg but not its bytes (the calculate precedent unreadable at this seat — the permission surface denies all trees but this one and hikari, and hikari's paths denied): the src-layout include set, and the default-class ruff select. Both reported for the gate's eye.
- The ruff stderr warning "No requires-python value found in the workspace" rides every run — the honest state of the ruled no-[project] birth; the floor is the release sitting's act. Not suppressed, not a finding.
- No junro writes from this seat: the packet ledger's own convention (measured at packets.jsonl — every result event filed by shinko) is that members return and shinko records; this return is the artifact.

The legs stand: make lint and make typecheck exit 0 at the tree as it stands — kensho re-runs them at the foundations-gate as the second eyes.
