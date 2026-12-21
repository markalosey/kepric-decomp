# The install state — the dogfooding chain verified at the bytes (packet install-state, tansa)

- Packet: install-state (dispatched 2026-12-21, member: tansa — the discover seat); the collaborator's questions: are we dogfooding, should it be editable, does it need an upgrade.
- Landed 2026-12-21 by shinko — the member's read filed whole at the ledger (reports/install-state.md); the chain here.

## The resolution chain (the bytes)

`uv run` → this tree's .venv (CPython 3.13.9, uv 0.9.5) → the junro engine **kepric_kiroku 0.2.9** (a materialized wheel from the kepric Gitea registry — the pin `>=0.2.0,<0.3` at pyproject.toml:60/:145-148; the lock at uv.lock:104-114) → kiroku's dependency kepric-decomp resolved as **THE SOURCE-TREE EDITABLE** (uv.lock:81-82, `source = { editable = "." }`; the dist-info's direct_url.json verbatim: {"url":"file:///Users/marklosey/projects/kepric/kepric-decomp","dir_info":{"editable":true}}; the .pth: /Users/marklosey/projects/kepric/kepric-decomp/src) → **import kepric_decomp resolves the CURRENT SOURCE** (0.3.1 at src/kepric_decomp/__init__.py:51). No materialized copy (site-packages/kepric_decomp/__init__.py — refused); one dist-info per family package; no stale installs.

## The verdict

- **DOGFOODING: YES, verified at the bytes** — every `uv run` from this tree (every [sizing] line the engine fires in this context, every pytest) runs the CURRENT SOURCE through the editable pointer; the harness modules built this session import and test green precisely because the source is the runtime; and the ablation itself is the gate measuring grammar-based competitors to the gate — the project's telos turned on itself.
- **EDITABLE: it IS — the right shape** (the source of truth, live; every landed change immediately the runtime). Nothing to upgrade in this tree: the source IS the installed.
- **Wrinkle 1 — the dist-info lags**: the editable's metadata says 0.3.0 while the source is 0.3.1 (the sync minted ~20 min before the version bump); imports unaffected (the .pth wins); a `uv sync` at the hand refreshes the label. Cosmetic.
- **Wrinkle 2 — kiroku's declared range is stale**: kepric-kiroku 0.2.9's METADATA declares kepric-decomp>=0.2.0,<0.3 — a range that no longer covers the 0.3.x line; in this workspace it does not bite (the root editable is what runs; the counting grammar's found-line literal byte-verified identical in the current source), but the family's declared contract lags its reality — the cure is kiroku's own next release (widen the range), hikari-side hygiene.
- **Hikari's own environment** (its internal uses, separate from this chain): unreadable from this tree (the read boundary); the birth's ruled design — hikari consumes the published release; the hand check: `cd ~/projects/kepric/hikari && uv pip show kepric-decomp kepric-kiroku`.

## The CLI surface (the thin wrapper, already built)

`src/kepric_decomp/__main__.py` + `command.py` (148 lines): the text positional / --file / --store / --max-p / **--cues** (→ DecompConfig.cued()) / --lane task|prompt; the usage errors doctrine-shaped (Expected/Found/Next-action, never argparse prose); the verdict printed four lines (Expected/Found/Next-action/Exit), the exit code the process exit; the console-script twin `.venv/bin/kepric-decomp`. Amendment 124's ruled invocation verified token for token: **uv run python -m kepric_decomp --cues '<the task text>'** — the pre-flight riding the tree's own source, every time.

## The surprises (named)

The dist-info lag and kiroku's stale range (above); kiroku's own version string lags its METADATA (the 0.2.9 wheel's __init__ says "0.1.0"); no direct_url.json for kiroku (the registry shape; the index URL rides uv.lock); the pyproject comment lag ("admitting 0.2.8", the lock at 0.2.9); a kaidoku doc-op anomaly (the locator form refused twice with "Unknown operation: undefined" while served ids read flawlessly — the transport-truncation class, named).
