<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — install-state

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-21T13:33:50Z |
| 2 | report | tansa | 2026-12-21T13:48:01Z |
## Reported by tansa — 2026-12-21T13:48:01Z

The dogfooding chain verified at the bytes — the full read rides the ledger (reports/install-state.md); the chain in brief:

THE RESOLUTION CHAIN: uv run → this tree's .venv (CPython 3.13.9, uv 0.9.5) → kepric_kiroku 0.2.9 (a materialized wheel from the kepric Gitea registry, the pin >=0.2.0,<0.3) → kiroku's kepric-decomp dependency resolved as THE SOURCE-TREE EDITABLE (uv.lock: editable "."; the dist-info's direct_url.json: file:///Users/marklosey/projects/kepric/kepric-decomp, editable:true; the .pth → src/) → import kepric_decomp resolves the CURRENT SOURCE (0.3.1). No materialized copy; one dist-info per family package; no stale installs.

THE VERDICT: DOGFOODING YES at the bytes — every uv run from this tree (every [sizing] line, every pytest) runs the current source through the editable pointer; EDITABLE it IS, the right shape — nothing to upgrade here (the source IS the installed). TWO WRINKLES: the dist-info lags (0.3.0 metadata vs the 0.3.1 source — cosmetic, the .pth wins, a uv sync refreshes the label); kiroku's declared range is stale (kepric-decomp>=0.2.0,<0.3 no longer covers the 0.3.x line — does not bite in this workspace, the cure kiroku's own next release, hikari-side hygiene). Hikari's own env: unreadable from here; the birth's ruled design (hikari consumes the published release); the hand check: uv pip show kepric-decomp kepric-kiroku in the hikari tree.

THE CLI SURFACE (the thin wrapper, already built): __main__.py + command.py — the text positional, --file, --store, --max-p, --cues (→ DecompConfig.cued()), --lane task|prompt; the usage errors doctrine-shaped; the verdict printed four lines, the exit code the process exit; the console-script twin .venv/bin/kepric-decomp. Amendment 124's ruled invocation verified token for token: uv run python -m kepric_decomp --cues '<the task text>' — riding the tree's own source, every time.

THE SURPRISES: kiroku's own version string lags its METADATA (the 0.2.9 wheel's __init__ says 0.1.0); no direct_url.json for kiroku (the registry shape); the pyproject comment lag; a kaidoku doc-op anomaly (the transport-truncation class, named). Read-only held throughout.
