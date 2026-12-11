<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — attestation/moho

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-10T20:56:20Z |
| 2 | report | moho | 2026-12-10T21:02:44Z |
## Reported by moho — 2026-12-10T21:02:44Z

POST-RESTART TOOLING ATTESTATION — moho (盲歩, the blind-walk seat). [Filed by the convenor from the member's verbatim return — shinko]

MOUNTED (10): calculate, friction, glob, grep, junro, the MCP trio, read, test. Not mounted (findings): patch, git, web (the new pair), content-query, no lint/shell wrapper.

PER TOOL: junro query status — holds: executing; 12 on the sheet, the four named open exactly; drift: amendments 99 vs prior 98. junro query packets bare — drift: 87 rows vs prior 76; the prior 76 intact; the +11 are the attestation/* dispatch wave (each 1 dispatch, 0 results, 0 reports). packet report (this pack's one routed write op) — not fired, READ-ONLY constraint. friction find '.*' — HOLDS EXACTLY: 23 entries, 5 modes, 1 namespace MEM (the prior's 23/5/1, 29 matches). calculate help — holds (the full 30-op usage envelope). test help — holds. glob '.plans/state/*' — FINDING (wrong-empty): "No files found" against the ledger friction read at that exact path in the same batch; controls: AGENTS.md→found, src/**/*.py→7 files, .plans/**→"No files found" — the dot-dir wrong-empty, FR-MEM-0006's open class reproduced post-restart, dot-scoped, no workaround. grep — holds (dot-dirs traversed fine). read dir — holds (24 entries). list_mcp_resources/templates — holds (hikari-prod). read_mcp_resource ui://deliverable/view — holds (the static data-free shell, byte-stable). patch/git/web — NOT MOUNTED (the git sha datum unattestable; the new web pair absent).

DRIFT: (1) amendments 99 vs 98; (2) packets 87 vs 76 (+11, the campaign's own writes); (3) friction: none; (4) git drift unattested (tool absent). The prior's "12 open questions" reads as the sheet's 12 (4 open, the named four exactly).

CLOSING: GO — every mounted instrument fires post-restart; both probe drifts are the campaign's own writes; the glob wrong-empty is the known open FR-MEM-0006 class reproduced and scoped, not a restart regression; the absent patch/git/web are this read-only seat's design, named, never worked around.
