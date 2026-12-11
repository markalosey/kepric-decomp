<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — attestation/kensho

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-10T20:55:30Z |
| 2 | report | kensho | 2026-12-10T21:01:05Z |
## Reported by kensho — 2026-12-10T21:01:05Z

POST-RESTART TOOLING ATTESTATION — kensho (検証, the verification seat). [Filed by the convenor from the member's verbatim return — shinko]

MOUNTED (11): calculate, friction, glob, grep, junro, lint, read, test (8 pack-routed) + the ambient MCP trio. Not mounted: patch, git, web, content-query.

PER TOOL: junro query status — drift-named: executing holds; amendments 98→99 (+1); 12 questions, the four named open → question state holds. junro query packets bare — drift-named: 76→87 rows (+11, the attestation/* dispatches; attestation/kensho itself open awaiting the return). friction find '.*' — holds: 23 entries, 5 modes, 1 namespace MEM — exact vs prior. calculate help — holds (30 ops, matching the pack routing). test help — holds (all/one). lint help — holds (check: make lint; typecheck: make typecheck). glob '.plans/state/*' — refused-by-class, known: "No files found" while the ledger demonstrably exists — FR-MEM-0006 (open) reproduced verbatim, not new. grep — holds. read — holds (24 entries). list_mcp_resources / templates — holds (hikari-prod live post-restart). read_mcp_resource — gated, not fired (no dispatch needs it). patch — NOT MOUNTED (the store-file guard attestable only at a patch-carrying seat). git — NOT MOUNTED (the sha probe unattestable). web — NOT MOUNTED (the new pair did not land at kensho's pack).

DRIFT: (1) amendments 98→99; (2) packets 76→87 (the campaign's own records); (3) the glob dot-blindness — FR-MEM-0006 reproduced, already open; (4) the three restart changes touch no tool mounted at kensho — the carrying seats must answer.

CLOSING: GO — all eight pack-routed instruments answered read-only with envelopes intact; the findings are missing-tools consistent with the pack routing plus one known open friction reproduced — nothing blocks the census campaign from this seat.
