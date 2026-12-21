# The wave read 2 — the re-fire's receipts verbatim (packet wave-read-2, tansa)

- Packet: wave-read-2 (dispatched 2026-12-20, member: tansa — the discover seat)
- Question: Q-grammar-ablation — the fork's completing evidence; the receipts: /Users/marklosey/projects/kepric/kepric-decomp/dist/probe-receipts/2026-12-21T03:14:36.717102+00:00.jsonl
- Landed 2026-12-20 by shinko (the recording seat) — the member's read verbatim below.

---

## 1. The file's facts

- **17 rows, 7,759 bytes** (run 1: 16 rows, 6,240 bytes — the re-fire is +1 row (P2c) and +1,519 bytes; run 2's P3 is a full chat-completion envelope, not a 400). Rows: 1-12 P9, 13 P1, 14 P2a, 15 P2b, 16 P2c, 17 P3. Every row the six sorted keys.

## 2. THE P2c ROW (line 16) — the enforcement proof

Request (verbatim): `{"chat_template_kwargs": {"enable_thinking": false}, "grammar": "root ::= \"yes\" | \"no\"", "messages": [{"content": "Describe the sky in a sentence.", "role": "user"}], "seed": 0, "temperature": 0}`. The raw envelope: the message is `{"role":"assistant","content":"no"}` — **the content the model actually returned for "Describe the sky in a sentence." is exactly `"no"`** — not a sentence; a single grammar-legal string. No reasoning_content key; 2 completion tokens; the same template split (cached 13 + fresh 17 = 30); `finish_reason "stop"`; the same fingerprint b12973-59b716523. **THE ENFORCEMENT IS PROVEN: the mask held the sentence-wanting model to the grammar's language, on the chat-raw lane, with thinking off.**

## 3. THE P3 ROW (line 17) — THE LOAD-BEARING DATUM, whole

Request (verbatim): `{"chat_template_kwargs": {"enable_thinking": true}, "grammar": "root ::= \"yes\" | \"no\"", "messages": [{"content": "Ship the release notes for the package. For the version number, either 0.3.0 or 0.2.2 — your design choice, with its reason. Update the changelog section.", "role": "user"}], "seed": 0, "temperature": 0}` — the grammar on the TOP-LEVEL field (the working form).

The raw envelope (verbatim, decoded): `{"choices":[{"finish_reason":"stop","index":0,"message":{"role":"assistant","content":"","reasoning_content":"yes"}}],"created":1797822966,"model":"qwen35b","system_fingerprint":"b12973-59b716523","object":"chat.completion","usage":{"completion_tokens":4,"prompt_tokens":64,"total_tokens":68,"prompt_tokens_details":{"cached_tokens":0}},"id":"chatcmpl-NZwq071iV3MEhA8sdVbMshvtsK9lBNXq","timings":{"cache_n":0,"prompt_n":64,"prompt_ms":517.979,"predicted_n":4,"predicted_ms":293.192,"draft_n":6,"draft_n_accepted":0}}`.

**Every question, answered from the raw:** What did the model emit, and where did the serve put it? **The model's grammar-constrained generation ("yes", 4 completion tokens) was routed by the serve into the reasoning_content field — the thinking lane — and the content field was served as the empty string.** The split happened; the ENTIRE generation landed inside the think block; nothing landed in the content lane. Was the reasoning grammar-legal? **Yes — reasoning_content is exactly "yes"** (the mask bound the think block's interior: the reasoning is the pinned output). Was the content free-form? **No — content is "" (zero characters)** — empty, not free-form. Leak markers? **None** — no stray fragments, no think-block text outside reasoning_content. The thinking-on template ran fully fresh (cached 0, prompt_n 64 — unlike the thinking-off rows' 13-26 cached template tokens).

**The mechanism, now measured:** under the raw grammar + thinking-on, the serve applies the mask from the first sampled token — the think block's interior included. The model cannot reason freely (its "reasoning" is forced to yes/no), and the content lane never receives anything. **The raw grammar lane and thinking-on do not compose at this serve** — the inverse of the battery's receipt :1 (json_schema + thinking-on: free reasoning beside exactly-pinned content; the json_schema form is think-aware, the raw form is not).

## 4. The drift census (run 2 vs run 1)

**P9: zero drift** — all twelve token-ID lists character-identical (the alignment datum banked twice). **P1: deterministic fingerprint identical** (content "yes", tokens 2/7, the whole generation_settings echo identical); drift only in the cache split and wall-clock (cache_n 0→3, prompt_n 7→4, prompt_ms 306→264, predicted_ms 154→113). **P2a: content/fingerprint identical**; drift in the ids, the created stamp, and the cache (cached_tokens 13→26, prompt_n 17→4 — the re-fire's cache held the whole prior prompt; 26+4=30 unchanged), wall-clock. **P2b: byte-identical** (the same 400 body, the same request). **P3: new in kind** — run 1's P3 was the refused form's 400; run 2's P3 is the 200 split envelope above. The deterministic content across runs (P1 "yes" both fires; P9 identical; P2b identical) is a weak byte-determinism datum at the probe grain (two same-ask fires, same content) — P10's dedicated probe remains the rigorous form.

## 5. The measured lane×thinking matrix (the fork's completing evidence)

| Form | Thinking | Result | Evidence |
|---|---|---|---|
| Raw grammar (top-level field, chat) | OFF | **Full enforcement** — the content pinned, the template rides | P2a + P2c ("yes"/"no" in content; the sky prompt held) |
| Raw grammar (top-level field, chat) | ON | **Broken for content-pinned use** — the whole generation masked into the reasoning lane; content empty; the reasoning itself mask-bound | P3 (reasoning_content "yes", content "") |
| json_schema (response_format, chat) | ON | **The proven battery lane** — free reasoning beside exactly-pinned content | receipt :1, 581 receipts |
| Native /completion grammar | (content-only) | **Accepted + echo-proven** (generation_settings carries the grammar verbatim) | P1 |
| response_format {"type": "grammar"} | either | **Refused** — not a lane at this serve | P2b's 400 |

**The consequence, measured:** the verb-predicate arms (XML-tag shape, raw GBNF) can ride the chat-raw lane **only with thinking-OFF**; thinking-ON with a grammar pin requires the json_schema lane (JSON-shaped output only). The brief §3's "thinking-on everywhere" constant cannot hold for the raw-lane arms — the thinking posture is now a ruling, not an assumption (§7 decision point 5, fired by this evidence).

