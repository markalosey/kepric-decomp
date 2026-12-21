# The waves fix — the P3 pin switched, the enforcement probe added (packet waves-fix, jikko)

- Packet: waves-fix (dispatched 2026-12-20, member: jikko — the execute seat; one build act, the ask-ceiling's one-primary-act shape after the four-ask dispatch refused)
- Question: Q-grammar-ablation — the follow-up wave's instrument; the fork's two open measurements (the enforcement proof, the P3 split) ride this fix
- Landed 2026-12-20 by shinko (the recording seat) — the member's build report below (also projected at reports/waves-fix.md).

## The module map (files touched, the diff shape)

**`src/kepric_decomp/harness/waves.py`** (533 → 580 lines, 9 hunks):
1. **The P3 pin switch** — `_p3_body()`: the grammar now rides the top-level `"grammar"` field (P2a's working form, exactly as `p2a()` composes it); the 400-refused response_format form is gone from P3's ask. Everything else unchanged: PROBE_TEXT, enable_thinking true, temperature 0, seed 0.
2. **The P2c addition** — new `_p2c_body()` + public `p2c()`: the chat body with the top-level grammar (the same GRAMMAR constant), enable_thinking false, temperature 0, seed 0, the user turn `SKY_TEXT = "Describe the sky in a sentence."` (byte-exact the ruled turn). The verdict mapping stays the ruled set through the shared `_verdict_of` + `_chat_legal` — constrained (enforcement proven) / other (free-form content, the field silently ignored, P6's dangerous class, the content riding raw verbatim) / refused-naming-field / transport / envelope. Five-field docstrings on both; the row: probe `P2c`, form `chat-enforcement`.
3. **The wave-order update** — `waves()`: P9 (twelve) → P1 → P2a → P2b → P2c → P3; the gate widened to any constrained among P1/P2a/P2b/P2c.

**`tests/test_waves.py`** (294 → 331 lines, 7 hunks): the P3 body fixture re-pinned (top-level grammar); p2c's body fixture (sky prompt, thinking-off); the new `test_p2c_the_enforcement_verdicts` (constrained / other-with-raw-verbatim / transport / refused-naming-field); the gate test grown; the route-order test grown (five generation endpoints); the shape test 17 rows / 17 lines.

## The verification (verbatim)

- **pytest**: `84 passed, 16 deselected in 0.20s` — all existing tests green, the new test green (the 16 deselected are the walk/refire markers, the house addopts)
- **ruff**: `All checks passed!`
- **pyright**: `0 errors, 0 warnings, 0 informations`

Zero ignores (none added); stdlib-only unchanged. Three patch-application count-checksum refusals corrected in-turn before the clean apply.

## What the re-fire will show

12 P9 + P1 + P2a + P2b + P2c + P3-gated — **17 rows when any of the four raw lanes admits, 16 when none does**. P3's ask no longer carries the 400-refused form. P2c's row (`P2c / chat-enforcement`) is the enforcement read: constrained = the mask held the sentence-wanting model to yes/no (enforcement PROVEN); other with free-form content in the raw = the field silently ignored (P6's dangerous class). P3's row is then the true split read: reasoning_content AND content both returning, the content grammar-legal — thinking under the raw pin.

Stale doc fragments the edits would have left false were corrected in-turn; choices beyond the byte-exact ruled text named (SKY_TEXT the house _TEXT family, the form label chat-enforcement, provenance lines). No live asks; no other files touched (probe.py, serves.py, fires.py byte-identical).

