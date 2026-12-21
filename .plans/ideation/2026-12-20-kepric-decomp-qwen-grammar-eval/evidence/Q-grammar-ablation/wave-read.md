# The wave read — the receipts verbatim (packet wave-read, tansa)

- Packet: wave-read (dispatched 2026-12-20, member: tansa — the discover seat)
- Question: Q-grammar-ablation — the fork's raw evidence read whole; the receipts file: /Users/marklosey/projects/kepric/kepric-decomp/dist/probe-receipts/2026-12-21T02:47:07.611455+00:00.jsonl
- Landed 2026-12-20 by shinko (the recording seat) — the member's read verbatim below.

---

## 1. The file's facts

- **Path**: `dist/probe-receipts/2026-12-21T02:47:07.611455+00:00.jsonl` · **Line count: 16** (12 P9 lines 1-12 + P1 line 13 + P2a line 14 + P2b line 15 + P3 line 16) · **Byte count: 6,240** · EOL LF · mtime inside the run's window (the receipts append live per ask).
- Every row: the same six fields, keys sorted (`form`, `probe`, `raw`, `request`, `status`, `verdict_class`); the `raw` field rides as the served body verbatim inside an escaped JSON string.

## 2. The P9 rows (lines 1-12) — per verb, token-ID count and the raw's served shape

All twelve: probe `P9`, status `200`, verdict_class `constrained`, request exactly `{"content": "<VERB>"}`. The served shape is `{"tokens":[…]}`:

| Line | Verb (form) | Count | Raw served shape (verbatim) |
|---|---|---|---|
| 1 | GET | 1 | `{"tokens":[3678]}` |
| 2 | CHECK | 1 | `{"tokens":[33371]}` |
| 3 | MAKE | 1 | `{"tokens":[45510]}` |
| 4 | FIX | 1 | `{"tokens":[38375]}` |
| 5 | EXTRACT | 2 | `{"tokens":[3152,39748]}` |
| 6 | VERIFY | 1 | `{"tokens":[44681]}` |
| 7 | DIFF | 1 | `{"tokens":[86261]}` |
| 8 | TRANSFORM | 2 | `{"tokens":[41681,10501]}` |
| 9 | BISECT | 3 | `{"tokens":[8335,896,1123]}` |
| 10 | FALSIFY | 3 | `{"tokens":[37,45175,14747]}` |
| 11 | CORROBORATE | 4 | `{"tokens":[50564,1240,81581,2260]}` |
| 12 | SYNTHESIZE | 5 | `{"tokens":[17867,45,3496,1515,3176]}` |

Inventory total: 25 token IDs across the twelve verbs (calculate trace: sum = 25).

## 3. The P1 row (line 13) — completion-grammar, status 200, verdict_class constrained

Request fired (verbatim): `{"grammar": "root ::= \"yes\" | \"no\"", "n_predict": 32, "prompt": "Answer with yes or no only.", "seed": 0, "temperature": 0}`. The raw envelope (the served /completion body, decoded): `{"index":0,"content":"yes",...,"model":"qwen35b","tokens_predicted":2,"tokens_evaluated":7,...}` — content = **"yes"**; `"stop":true`, `"stop_type":"eos"`, `"truncated":false`; `tokens_cached:8`; the **`generation_settings` echo carries the grammar back verbatim** (`"grammar":"root ::= \"yes\" | \"no\""`, `grammar_lazy:false`, `grammar_triggers:[]`), plus `chat_format:"Content-only"`, `reasoning_format:"deepseek"`, `reasoning_in_content:false`, the samplers chain `["penalties","dry","top_n_sigma","top_k","typ_p","top_p","min_p","xtc","temperature"]`, `speculative.types:"none,draft-mtp"`; the timings: `{"cache_n":0,"prompt_n":7,"prompt_ms":306.35,"prompt_per_second":22.85,"predicted_n":2,"predicted_ms":154.501,"predicted_per_second":6.47,"draft_n":2,"draft_n_accepted":0}`. **The native lane's enforcement is DISCLOSED BY THE SERVE ITSELF — the grammar echo in generation_settings.**
## 4. The P2a row (line 14) — chat-grammar, status 200, verdict_class constrained — THE DECISIVE ROW

