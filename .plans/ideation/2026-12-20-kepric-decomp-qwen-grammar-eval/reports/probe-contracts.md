<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — probe-contracts

**Route:** qwen-grammar-eval (executing) | **Events:** 3 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-21T03:43:25Z |
| 2 | report | jikko | 2026-12-21T04:09:04Z |
| 3 | report | jikko | 2026-12-21T04:10:56Z |
## Reported by jikko — 2026-12-21T04:09:04Z

jikko report — packet probe-contracts: THE FOUR LANE-CONTRACT PROBES LANDED, THE FIXTURES GREEN AT THE ZERO-FINDINGS BAR

THE MODULE MAP (files touched, the diff shape):
- src/kepric_decomp/harness/waves.py — 580 → 887 lines (+307). New: BROKEN_GRAMMAR ('root ::= "yes" | ', the truncated rule verbatim), COUNTED_GRAMMAR ('root ::= "n=" [0-9]{3}'), ALT_GRAMMARS ('root ::= "a" | "b"', 'root ::= "one" | "two"'), SCHEMA_CONSTRUCTS (the nine minimal one-field schemas: enum, additionalProperties-false, nested-object, array-of-strings, required, oneOf, anyOf, pattern — anchored ^[0-9]+$, minItems 2); four body composers (_p4_body, _p5_body, _schema_body, _p7_body); three legality parses (_counted_legal — n=DDD exactly, _json_legal — the JSON-object root shape, _grammar_legal — the ask's own grammar's quoted literals); the four probes (p4 — the broken ask then the survival ask, forms chat-invalid-grammar + chat-survival; p5 — the counted ask, form chat-counted; p6 — the nine-construct battery on the json_schema fallback lane, forms json-schema-<construct>; p7 — six asks at the fixed tiny prompt, forms chat-identical ×3 then chat-alternating ×3); the wave order: P9 ×12 → P1 → P2a → P2b → P2c → P3 (gated, unchanged) → P4 → P5 → P6 → P7. stdlib-only, no new imports.
- tests/test_waves.py — 343 → 567 lines (+224). New: test_p4_the_invalid_grammar_surface, test_p5_the_counted_repetition_verdicts, test_p6_the_schema_construct_battery, test_p7_the_compile_tax_signature, the SeqFire offline transport (one canned answer per call); the wave-order test grown (the full 35-call endpoint map + the P4/P5/P6/P7 body pins); the gate/shape/split tests' census grown honestly (17 → 35 rows at admission, 34 dead; P3 now rows[16]; the last row P7).

THE VERIFICATION (verbatim):
- pytest: "88 passed, 16 deselected in 0.24s"
- pyright: "0 errors, 0 warnings, 0 informations"
- ruff: "All checks passed!"

