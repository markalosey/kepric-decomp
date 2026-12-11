"""The kepric-decomp package — the zero-dependency decomposition gate.

Purpose:
    Expose the public seam the battery pins: DecompConfig (the plain
    and cued presets, a frozen dataclass), run_decomp (the density
    verdict), and check_effort (the store-aware check) — one verdict
    shape at both entry points, the four consumed fields (expected /
    found / next_action / exit_code) plus the lane field (task |
    prompt) and the advisory report (the choice-language density).

Refuses when:
    Nothing here refuses — this module binds the seam; the refusing
    verbs live in judge (the density verdict) and check (the store
    contract), each doctrine-shaped, never SystemExit(prose).

Re-run:
    import kepric_decomp — deterministic, pure, env-proof (the config
    is the only source; no environment variable is ever read).

Touches:
    src/kepric_decomp/__init__.py alone; the seam's members
    imported from their owning modules.

Provenance:
    jikko (execute), packet engine/build, effort
    kepric-decomp-release, 2026-12-02 — authored TO
    tests/test_golden_battery.py, the seam exact.
    jikko (execute), packet publish/rendered-face,
    effort kepric-decomp-release, 2026-12-03 — the
    version bump 0.1.0 → 0.1.1 (amendment 83's
    release shape, the metadata cure's carrier).
    shinko (convenor), the signal-arc release, 2026-12-11 — the
    version bump 0.1.1 → 0.2.0 (the signal arc whole: the cluster
    dialect, the two lexicons, the purity veto, the advisory
    report — amendment 106's build, the four rulings' carrier).
    jikko (execute), packet warmup/release-version,
    effort kepric-decomp-strategies, 2026-12-11 — the
    version bump 0.2.0 → 0.2.1 (the fork-fields arc: the
    two int advisory fields offloaded_forks + resolved_forks,
    the cueless detection at both presets — Q-warmup-field's
    ruled ship, the warm-up leg's carrier).
"""

from .check import check_effort
from .configure import DecompConfig
from .judge import run_decomp

__all__ = ["DecompConfig", "check_effort", "run_decomp"]

# The ONE dynamic version source — never hand-synced anywhere else.
__version__ = "0.2.1"
