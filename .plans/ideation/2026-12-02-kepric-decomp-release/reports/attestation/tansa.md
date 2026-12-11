<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — attestation/tansa

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-10T20:55:25Z |
| 2 | report | tansa | 2026-12-10T21:00:53Z |
## Reported by tansa — 2026-12-10T21:00:53Z

POST-RESTART TOOLING ATTESTATION — tansa (the census seat). [Filed by the convenor from the member's verbatim return — shinko]

MOUNTED (11): calculate, friction, glob, grep, junro, list_mcp_resources, list_mcp_resource_templates, read_mcp_resource, read, test, web. Not mounted (findings): patch, git, any lint wrapper.

PER TOOL: junro query status @ release store — drift: amendments 98→99; rest holds (executing; 12 questions, the four named still open). junro query packets bare — drift: 87 rows vs prior 76 (calculate count trace {"op":"count","result":87}). friction find '.*' — holds: 23 entries, 5 modes, 1 namespace MEM, exact (29 matches). web help — holds (NEW this restart; ops search/extract/context/lookup) — routing mismatch named below. calculate help — holds, 30 ops, matches the pack routing exactly. test help — holds (all/one via test_runner.py). lint — not mounted in this pack (finding; test is, lint is not). glob AGENTS.md — holds. read tree-root — holds (24 entries). grep — holds. list_mcp_resources — holds (2 resources, server hikari-prod). list_mcp_resource_templates — holds (1 template). read_mcp_resource hikari://v1/proven-surface — holds (600,893 B, display-truncated, full output saved at the tool-output path). calculate count — holds (trace line returned).

DRIFT: (1) junro query status amendments 98→99 (+1). (2) junro query packets 76→87 (+11) — the eleven new rows are exactly the attestation/* packets themselves, the campaign's own live round. (3) WEB ROUTING MISMATCH (finding, not drift — no prior envelope exists, the tool is new): the pack's routing table names op 'research'; the mounted web tool does not carry it (mounted ops: search/extract/context/lookup — context mounted but unrouted in the table); the routing table predates the new pair. (4) friction, calculate, test, glob, read, grep, MCP trio: none — holds.

CLOSING: GO — every instrument this pack carries answered read-only with no refusals; both drifts are append-only store growth, not tooling regressions; the census campaign can continue from this seat, with the caveat that patch/git/lint attestations belong to the packs that carry them.
