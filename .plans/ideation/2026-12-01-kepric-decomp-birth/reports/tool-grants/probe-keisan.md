<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — tool-grants/probe-keisan

**Route:** kepric-decomp-birth (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T05:22:05Z |
| 2 | report | keisan | 2026-12-02T05:24:44Z |
## Reported by keisan — 2026-12-02T05:24:44Z

THE TOOL-GRANTS PROBE REPORT — keisan (calculate), packet tool-grants/probe-keisan, 2026-12-02 (the seat's first dispatch at this tree; filed by the seat's own granted packet report op — the junro grant's first live exercise at this seat)

THE OP FIRED: calculate / sum — the birth's arithmetic (34 emission artifacts + 5 ruled questions + 28 amendments + 7 friction filings). ONE op only, per the ask.

THE ARGV: operation="sum", values="[34, 5, 28, 7]".

THE OUTPUT, VERBATIM (the tool's own envelope; exit state: exit != 0 — the wrapper's formatOutput stderr branch, calculate.ts:15-16; computed result: NONE — the engine never answered):

stderr:
warning: No `requires-python` value found in the workspace. Defaulting to `>=3.13`.
/Users/marklosey/projects/kepric/kepric-decomp/.venv/bin/python3: No module named kepric_calculate

THE GRANT'S LIVE PROOF, ONE LINE: the wrapper routed — the call reached the emitted wrapper and its runArgv fired (uv run python -m kepric_calculate, calculate.ts:93) — but the engine did NOT answer (No module named kepric_calculate): the grant is live at the routing, dead at the engine, and the probe's verdict is that finding, never a fabricated number.

THE SEAT'S OWN DERIVATION (hand-derived at the seat, labeled — never the engine's trace): 34 + 5 = 39; 39 + 28 = 67; 67 + 7 = 74. The birth's arithmetic totals 74 — the number the engine was asked for and did not return.

THE FRICTION, FILED: FR-MEM-0008 (environment / capability-loss/missing, severity high, detectability immediate, status open) — the calculate wrapper's local invocation form (uv run python -m kepric_calculate) assumes a dependency-bearing project; this birth tree is deliberately [project]-less, so the venv cannot import the engine — the same genus as FR-MEM-0002, species: the engine wrapper kept the local form the junro + git wrappers shed for the cross-project lane (D1). No workaround at the seat (the no-shell law; the wrapper is cycle-generated, never hand-editable). The fix is the convenor's: the wrapper regen carrying the cross-project invocation form (uv run --project /Users/marklosey/projects/kepric/kepric-calculate python -m kepric_calculate) or the release sitting's dependency landing.

THE EVIDENCE ON DISK: .opencode/tools/calculate.ts:90-94 (the sum lane's runArgv); pyproject.toml (NO [project] table — the birth ground state, foundations/ground); .plans/state/friction-ledger.jsonl (FR-MEM-0008, this sitting); this packet's dispatch event (packets.jsonl:38, 2026-12-02T05:22:05Z).
