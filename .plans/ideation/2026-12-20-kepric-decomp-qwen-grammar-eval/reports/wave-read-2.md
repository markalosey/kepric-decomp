<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — wave-read-2

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-21T03:15:56Z |
| 2 | report | tansa | 2026-12-21T03:20:27Z |
## Reported by tansa — 2026-12-21T03:20:27Z

Read-only held: both receipts files raw-read whole, nothing moved. The read rides the evidence file whole (landed at evidence/Q-grammar-ablation/wave-read-2.md); the findings in brief:

THE FILE: 17 rows, 7,759 bytes (run 1: 16/6,240 — +1 row, +1,519 bytes; the P3 row is now a full chat-completion envelope).

P2c — THE ENFORCEMENT PROOF: the sky prompt under the yes/no grammar returned content exactly "no" — the mask held the sentence-wanting model to the grammar's language, on the chat-raw lane, thinking off. The same fingerprint, the same template split (13 cached + 17 fresh).

P3 — THE LOAD-BEARING DATUM, whole: the message is {"role":"assistant","content":"","reasoning_content":"yes"} — the model's grammar-pinned generation (4 completion tokens) was routed into the reasoning lane; the content is the EMPTY STRING (not free-form — empty). The reasoning is grammar-legal ("yes": the mask bound the think block's interior). No leak markers. The thinking-on template ran fully fresh (cached 0, prompt 64). THE MECHANISM, MEASURED: under the raw grammar + thinking-on, the mask applies from the first sampled token; the model cannot reason freely and the content lane never receives anything. The raw grammar lane and thinking-on do not compose at this serve — the inverse of the battery's json_schema behavior (free reasoning beside pinned content: the json_schema form is think-aware, the raw form is not).

THE DRIFT CENSUS: P9 zero drift (the alignment datum banked twice); P1 fingerprint identical (content "yes" both fires, the whole generation_settings echo identical), drift only in cache/wall-clock; P2a content/fingerprint identical, the cache held the whole prior prompt on the re-fire (13→26 cached); P2b byte-identical; P3 new in kind. A weak byte-determinism datum at the probe grain (same asks, same content, two fires) — P10 remains the rigorous form.

THE MEASURED LANE×THINKING MATRIX: raw+off = full enforcement (P2a/P2c); raw+on = broken for content-pinned use (P3); json_schema+on = the proven battery lane (receipt :1, 581 receipts); native /completion = accepted + echo-proven (P1); response_format grammar type = refused (P2b). The consequence, measured: the verb-predicate arms ride the chat-raw lane only with thinking-off; thinking-on with a pin requires the json_schema lane (JSON-shaped only). The thinking posture is now a ruling, not an assumption.
