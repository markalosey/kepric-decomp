# The serve's operator instructions — the ai-homelab client card (the shared llama.cpp endpoint)

- Source: the ai-homelab operator's client instructions — provided for kepric-clarity (the sibling grammar consumer on this same serve), relayed verbatim by the collaborator as a side note, 2026-12-21.
- Applicability: this is the serve our harness drives — the wave's receipts carry model qwen35b / fingerprint b12973-59b716523 at the env-driven LLAMACPP_BASE_URL, and the card's base URL (http://llamacpp.kepric.io:8081/v1) matches the harness's ruled serve.
- Trust posture: operator documentation from the collaborator's own infrastructure — NOT quarantined research; and the cross-walk below keeps the discipline: every claim checked against our own measurements (the wave's receipts, the 581 battery receipts), named queued where a probe still fires.
- Landed 2026-12-21 by shinko (the recording seat).

## The instructions, verbatim (as relayed)

**llama.cpp inference endpoint — client instructions**

**Access**

| Field | Value |
|---|---|
| Base URL | http://llamacpp.kepric.io:8081/v1 (repo-verified DNS — if your config says llamacpp.hikari.io, replace it with this) |
| Auth | Authorization: Bearer $LLAMACPP_API_KEY (key comes from the operator — it's currently tolerated-not-enforced, but send it anyway) |
| Model name | qwen35b (exactly — it's an alias, not the model filename) |
| API surface | OpenAI-compatible: GET /v1/models, POST /v1/chat/completions |
| Context | 131,072 tokens per request |
| Concurrency | Single slot — concurrent requests queue, they don't parallelize. Don't fan out; set generous client timeouts. |

SDK config (any OpenAI client): baseURL = http://llamacpp.kepric.io:8081/v1, apiKey = LLAMACPP_API_KEY, model = "qwen35b".
## Thinking + grammar in the same call

Thinking is ON by default (Qwen4 chat template). To combine it with a JSON-schema-constrained answer, send a normal chat completion with response_format — and do not disable thinking. The engine handles the split automatically:
- reasoning → choices[0].message.reasoning_content (unconstrained)
- final answer → choices[0].message.content (grammar-constrained, schema-valid JSON)

```
curl -s http://llamacpp.kepric.io:8081/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $LLAMACPP_API_KEY" \
  -d '{
    "model": "qwen35b",
    "messages": [
      {"role": "user", "content": "Return a JSON object with keys \"status\" (string, either \"ok\" or \"error\") and \"port\" (integer). Respond with the JSON object only."}
    ],
    "max_tokens": 1024,
    "temperature": 0,
    "response_format": {
      "type": "json_schema",
      "json_schema": {
        "name": "my_schema",
        "schema": {
          "type": "object",
          "properties": {
            "status": {"type": "string", "enum": ["ok", "error"]},
            "port": {"type": "integer"}
          },
          "required": ["status", "port"],
          "additionalProperties": false
        }
      }
    }
  }'
```

Verify success on both axes: reasoning_content is non-empty (thinking ran) AND content parses as JSON conforming to your schema (grammar held). If reasoning_content is missing, thinking didn't run; if content isn't valid JSON, the constraint was dropped.

To disable thinking instead (grammar-only): add "chat_template_kwargs": {"enable_thinking": false}. Don't use this when you want both — omit the kwarg entirely.

## Schema discipline (required — this is the usual failure mode)

- Plain schemas only: no nested $ref, no prefixItems, no patternProperties
- Anchor every pattern (e.g. ^[0-9]+$, not [0-9]+)
- No unbounded trailing whitespace in root rules
- Set repeat_penalty: 1.0 on constrained calls
- temperature: 0 and generous max_tokens (1024+) for constrained output

## Behavior notes

- An invalid grammar returns HTTP 400 (fail-closed by design) — that's your signal to fix the schema, not retry.
- Raw GBNF is a separate mechanism: top-level "grammar": "root ::= ..." field instead of response_format. Don't mix both in one request.
- The engine is a single-user homelab endpoint — expect ~60 t/s generation, so large prompts with thinking can take a while.

## The cross-walk (shinko) — the card's claims against our own measurements

| The card's claim | Our measurement | Verdict |
|---|---|---|
| Base URL llamacpp.kepric.io:8081/v1 | The harness's ruled serve, named in serves.py's own refusal text | MATCHES |
| Model "qwen35b" (an alias) | Every receipt's model field, both wave runs | MATCHES |
| Thinking ON by default; enable_thinking false disables | The harness toggles explicitly per request (never relies on the default); the probe re-earn law | CONSISTENT — our practice pins explicitly |
| json_schema + thinking: reasoning unconstrained, content grammar-pinned | Receipt :1 (581 receipts); the mechanism analysis §4 — the think-block-aware form | INDEPENDENTLY CONFIRMED — the operator's card and our receipts agree |
| Raw GBNF = a separate mechanism (top-level grammar field); don't mix | P2a constrained (the field accepted + enforced); the fork ruling rides this lane | CONFIRMED — the don't-mix discipline now a named law (our waves never mixed; P2b/P3's rows prove the serve 400s the wrong form) |
| Invalid grammar → 400 fail-closed | P2b's refusal shape (the exact 400 body on disk) | CONFIRMED as the expected class — P4 still fires to receipt the exact body on a malformed GBNF |
| Context 131,072 tokens per request | Our receipts never measured the window (P11 queued; the honest boundary named it "ruled, not receipted"); the 136,000 rode the corpus's config text (the made-up class per the claim ledger) | CORRECTION — the operative denominator becomes 131,072; P11 still receipts the served value at the next battery |
| Single slot — no fan-out; generous timeouts | The harness fires serial (the battery's run shape; the runs log sequential); SERVE_TIMEOUT = 300.0 | CONFIRMED AS LAW — already our practice, now named |
| ~60 t/s generation | Measured 52.91-63.03 tok/s predicted (mean 58.20), receipt-carried | MATCHES (within the measured band) |
| API surface: GET /v1/models, POST /v1/chat/completions | The wave PROVED /completion (P1 constrained) and /tokenize (P9's twelve asks) serve at this endpoint | INCOMPLETE ENUMERATION, not a contradiction — our receipts are the truth of what fired; the card lists the OpenAI-compatible surface only |

## The consequences (shinko) — what changes and what stands

- **THE WINDOW CORRECTION (the one real change):** the operative denominator becomes 131,072 tokens (the operator's card — the collaborator's own infra), superseding the 136,000 that rode the corpus's config text through the stack-facts ruling. The fractions shift: the heaviest battery input 1,572 tokens = 1.20% of the window (was 1.16%); headroom at the heaviest row 129,500 tokens (was 134,428). **No design decision flips:** the timeout still binds (~17.5k completion tokens inside 300s at the measured rate — the card's ~60 t/s matches our 58.2 mean), the L0/L1/L2 ladder unchanged, the start-larger ruling unchanged in kind. A superseding ruling is recorded on Q-grammar-ablation; P11 still fires at the next battery to receipt the served value (the mutable-serve law — the card is the operator's word, the receipt is the serve's).
- **The operational laws, named:** single-slot serial firing (no fan-out — already the harness's shape, now a named law for the arm batteries, load-bearing since kepric-clarity shares this serve's one slot); never mix the grammar field and response_format in one request (our waves never did); generous client timeouts (300s stands).
- **The schema disciplines** (plain schemas, anchored patterns, no unbounded whitespace, repeat_penalty 1.0, generous max_tokens): bind the json_schema lane only — our arms ride the raw lane (the fork ruling); P6 (the converter-dialect probe) reads them as prior expectations.
- **The card's max_tokens note** ("1024+ for constrained output") is a recommendation, not the serve's default — our harness sends no max_tokens; P8 remains queued to measure the default generation bound.
- **The historical documents stand:** the evidence files' 136,000-denominator arithmetic is history (append-only; the caveats already named — the honest boundary item 8 said "the served denominator is a probe away"); the operative number is the new ruling's.


