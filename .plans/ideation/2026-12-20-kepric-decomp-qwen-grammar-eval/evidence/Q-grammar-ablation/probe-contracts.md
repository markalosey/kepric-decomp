# The probe-contracts build — the P4/P5/P6/P7 lane-contract probes (packet probe-contracts, jikko)

- Packet: probe-contracts (dispatched 2026-12-21, member: jikko — the execute seat; the naming by the ruled p&lt;N&gt; convention, no new symbols)
- Question: Q-grammar-ablation — the preflight's Wave 2 instrument; P4 (the invalid-grammar surface), P5 (counted repetition), P6 (the schema-construct battery), P7 (the compile-tax signature)
- Landed 2026-12-21 by shinko (the recording seat) — the member's build report below (also projected at reports/probe-contracts.md).

## The module map

| File | Shape |
|---|---|
| `src/kepric_decomp/harness/waves.py` | 580 → 887 lines (+307) |
| `tests/test_waves.py` | → 567 lines (+224) |

The additions: `BROKEN_GRAMMAR` (the truncated rule verbatim: `root ::= "yes" | `), `COUNTED_GRAMMAR` (`root ::= "n=" [0-9]{3}`), `ALT_GRAMMARS`, `SCHEMA_CONSTRUCTS` (the nine minimal one-field schemas — enum, additionalProperties-false, nested-object, array-of-strings, required, oneOf, anyOf, pattern anchored `^[0-9]+$`, minItems 2); four body composers; three legality parses (`_counted_legal` — n=DDD exactly, `_json_legal` — the JSON-object root shape, `_grammar_legal` — the ask's own grammar's quoted literals); the four probes (`p4` — the broken ask + the survival ask; `p5` — the counted ask; `p6` — the nine-construct battery, forms `json-schema-<construct>`; `p7` — six asks, `chat-identical` ×3 then `chat-alternating` ×3); the wave order: P9 ×12 → P1 → P2a → P2b → P2c → P3 (gated, unchanged) → P4 → P5 → P6 → P7. stdlib-only, no new imports.

## The verification (verbatim)

- pytest: `88 passed, 16 deselected in 0.24s`
- pyright: `0 errors, 0 warnings, 0 informations`
- ruff: `All checks passed!`

## What the re-fire will show

The admitted wave = **35 rows** (P9 ×12, P1, P2a, P2b, P2c, P3, P4 ×2, P5, P6 ×9, P7 ×6); the dead wave = 34 (P3 gated off); one row per fired ask at `dist/probe-receipts/{run}.jsonl`, appended live.

## The choices made (ambiguous points, conservative + named)

1. P7's timings ride the raw verbatim — no row-schema change (a client-measured `elapsed` row field was considered and NOT taken: an unruled ROW_FIELDS growth). 2. P4's broken ask is never "constrained" (a 200 on the malformed grammar receipts as the dangerous class; the survival ask carries the per-request-vs-per-serve answer). 3. P6's clean class is the JSON-object root shape (the deep per-construct read is B7/B8's; the raw verbatim); the refused class rides the standard `_verdict_of` mapping. 4. The json_schema wrapper follows serves.py's proven form, the name per construct (no name-keyed cache collision).

Findings fixed in-turn: four count-checksum refusals + one strict pre-image anchor refusal from the patch tool (recomputed, re-applied); the mid-apply undefined-name findings were the expected yet-unlanded pieces of the descending application order. NO LIVE ASKS (the re-fire is the collaborator's hand: `uv run python -m kepric_decomp.harness.waves`).
