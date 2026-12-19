<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — release/publish

**Route:** strategies (done) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-19T01:02:21Z |
| 2 | report | shinko | 2026-12-19T01:02:32Z |
## Reported by shinko — 2026-12-19T01:02:32Z

# THE RELEASE PUBLISH — 0.3.0 LIVE AT PYPI (packet release/publish, 2026-12-18)

[Filed by the convenor — shinko; the publish verified at PyPI's JSON API (the machine-readable receipt lane): every check green. THE RELEASE WHOLE: the version at the one source, the walk green at the fresh build, the tag pushed, the workflow fired, the page serving.]

THE RECEIPT'S FACTS (the JSON's own fields):

- **0.3.0 LIVE**: `"version": "0.3.0"`, `release_url: https://pypi.org/project/kepric-decomp/0.3.0/` — the release history whole (0.1.0, 0.1.1, 0.2.0, 0.2.1, 0.3.0)
- **BOTH FILES**: the wheel `kepric_decomp-0.3.0-py3-none-any.whl` (43,761 bytes, sha256 781fce4f...; uploaded 2026-12-19T00:57:51) and the sdist `kepric_decomp-0.3.0.tar.gz` (127,525 bytes, sha256 5f935d4f...; 00:57:52)
- **THE FLOOR PUBLISHED**: `requires_python: ">=3.12"` — the re-baseline live; the classifiers 3.12/3.13 only (3.11 retired at the metadata)
- **THE HARNESS EXTRA LIVE**: `provides_extra: ["dev", "harness"]` — the marker in the metadata; `requires_dist` carries ONLY the dev extra's members (kepric-calculate, kepric-kiroku[knowledge], pyright, pytest, ruff — all `extra == "dev"`) — the default install's dependency list EMPTY, the zero-dependency law held at the publish
- **THE DOCS SERVED**: the description (the README at the page) carries the 0.3.0 story whole — the strategy field's docs and the six-key example ('strategy': None, 'counted_items': 2), the What-changed-in-0.3.0 section, the "Python 3.12 or newer" floor line
- **THE WHEEL'S GROWTH** (22.4 → 43.8 kB): the harness package rides the wheel (src/kepric_decomp/harness ships in the distribution; the extra the MARKER — the import seam the law that keeps the default clean, the core never importing the harness; the default's deps the proof)
