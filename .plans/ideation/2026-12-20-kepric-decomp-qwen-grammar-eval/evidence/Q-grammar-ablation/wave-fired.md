# The wave fired — the lane-probe receipts, run 2026-12-21T02:47:07.611455+00:00 (the collaborator's hand, the firing shell)

- The firing hand: the collaborator's shell (the 2026-12-18 fire precedent — the wave fires at the hand that carries the serve env; FR-MEM-0056 stays open for the pack's triage).
- The run id: 2026-12-21T02:47:07.611455+00:00; the receipts: /Users/marklosey/projects/kepric/kepric-decomp/dist/probe-receipts/2026-12-21T02:47:07.611455+00:00.jsonl (16 rows: 12 P9 + P1 + P2a + P2b + P3-gated).
- The verbatim run output (the collaborator's terminal, pasted whole):

```
direnv: loading ~/projects/kepric/kepric-decomp/.envrc
direnv: export +BRAVE_API_KEY +CONTEXT7_API_KEY +LLAMACPP_BASE_URL ~ASI_ONE_API_KEY
(kepric-decomp) marklosey@Mac kepric-decomp % uv run python -m kepric_decomp.harness.waves
P9 GET count=1 verdict=constrained
P9 CHECK count=1 verdict=constrained
P9 MAKE count=1 verdict=constrained
P9 FIX count=1 verdict=constrained
P9 EXTRACT count=2 verdict=constrained
P9 VERIFY count=1 verdict=constrained
P9 DIFF count=1 verdict=constrained
P9 TRANSFORM count=2 verdict=constrained
P9 BISECT count=3 verdict=constrained
P9 FALSIFY count=3 verdict=constrained
P9 CORROBORATE count=4 verdict=constrained
P9 SYNTHESIZE count=5 verdict=constrained
P1 completion-grammar status=200 verdict=constrained
P2a chat-grammar status=200 verdict=constrained
P2b chat-response-format status=400 verdict=refused-naming-field
P3 chat-reasoning-split reasoning=False both=False legal=False verdict=refused-naming-field
run: 2026-12-21T02:47:07.611455+00:00
receipts: /Users/marklosey/projects/kepric/kepric-decomp/dist/probe-receipts/2026-12-21T02:47:07.611455+00:00.jsonl
```

## The reading (shinko, the recording seat)

**THE P9 ALIGNMENT DATUM (banked — rule-arm-d's entry evidence):** single-token — GET, CHECK, MAKE, FIX (Arm B, all four), VERIFY, DIFF; multi-token — EXTRACT (2), TRANSFORM (2), BISECT (3), FALSIFY (3), CORROBORATE (4), SYNTHESIZE (5). The confound, named for the arm design: verb class correlates with token length at this serve — Arm B (high-polysemy) is entirely single-token, Arm C (low-polysemy) is mixed (2/2), Arm D (rare) is entirely multi-token. The corpus's R31 hypothesis (single-token verbs behave differently) now has a measured precondition, and the B-vs-C contrast carries a token-length covariate the design must reckon with.

**THE FORK EVIDENCE:** P1 constrained at 200 — the native /completion grammar field EXISTS and carries the grammar. P2a constrained at 200 — **the chat endpoint accepts a TOP-LEVEL GRAMMAR FIELD: the raw-GBNF lane rides the chat endpoint with the chat template and thinking lane intact.** P2b refused at 400 — the response_format {"type": "grammar"} form is NOT a lane at this serve (the 400 names the field; the body rides the receipts' raw).

**THE P3 FORM ARTIFACT (named honestly — not split evidence):** the auto-gate admitted (P1/P2a constrained), and P3 fired — but with the response_format grammar form (the build's implicit-carrier choice #1), the very form P2b just refused at 400. P3's row (reasoning=False, both=False, legal=False, refused-naming-field) is a form artifact: the split's survival under the WORKING raw form (the top-level grammar field) is UNMEASURED — one form fix (P3's pin switched to the P2a form) and one re-fire away. The fork's lane question is settled by P2a regardless; the split question rides the fix.

**The settlement logic, applied (brief §1):** "P2 admits a chat-endpoint raw form" — YES (P2a, the top-level grammar field, 200 constrained). The full chat-raw settlement ("thinking-on intact") awaits the P3 re-fire on the working form; the lane evidence itself is on disk.
