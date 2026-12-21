<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — ablation-understanding

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-21T00:35:06Z |
| 2 | report | rikai | 2026-12-21T00:46:45Z |
## Reported by rikai — 2026-12-21T00:46:45Z

Read-only held: nothing written, nothing edited. The mechanism analysis rides the evidence file whole (landed by the facilitator at evidence/Q-grammar-ablation/mechanism-analysis.md); the findings in brief:

THE GRAMMAR-CARRYING LANE (§1): exactly one lane is proven at our serve — response_format json_schema on /v1/chat/completions, receipt-proven end-to-end by the 581 asks (model_empties 0 in all six cells). Its constraint is structural: json_schema carries only JSON-shaped constraints; the verb-predicate shape is XML-tag text — a JSON Schema cannot express it. The native /completion grammar field (the corpus's lane) is documented llama.cpp API but exercised by NOTHING on this tree — our fire proved the chat endpoint, not /completion. A raw grammar field on the chat endpoint is probe-only. Four lanes decomposed: one proven, one per-process (unusable for per-arm switching without confounding serve state), two probe-only. This is THE design-fork question, and it is probe-settled, not doc-settled.

THE "DYNAMIC GRAMMAR" DECOMPOSITION (§2): the corpus's "mutation" is static alternation inside a fixed GBNF — verb-operation ::= extract-op | verify-op | ... is a fixed rule; the model's verb choice selects a branch; nothing mutates at generation time. What is genuinely per-request is the grammar STRING (row-level composition). The renderer's true mechanism follows: a pure function, ratified registry → one static GBNF per arm, deterministic and hashable (the grammar_hash habit adoptable), regenerated never hand-edited; the registry is the single mutation surface.

THE LOUD PARSE (§3): root cause of the silence — the parse was built on "the parse cannot fail inside the pin" (mechanism-read.md:54), the unreachable-branch pattern; the hole: if the pin silently fails to apply, the parse swallows exactly the failure it was built to never see. Cost at the arm grain, priced: three mechanisms (transport death, model-empty, shape violation) collapse into two signals, and the rework loop would burn three live serve asks per row on a systematic parse defect then report it as model-emptiness. The payload problem: safe-text's </ hole is a construction-level refutation (no run needed); the three framing mechanisms (excluded delimiters, escaped payloads, length-prefixed) analyzed with their costs; the invariant: the parse validates what the mask guaranteed, loud on any residual.

THE THINKING + GRAMMAR INTERACTION (§4): receipt :1 is decisive — free-prose reasoning_content beside exactly-pinned JSON content: the mask binds ONLY the content lane; the serve implements think-block-aware grammar application (the probe falsified both pre-probe predictions). The <plan> scratchpad is an in-band duplicate of the reasoning lane the serve already runs out-of-band — the plan-vs-no-plan arm measures whether the duplicate adds anything over thinking-on, at measured token cost. Bonus datum: the pin silently cleans the unpinned lane's leak class (stray </thinking> fragments — receipt :25).

THE NOISE BAND (§5): the pairing key is (run, family, label, ordinal, lane, attempt); the pre-cure defect root-caused (label-only keys collapsed 37 rows to 9 stores); the cure (label#ordinal) makes cross-run pairing exact; the gate's verdicts provably do not vary (deterministic, computed at load) — what varies is serve-side (wall time, KV-cache state, transport health). The stop condition becomes computable: per-signal run-to-run deltas as the band, per-ask diffs at the paired key. The raw material is complete on disk; no instrument computes it yet.

THE ARM MECHANICS (§6): the improves predicate generalizes unchanged — strict improvement on the primary signal + no disjoint Wilson-bounded worsening on the guard rails, missing data returning None never a verdict. B-vs-C is the one-variable contrast; A-vs-C confounds; the matched-row join is what makes any contrast clean. Improves means counted_items, purity, agreement — never token/step economy.

THE GATE AS REFEREE (§7): the lane is a config choice inherited from the row's source field; counted_items is the atomicity measure at the gate's grain (a well-formed single-verb dispatch counts ≤ max_p; a fat one counts high and refuses on the task lane with the count as evidence); the per-dispatch join is the per-row join one grain down — the verdict mapping is the contract on both sides; the wiring is the only gap.

THE WINDOW (§8): the heaviest row leaves 134,428 tokens of headroom — the window is nowhere near binding; what binds is the 300s timeout (≈17,459 completion tokens at the measured 58.2 tok/s; a full-window prompt would eat ≈180s of prefill alone). Two covariates named for any timing read: draft-accelerated TPS (speculative decoding) and the 346-token KV-cached system prefix. The composition law: real corpus material, composed at load, measured at the serve, never padded; FR-MEM-0023's token weight is unmeasured (its ~1M bound is the census's record) — large bands price at the serve, never converted from bytes.

THE PRE-FLIGHT PROBE LIST: eleven probes (P1-P11), each with the question, the cheapest ask, and what the answer decides — the lane probes (P1/P2: /completion grammar field; raw grammar on the chat endpoint, both candidate forms) are the design-fork settlers; P3 (does the raw lane preserve the reasoning split under thinking) keys the plan arm; P4-P8 bound the renderer, the payload framing, the converter dialect, compile caching, the default generation bound; P9-P11 the tokenizer alignment, byte-grain determinism, and the served window.

THE HONEST BOUNDARY: eight items — the web documentation lane was not exercisable from this seat (every doc citation is the tree's own record; the exact API surface at this build is probe-settled); the serve's live state is an archive not a probe; the model file and server config live server-side; the mask's internals are behavioral-only; exactly one grammar was ever exercised (not one arm datum exists); the corpus's code never ran; the cross-run diff was not computed (the owed instrument); the window's number is ruled, not receipted.
