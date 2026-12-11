<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — warmup/release-version

**Route:** strategies (validated) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-11T20:00:14Z |
| 2 | report | jikko | 2026-12-11T20:01:05Z |
## Reported by jikko — 2026-12-11T20:01:05Z

# JIKKO'S BUMP — the 0.2.1 version at the one source (packet warmup/release-version, 2026-12-11)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the applied line against the dispatch's composition (the literal's value alone, the form untouched); the one-source proof's sweep hits named honestly (the docstring's historical provenance block at :33 — the 0.1.1→0.2.0 record, a docs-census surface now owed its 0.2.1 line by the block's own convention; the dev-dependency pin at pyproject :48 — a different package, out of scope); the wheel not built (the walk's gated instrument); the docs surfaces untouched (togo's riders, the next dispatch).]

**THE BUMP — applied and verified.**

- **The applied line** (:45): `__version__ = "0.2.0"` → `__version__ = "0.2.1"` — single-section, one hunk, clean apply, no matcher refusal. Every other byte of `__init__.py` stands; post-apply read confirms the line's form untouched (assignment, quotes, trailing bytes intact).
- **The rode-along**: 0 findings — ruff `All checks passed!`; pyright `0 errors, 0 warnings, 0 informations`.
- **The one-source proof**: the pointer stands at pyproject.toml :50-51 (`path = "src/kepric_decomp/__init__.py"`, untouched — no second source edited). The sweep for `0.2.0` over `src/` and pyproject.toml returned two hits, named honestly:
  - `__init__.py:33` — the docstring's provenance block recording the *prior* bump (0.1.1 → 0.2.0, the signal arc) — historical text, not a version literal; the dispatch's "every other byte stands" scope leaves it untouched.
  - `pyproject.toml:48` — `kepric-calculate>=0.2.0,<0.3` — the *dev-dependency pin on a different package*, not this package's version source.
- **Catches**: none. The wheel was not built (out of scope, the walk's gated instrument), the docs surfaces not touched (togo's riders), the lock file and installed surfaces left alone per the dispatch.
