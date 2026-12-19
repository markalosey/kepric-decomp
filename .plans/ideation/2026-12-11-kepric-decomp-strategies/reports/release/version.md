<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — release/version

**Route:** strategies (done) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-19T00:37:03Z |
| 2 | report | jikko | 2026-12-19T00:40:18Z |
## Reported by jikko — 2026-12-19T00:40:18Z

# THE RELEASE VERSION — 0.3.0 AT THE ONE SOURCE (packet release/version, 2026-12-18)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the one line at :51 (0.3.0), nothing else touched, lint zero/zero — the hatch dynamic version source carrying the ruled release.]

THE RETURN VERBATIM:

**APPLY** — 1 file, 1 hunk: `src/kepric_decomp/__init__.py` (line 51 only).

**READ-BACK** — `src/kepric_decomp/__init__.py:51` → `__version__ = "0.3.0"` (file: 51 lines; the hunk touched nothing else).

**LINT** — `ruff check .`: all checks passed (zero findings, zero suppressions); `pyright`: 0 errors, 0 warnings, 0 informations.

No serve fired. Committed nothing — landing is the convenor's.
