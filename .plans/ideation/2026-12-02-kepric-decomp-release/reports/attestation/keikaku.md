<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — attestation/keikaku

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-10T20:55:48Z |
| 2 | report | keikaku | 2026-12-10T21:01:46Z |
## Reported by keikaku — 2026-12-10T21:01:46Z

POST-RESTART TOOLING ATTESTATION — keikaku (計画, the plan seat). [Filed by the convenor from the member's verbatim return — shinko]

MOUNTED (10): calculate, friction, glob, grep, junro, the MCP trio, read, test. READ-ONLY held: zero writes fired (packet report, the one write op this pack carries, deliberately not fired).

PER TOOL: junro query status — drift: amendments 98→99 (+1); executing holds; the open-questions array 12 holds, the four named still open (8 ruled). junro query packets bare — drift: 87 rows vs 76 prior (calculate count trace); the +11 are the attestation/* census dispatches themselves (incl. attestation/keikaku, each 1 dispatch / 0 results / 0 reports). friction find '.*' — holds: 23 entries, 5 modes ratified / 0 staged / 0 rejected, 1 namespace MEM — exactly the prior. calculate help (+ count) — holds (30 deterministic ops; the trace line, same-inputs-same-bytes). test help — holds. read dir — holds (24 entries). glob '*' — holds (truncation at 100 disclosed, a display bound). grep — holds. list_mcp_resources/templates — holds (hikari-prod). read_mcp_resource hikari://v1/proven-surface — holds (600,893 B, truncated with the full output saved — disclosed, not a refusal). patch — NOT MOUNTED. git — NOT MOUNTED (the sha probe unattestable; no instrument, no workaround fired). web — NOT MOUNTED.

DRIFT: (1) amendments 98→99 — append-only growth; (2) packets 76→87 — the campaign's own dispatches (including this very ask); (3) friction: none — holds exactly. No refusals among the ten mounted instruments.

CLOSING: GO — all ten mounted instruments answered read-only with clean envelopes and zero refusals; both drifts are append-only ledger growth consistent with the census campaign itself; the three absences (patch, git, web) are pack-design facts for this read-only planning seat.
