<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — waves-fix

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-21T02:54:12Z |
| 2 | report | jikko | 2026-12-21T03:12:35Z |
## Reported by jikko — 2026-12-21T03:12:35Z

THE ACT — one build act, one patch, two files; all three ruled edits landed.

1. THE P3 PIN SWITCH (src/kepric_decomp/harness/waves.py, _p3_body): the grammar now rides the TOP-LEVEL "grammar" field (P2a's working form, exactly as p2a() composes it — "grammar": GRAMMAR beside the messages); the response_format {"type": "grammar", ...} form — the form the serve refuses at 400 — is gone from P3's ask. Everything else unchanged: probe.py's PROBE_TEXT as the user turn, enable_thinking true, temperature 0, seed 0.

2. THE P2C ADDITION (waves.py): the new composer _p2c_body() and the new public p2c() — the chat body with the top-level grammar (the same GRAMMAR constant), enable_thinking false, temperature 0, seed 0, the user turn SKY_TEXT = "Describe the sky in a sentence." (the ruled turn, byte-exact; the constant rides the CHAT_TEXT/COMPLETION_TEXT family). The verdict mapping stays the ruled set through the shared _verdict_of + _chat_legal: constrained = 200 + grammar-legal content (enforcement proven — the model wanted a sentence, the mask held it to yes/no) / other = 200 + free-form content (the field silently ignored, P6's dangerous class, the content riding raw verbatim in the row's raw) / refused-naming-field / transport / envelope. Five-field docstrings on both. The row: probe "P2c", form "chat-enforcement"; the print line follows the p2a/p2b pattern.

3. THE WAVE-ORDER UPDATE (waves()): the route now P9 (twelve) → P1 → P2a → P2b → P2c → P3; the gate widened rows[-3:] → rows[-4:] (auto-gated on any constrained among P1/P2a/P2b/P2c).

THE TESTS (tests/test_waves.py — all existing tests stay green):
- the P3 body fixture re-pinned (the top-level grammar, enable_thinking true, PROBE_TEXT), its wave index moved 15 → 16 (P2c now owns index 15);
- p2c's body fixture added at the bodies test (top-level grammar, SKY_TEXT, enable_thinking false);
- the new test_p2c_the_enforcement_verdicts: constrained on legal content / other on free-form content (the free-form sentence asserted inside the row's raw — the content riding raw verbatim) / transport / refused-naming-field;
- the gate test grown: the dead wave 12 P9 + P1/P2a/P2b/P2c (16 rows, no P3), the admitted tail P1/P2a/P2b/P2c/P3 (17 rows);
- the route-order test grown: five generation endpoints after the twelve tokenizes, bodies[15] the sky prompt thinking-off, bodies[16] PROBE_TEXT thinking-on; the shape test 17 rows / 17 receipt lines.

THE VERIFICATION (verbatim):
- pytest: 84 passed, 16 deselected in 0.20s (the 16 deselected are the walk/refire markers, deselected by the house addopts)
- ruff (uv run ruff check .): All checks passed!
- pyright (uv run pyright): 0 errors, 0 warnings, 0 informations
Zero ignores — none added; stdlib-only unchanged.

WHAT THE RE-FIRE WILL SHOW (the collaborator's hand — NO LIVE ASKS fired this run): the wave fires 12 P9 + P1 + P2a + P2b + P2c + P3-gated — 17 rows when any of the four raw lanes admits, 16 when none does. P3's ask no longer carries the 400-refused response_format form. P2c's row (P2c / chat-enforcement) is the enforcement read: constrained = the mask held the sentence-wanting model to yes/no; other with free-form content riding the raw = the field silently ignored (P6's dangerous class, the content named in the receipt verbatim).

FINDINGS FIXED IN-TURN (the stale doc fragments the ruled edits would have left false):
- _p3_body's Purpose: "(response_format grammar)" → "(top-level grammar)"; _p3's Purpose: "at the response_format grammar" → "at the top-level grammar";
- the module docstring: "P2a/P2b (the chat endpoint's two grammar-carrying candidate forms)" → the P2a/P2b/P2c phrasing;
- _admitted's docstring: "among the three" → "among the four"; waves()'s Purpose line names P2c in the route.

CHOICES NAMED (beyond the byte-exact ruled text): SKY_TEXT as the sky prompt's constant (the house _TEXT family); the row form label "chat-enforcement" (the probe's act, in the chat-grammar/chat-response-format dialect); provenance — the new surfaces carry "packet waves-fix, 2026-12-20", waves()'s provenance names both packets, the other touched surfaces keep their waves-build provenance lines.

NOT DONE: no live asks (the re-fire is the collaborator's hand, never mine); no other files touched — probe.py, serves.py, fires.py byte-identical (fires.py consumes loads/probe only, no waves dependency — checked before the patch); the ruled constants (GRAMMAR, PROBE_TEXT, the env-gated serve, SERVE_TIMEOUT) untouched.
