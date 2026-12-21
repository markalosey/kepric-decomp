<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — waves-build

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-21T02:19:46Z |
| 2 | report | jikko | 2026-12-21T02:37:50Z |
## Reported by jikko — 2026-12-21T02:37:50Z

The build is complete and every check is green.

MODULE MAP: waves.py NEW (533 lines — the lane-probe instrument); tests/test_waves.py NEW (294 lines — 8 offline pins). Nothing else touched. The ruled public surface verbatim (waves(), receipts(), p9(), p1(), p2a(), p2b(), main(), DIST, RECEIPTS) plus the private helpers and the constants (VERBS the twelve, GRAMMAR the trivial yes/no pin, COMPLETION_TEXT/CHAT_TEXT, ROW_FIELDS, CHAT_ENDPOINT, Fire); SERVE_TIMEOUT imported from serves.py, PROBE_TEXT from probe.py; five-field docstrings on the module and every function; stdlib only; env at call time, never at import.

ENTRY COMMAND: export LLAMACPP_BASE_URL=... LLAMACPP_API_KEY=... ; uv run python -m kepric_decomp.harness.waves. No live asks fired — built and tested offline per the dispatch.

RECEIPT HOME + ROW SHAPE: dist/probe-receipts/{run}.jsonl, the UTC run id, one JSON line per fired ask appended live; the row {probe, form, request, status, raw, verdict_class} — the ruled mapping constrained / refused-naming-field / transport / envelope / other; a 400's body rides raw verbatim (the refusal's own word).

CHECKS, VERBATIM: pytest tests/test_waves.py → 8 passed in 0.08s; pytest (the suite) → 83 passed, 16 deselected in 0.22s (the deselected are the walk/refire marker tests, untouched); pyright → 0 errors, 0 warnings, 0 informations; ruff check . → All checks passed!

WHAT MOHO WILL SEE: always 15 rows (12 P9 + P1 + P2a + P2b), +1 P3 row only when a raw lane admitted (the auto-gate; three transports → no P3, honestly). P9 rows carry the per-verb token-ID count; P1 constrained proves the native /completion grammar field, refused-naming-field names the 400; P2a/P2b constrained = the grammar admitted at that form, other-with-200 = the field silently ignored (the finding the wave exists to catch); the gated P3 constrained = reasoning_content AND content both returned AND grammar-legal — grammars and thinking simultaneously, the capability answer.

CHOICES REPORTED (the implicit carriers): P3's pin form = response_format {"type": "grammar"} (serves.py's own pin vocabulary, raw GBNF instead of json_schema); the tiny deterministic probe text = "Answer with yes or no only."; P9's served class = constrained (no separate class was ruled); the env refusal = serves.py's message verbatim.

FINDINGS FIXED IN-TURN: pyright strict twice (the isinstance-narrowing shape over json.loads results — fixed with fires.py's own guard-then-cast pattern, zero ignores); two refused patch applies on header counts (mechanical, re-applied with the true counts; refused applies write nothing).

Not done: no live asks (moho's lane), no junro or evidence writes, no edits to any other file.