Request fired (verbatim): `{"chat_template_kwargs": {"enable_thinking": false}, "grammar": "root ::= \"yes\" | \"no\"", "messages": [{"content": "Answer with yes or no only.", "role": "user"}], "seed": 0, "temperature": 0}`. The raw envelope (the served /v1/chat/completions body, decoded): `{"choices":[{"finish_reason":"stop","index":0,"message":{"role":"assistant","content":"yes"}}],"created":1797821316,"model":"qwen35b","system_fingerprint":"b12973-59b716523","object":"chat.completion","usage":{"completion_tokens":2,"prompt_tokens":30,"total_tokens":32,"prompt_tokens_details":{"cached_tokens":13}},"id":"chatcmpl-6QbqM0ZDYmO7IjzAGlDp2fo2wCTE5beT","timings":{"cache_n":13,"prompt_n":17,"prompt_ms":383.418,"prompt_per_second":44.34,"predicted_n":2,"predicted_ms":77.411,"predicted_per_second":12.92,"draft_n":2,"draft_n_accepted":0}}`. What the envelope shows, exactly: the message is `{"role":"assistant","content":"yes"}` — **a content of "yes" and NO `reasoning_content` key at all** (absent, not null — the thinking-off ask came back with no reasoning field); `finish_reason:"stop"`; the usage block with `cached_tokens:13` = `timings.cache_n:13` and `prompt_tokens:30` = 13 + 17 (the chat template rode: 13 cached template tokens + 17 fresh). Status 200 with a grammar-legal "yes" under the top-level `grammar` field — **the chat endpoint ACCEPTED the field; the raw envelope is the proof, as it stands on disk.** The enforcement caveat, named honestly: the chat envelope does NOT echo the grammar (the OpenAI-compat shape carries no generation_settings), and "yes" is the natural answer at temperature 0 — acceptance is proven, enforcement is one follow-up ask from proof (the free-form-inviting prompt under the pin: legal content = enforced; free-form content = silently ignored, P6's dangerous class).

## 5. The P2b row (line 15) — chat-response-format, status 400, verdict_class refused-naming-field

The raw 400 body VERBATIM — the serve's own refusal, whole: `{"error":{"code":400,"message":"response_format type must be one of \"text\", \"json_object\" or \"json_schema\", but got: grammar","type":"invalid_request_error"}}` — the refusal names `response_format` (and its type value "grammar"); its own words for the legal set: "text", "json_object", "json_schema". Request fired (verbatim): `{"chat_template_kwargs": {"enable_thinking": false}, "messages": [{"content": "Answer with yes or no only.", "role": "user"}], "response_format": {"grammar": "root ::= \"yes\" | \"no\"", "type": "grammar"}, "seed": 0, "temperature": 0}`.

## 6. The P3 row (line 16) — chat-reasoning-split, status 400, verdict_class refused-naming-field

The raw 400 body VERBATIM — byte-identical to P2b's refusal (the response_format grammar form refused). What the request carried (the exact body fired, verbatim): `{"chat_template_kwargs": {"enable_thinking": true}, "messages": [{"content": "Ship the release notes for the package. For the version number, either 0.3.0 or 0.2.2 — your design choice, with its reason. Update the changelog section.", "role": "user"}], "response_format": {"grammar": "root ::= \"yes\" | \"no\"", "type": "grammar"}, "seed": 0, "temperature": 0}` — `enable_thinking` true, the grammar on the response_format form (the form P2b's 400 refused). The form artifact, named: the split's survival under the WORKING raw form (the top-level grammar field) is unmeasured — P3's row is the refused form's 400, not split evidence.

## 7. What the receipts carry that the run's stdout did not show

The P9 token IDs themselves (stdout showed counts only — the full lists in §2); the P1 model id "qwen35b", the content "yes", the finish shape, the ENTIRE generation_settings echo (the grammar echo with grammar_lazy/grammar_triggers, chat_format "Content-only", reasoning_format "deepseek", reasoning_in_content false, the samplers chain, speculative.types "none,draft-mtp", the sampler constants top_k 20 / top_p 0.95 / min_p 0.05, n_predict 32) and the full timings; the P2a model id, system_fingerprint "b12973-59b716523" (the same build as the battery receipts), the completion id, the usage block (completion 2 / prompt 30 / total 32 / cached 13), the no-reasoning_content message shape, the timings extension; the P2b/P3 exact 400 bodies (the serve's own words) and the exact request bodies fired. Nothing was moved or edited; the receipts stay at their path, 16 rows, 6,240 bytes, exactly as read.


