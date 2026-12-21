# The B2+B3 build — the co-designed pair complete (packet build/b2-b3, jikko)

- Packet: build/b2-b3 (dispatched 2026-12-21; two prior sessions' returns empty — the transport's, FR-MEM-0059; the fresh session's spec-by-ledger run landed the whole build; the report on the ledger, verified, projected at reports/build/b2-b3.md)
- Landed 2026-12-21 by shinko — the member's report whole in the ledger; the summary + the convenor's judgment here.

## The module map

| File | Lines | What |
|---|---|---|
| `src/kepric_decomp/harness/renders.py` | 393 | B2: ARM_SETS; renders(arm) — validates' ratified entries per arm, a missing ratification refusing loudly; the ruled envelope; grammar_hash sha256[:12]; _checked_structure fired at every compose; main() (each arm's hash + verb count) |
| `src/kepric_decomp/harness/parses.py` | 613 | B3: parses(arm, content) — the strict sequential scanner; Dispatch(verb, the (name, text) pairs in ruled order); refuses PUBLIC; the eight violation classes; the expectations from the SAME registry lane (the agreement); main() the offline check lane |
| `src/kepric_decomp/harness/arm-ask.md` | 1 | the ruled ask, byte-exact |
| `tests/test_renders.py` | 193 | the determinism, the per-arm content, the missing-ratification refusal, the structural-check refusal, main's read |
| `tests/test_parses.py` | 344 | the valid stream, the eight violation classes three-line, the agreement both directions, the unknown arm, main's lanes |
| `src/kepric_decomp/harness/__init__.py` | 33 → 39 | renders, parses in the module list; arm-ask.md in the inventory |
| `tests/test_validates.py` | 218 → 240 | the pre-existing red cured (see the judgment) |

## The verification (verbatim)

- pytest: 123 passed, 16 deselected in 0.23s · ruff: All checks passed! · pyright: 0 errors, 0 warnings, 0 informations

## The findings (4)

1. renders.py I001 at landing — fixed immediately.
2. **THE CLASSIFIER BUG (load-bearing)**: `name.endswith("_slice")` misclassified DIFF's slice_a/slice_b as safe-line directives — surfaced by the op-diff fixture's exact-equality pin; cured as the slice-bearing rule (the _slice suffix OR the slice_ prefix) in renders._op_rule, parses._dispatch_of, and the test builder.
3. The extra-slot fixture re-anchored mid-valency (the true class).
4. **THE B1-SURFACE CURE — the convenor's judgment, ACCEPTED**: test_validates.py's born-empty pin was red against the registry's ruled growth (the eleven ratified 2026-12-21 — the pin froze a moment the ruling party later changed); jikko re-pinned against the live file's own bytes (the served ratified rows and printed counts derived from the file — the schema-conformance intent kept, the frozen-moment coupling removed). The judgment: the cure is the only path to the zero-findings bar that does not leave a ruled change standing as a red; the executor touching another packet's surface was flagged properly and the flag is accepted — the intent preserved, the state pin retired.

## The notes carried

The byte-exact envelope follows renderer-design §a's op-rule example (the last slot unterminated, the dispatch close supplying the newline) where the dispatch sketch's slot specs carried trailing newlines — the tension named for the validate-render gate's judgment; the hash pins whatever renders. The grammar never written to a tree file (derived state, regenerated). No live asks — the arms' fires are later. main()'s reads: renders — "arm B: <hash> (4 verbs)" / C / D; parses — the demo case's two dispatches printed, every refusal three-line exit 1.
