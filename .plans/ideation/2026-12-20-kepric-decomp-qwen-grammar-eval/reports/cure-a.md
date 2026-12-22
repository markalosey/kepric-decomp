<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — cure-a

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-22T16:26:01Z |
| 2 | report | jikko | 2026-12-22T16:51:21Z |
## Reported by jikko — 2026-12-22T16:51:21Z

THE HEAD CURE LANDED — parses.py + its fixtures, the checks green (jikko, 2026-12-22).

THE BUILD (src/kepric_decomp/harness/parses.py, 684 -> 764 lines):
- _opener_at (new, line 468): the dispatch opener at the cursor — the stream's start alone carrying the head's two forms (the full "\n<dispatch>\n" OR the measured stripped "<dispatch>\n"), the full opener alone beyond it (the mid-stream separators exact).
- The dispatch loop (line 634 on): stream_start = not plan — the stripped head tolerated at the content's byte 0 alone; the mid-stream separators exact (a bare second <dispatch> refuses; the post-plan first dispatch demands its full separator — the measured C+plan completions carry it, the first-fire evidence's "the separation newlines stand").
- The plan head (line 575): plan_head — "\n<plan>\n" OR "<plan>\n" at byte 0, the block consumed from whichever matched.
- The plan=False guard (line 614): both head forms refused.
- The refusal texts: the mid-stream message byte-unchanged (the residue fixture's pin holds); the head-position message names both forms + the boundary (the serve's strip, 172/172).
- The docstrings: the module + parses carry the boundary paragraph + the cure-a provenance; _opener_at five-field whole.

THE FIXTURES (tests/test_parses.py, 391 -> 521 lines): 7 new tests — the four receipt heads byte-exact, each pinned by a startswith assert and parsing clean (the FIX head "<defect>R-1:" completed defect->location_slice; the CHECK head "<condition" completed condition->subject_slice; the two <plan> heads at arm C — the C+plan cell — with EXTRACT dispatches, the plan text completed past the receipt's truncation); the both-forms regression (both cells: the full and stripped heads parse at the no-plan and plan cells); the bare-second dispatch refusing (the mid-stream separator exact); the plan=False stripped plan head refusing. The module docstring's Purpose + Provenance updated for the cure.

THE VERIFICATION (verbatim): pytest: 152 passed, 16 deselected in 0.54s (was 145 — +7 fixtures) · ruff: All checks passed! · pyright: 0 errors, 0 warnings, 0 informations.

FINDINGS FIXED IN-TURN: one pyright finding at the loop's landing (the else-branch's expected carried a stray trailing comma — a tuple, not a str) — fixed the same turn, zero findings at the close. The patch lane's frictions resolved against the file's true bytes (the tool applies each hunk at its stated position in the evolving file; the refusal-message strings carry the wrapper forms as double-backslash notation while the code lines carry real newline escapes) — no ignores anywhere.

NOT DONE: renders.py, the registry, the hashes — untouched (the grammar stands); the demo stream unchanged (the full head still legal at byte 0); NO LIVE ASKS — nothing fired.