WHAT THE RE-FIRE WILL SHOW (the true row census — the collaborator's hand, never mine):
- The admitted wave (a lane admits, P3 fires): 35 rows — P9 ×12, P1, P2a, P2b, P2c, P3, P4 ×2, P5, P6 ×9, P7 ×6. The dead wave (no admission): 34 rows (P3 gated off). One row per fired ask at dist/probe-receipts/{run}.jsonl, appended live.
- P4 receipts the serve's own refusal (the status + the 400 body VERBATIM in raw) then the survival verdict; P5 the counted form's acceptance vs the 400; P6 the per-construct classes (constrained/refused-naming-field/other — the dangerous silently-unconstrained class carries the free-form content raw verbatim); P7 the six timing-bearing rows (the serve's own timings riding the raw), the diff B7/B8's read.

CHOICES MADE (the ambiguous points, conservative + named):
1. P7's timings ride the raw VERBATIM — no row-schema change. "Every ask receipted with its timings" read against the probe list's own diff source (timings.prompt_per_second — the served body's own timings object); a client-measured elapsed field was considered and NOT taken (an unruled ROW_FIELDS growth). The B7/B8 scorer reads the raw.
2. P4's broken ask is never "constrained" (served_ok False): a 200 on the malformed grammar receipts as the dangerous class; the survival ask (the p2a shape) carries the per-request-vs-per-serve answer.
3. P6's clean class is the JSON-object root shape (not full per-construct schema conformance — the deep read is the scorer's, the raw verbatim); the refused class rides the standard _verdict_of mapping (the 400 naming grammar), no lane-specific mapper authored.
4. The json_schema wrapper follows serves.py's proven form: {"type": "json_schema", "json_schema": {"name": <construct>, "schema": <schema>}}, the name per construct (no name-keyed cache collision).

FINDINGS FIXED IN-TURN (the patch loop, same-turn):
- Four count-checksum refusals + one strict pre-image anchor refusal (the patch tool's checksums) — recomputed and re-applied, all in-turn. The mid-apply F821/undefined-name findings were the expected yet-unlanded pieces of the descending application order (the wave order before the probes, the probes before the helpers, the helpers before the constants), each resolved by the next hunks; the final state is zero findings at both instruments.

WHAT WAS NOT DONE:
- NO LIVE ASKS — the re-fire is the collaborator's hand (uv run python -m kepric_decomp.harness.waves at the env-carrying shell; the 2026-12-18 fire precedent).
- No scorer/analysis code (B7/B8 are the verdict stage's instruments, not this packet's).
- The .plans record home untouched (read-only to this seat).
## Reported by jikko — 2026-12-21T04:10:56Z

The build act is complete and every check is green.

THE MODULE MAP: waves.py 580 → 887 lines (+307); tests/test_waves.py → 567 lines (+224). The additions: BROKEN_GRAMMAR (the truncated rule verbatim), COUNTED_GRAMMAR (root ::= "n=" [0-9]{3}), ALT_GRAMMARS, SCHEMA_CONSTRUCTS (the nine minimal one-field schemas — enum, additionalProperties-false, nested-object, array-of-strings, required, oneOf, anyOf, pattern anchored ^[0-9]+$, minItems 2); four body composers; three legality parses (_counted_legal, _json_legal, _grammar_legal); the four probes (p4 the broken ask + the survival ask; p5 the counted ask; p6 the nine-construct battery, forms json-schema-<construct>; p7 six asks, chat-identical ×3 then chat-alternating ×3); the wave order: P9 ×12 → P1 → P2a → P2b → P2c → P3 (gated, unchanged) → P4 → P5 → P6 → P7. stdlib-only, no new imports; the naming by the ruled p<N> convention, no new symbols.

THE VERIFICATION, VERBATIM: pytest → 88 passed, 16 deselected in 0.24s; pyright → 0 errors, 0 warnings, 0 informations; ruff → All checks passed!

WHAT THE RE-FIRE WILL SHOW: the admitted wave = 35 rows (P9 ×12, P1, P2a, P2b, P2c, P3, P4 ×2, P5, P6 ×9, P7 ×6); the dead wave = 34 (P3 gated off); one row per fired ask at dist/probe-receipts/{run}.jsonl, appended live.

THE CHOICES REPORTED (ambiguous points, conservative + named): P7's timings ride the raw verbatim (no unruled ROW_FIELDS growth); P4's broken ask never "constrained" (a 200 on the malformed grammar receipts as the dangerous class; the survival ask carries the per-request-vs-per-serve answer); P6's clean class the JSON-object root shape (the deep per-construct read is B7/B8's; the raw verbatim); the json_schema wrapper per serves.py's proven form, the name per construct.

FINDINGS FIXED IN-TURN: four count-checksum refusals + one strict pre-image anchor refusal from the patch tool (recomputed, re-applied); the mid-apply undefined-name findings were the expected yet-unlanded pieces of the descending application order. NO LIVE ASKS (the re-fire is the collaborator's hand); no scorer/analysis code (B7/B8 are the verdict stage's); the .plans record home untouched.
