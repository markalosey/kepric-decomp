<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — release/walk

**Route:** release-031 (composed) | **Events:** 4 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-20T02:03:02Z |
| 2 | report | moho | 2026-12-20T02:07:37Z |
| 3 | result | shinko | 2026-12-20T02:08:10Z |
| 4 | report | shinko | 2026-12-20T03:03:14Z |
## Reported by moho — 2026-12-20T02:07:37Z

MOHO'S BLIND WALK — packet release/walk, effort release-031 (Q-release-031), fired 2026-12-19. THE WALK DID NOT FIRE; EACH REFUSAL VERBATIM; THE TAG WAITS.

§1 THE HOUSE'S WALK (make walk, Makefile :50-52) — fired through this seat's run lane; both legs refused.

LEG 1 — uv build (Makefile :51): NO LANE. This pack's acts are calculate, friction, junro (packet report), kaidoku, test — no shell, no make, no uv build (the no-shell law; the test engine .opencode/scripts/test_runner.py:38 fixes its argv at [uv, run, pytest, <path>, -q] — no build verb rides it). The artifacts the leg would mint, probed at the raw lane, verbatim:
- dist/kepric_decomp-0.3.1-py3-none-any.whl → "REFUSAL: the file is absent — Found: no file at dist/kepric_decomp-0.3.1-py3-none-any.whl"
- dist/kepric_decomp-0.3.1.tar.gz → "REFUSAL: the file is absent — Found: no file at dist/kepric_decomp-0.3.1.tar.gz"
- dist/kepric_decomp-0.3.0-py3-none-any.whl → PRESENT (the binary's bytes opened; the decode refusal itself proves existence)
- dist/kepric_decomp-0.3.0.tar.gz → PRESENT (gzip magic byte 0x8b at position 1)
dist/ holds ONLY the stale 0.3.0 pair — the 0.3.1 pair was never minted at this tree.

LEG 2 — uv run pytest -m walk (Makefile :52), fired through the run lane (test one tests/test_walk.py = the engine's fixed argv: uv run pytest tests/test_walk.py -q). VERBATIM OUTPUT: "12 deselected in 0.01s". The tree's addopts (pyproject.toml :132 — addopts = ["-m", "not walk and not refire"]) deselects the walk-marked suite; the engine admits no -m walk override (the house's own make walk passes -m walk on the CLI where it supersedes addopts; this lane cannot). Zero tests ran — 0.01s: no venv birthed, no wheel installed, no ask fired.

THE STALE-WALK HAZARD, named, NOT forced: the suite (tests/test_walk.py :243-248) globs dist/kepric_decomp-*.whl taking sorted()[-1] with NO version assertion — with only the 0.3.0 pair resident, an override-forced run would walk the STALE 0.3.0 artifact and pass 12/12 against the wrong wheel, minting a false 0.3.1 receipt (only the log's "the wheel by glob:" line would name the walked artifact). Per the dispatch's own law — never pad a green — the decoupled leg was not forced.

LEG 3 — the walk log (dist/walk-log.txt, written by the suite itself at tests/test_walk.py :290): UNREFRESHED — mtime 1797641375, line 2 verbatim: "the wheel by glob: kepric_decomp-0.3.0-py3-none-any.whl" — the stale 0.3.0 receipt still stands; the log refreshes only when the walk fires.

§2 THE BLIND SURFACE: NOT REACHED. The CLI asks (1a/1b both entry forms, the fat ask, 3a/3b/3c the store branches, 4a-4f the stumbles, 5 the purity ask, the doc-drift pin, the byte-proof) fire at the installed artifact inside the suite; the suite deselected → no ask fired. No shell lane exists to fire the CLI directly (--help included). The surprise named verbatim: the lane's own refusal — "12 deselected in 0.01s".

§3 CORROBORATION (find-before-create honored; no duplicate ledger entry filed): FR-MEM-0054 (open, kensho, 2026-12-19, tool-usage / capability-loss/missing) carries the same wall from the verify seat — both 0.3.1 artifacts absent, the stale 0.3.0 pair resident, the walk lane's identical "12 deselected in 0.01s", no build lane. This walk's independent probes match — the finding now carried from two seats.

§4 THE ARTIFACTS + THE LOG: no 0.3.1 artifact minted (both probed absent, §1); the stale pair resident: kepric_decomp-0.3.0-py3-none-any.whl, kepric_decomp-0.3.0.tar.gz. The log: dist/walk-log.txt — the stale 0.3.0 receipt, unrefreshed (mtime 1797641375).

§5 THE VERDICT (the walk-gates-the-tag law): the 0.3.1 walk receipt DOES NOT EXIST — no zero-findings, no green, nothing padded. THE TAG WAITS on make walk fired from a lane that carries it: uv build minting kepric_decomp-0.3.1-py3-none-any.whl + kepric_decomp-0.3.1.tar.gz (the dynamic chain's receipt, hatch reading src/kepric_decomp/__init__.py:51), then pytest -m walk walking the fresh pair — the 0.3.0 precedent's expected shape: "12 passed, 79 deselected in 2.88s" and the refreshed log's line 2 naming kepric_decomp-0.3.1-py3-none-any.whl.
## Reported by shinko — 2026-12-20T03:03:14Z

THE WALK'S RECEIPT — the collaborator's hand (the walk-gates-the-tag law satisfied)

The seats' lane wall stood (FR-MEM-0054, two seats) — the walk is the collaborator's terminal act by construction (the no-shell law fixes every pack; no seat carries a make-walk lane). The hand fired it, and the receipt is verbatim:

make walk (fired at the repo root, 2026-12-19, the collaborator's terminal):
- uv build: "Building source distribution... Building wheel from source distribution... Successfully built dist/kepric_decomp-0.3.1.tar.gz / Successfully built dist/kepric_decomp-0.3.1-py3-none-any.whl" — the dynamic chain's receipt (hatch reading the one source at __init__.py:51, the version riding the artifact names).
- uv run pytest -m walk: "12 passed, 79 deselected in 2.88s" — platform darwin, Python 3.13.9 (the measured runtime leg), pytest 9.2.0; the 0.3.0 precedent's shape exactly.

THE LAW'S ORDER HELD: the artifacts minted and the walk green BEFORE the tag. The stale-walk hazard moho named (the fixture's sorted()[-1] over the resident 0.3.0 pair) never fired — the fresh 0.3.1 wheel sorted last and was walked.

THE TAG: v0.3.1 pushed by the collaborator's hand at commit 03522c0 (the release sweep commit) — firing release.yml: Release #7 completed successfully (7m 45s, the build → wheel-test → publish → GitHub release chain green, the 0.3.0 precedent's 7m 57s shape).

THE PUBLISH, OBSERVED (the PyPI JSON receipt, 2026-12-20): version 0.3.1; requires_python ">=3.12"; classifiers ["Programming Language :: Python :: 3", ":: 3 :: Only", ":: 3.12", ":: 3.13", ":: 3.14"] — THE RULED MATRIX WHOLE ON PYPI; the 0.3.1 pair (wheel 43,836 bytes + sdist 127,601 bytes, uploaded 2026-12-20T02:52:45Z/46Z, sha256 958ff664.../e1d3ef51...); the README's "What changed in 0.3.1" section rendering on the page; the badge PyPI-driven, now serving the complete matrix. The history stands append-only (0.1.0 through 0.2.1 at >=3.11, 0.3.0 at >=3.12 — never rewritten).
