# The sizing-line mechanism — our own dispatch pre-flight, verified (packet sizing-line, rikai)

- Packet: sizing-line (dispatched 2026-12-21, member: rikai — the understand seat); the reflexive question: is our own dispatch pre-flight real measurement or a rubber stamp?
- Landed 2026-12-21 by shinko — the member's read rides the ledger whole (self-filed, projected at reports/sizing-line.md); the summary here — the verification leg of the collaborator's "are we decomposing our work?"

## The mechanism (cited)

The [sizing] line grades the dispatch's TASK FIELD ALONE — never the prompt. The seam: kepric_kiroku's dispatch op, the _sizing_gate calling check_effort(store, task, config=DecompConfig.cued()) — the cued preset, the TASK lane, max_p=2 frozen; the leg fires PRE-RECORD (a refusal appends nothing, the store untouched — FR-MEM-0029's class, amendment 125's enforcement seam). The observed literal ("0 work items counted (no list dialects counted)") is the verdict's found field at the empty inventory — measure.py's own render.

## The 0-counts explained

The route's task fields are single-sentence prose — no line-start numbering, no headers, no inline markers, no choices. Prose grounds to the empty inventory BY DESIGN ("the grammar counts list dialects, never prose shards"; "the empty inventory is a measurement, never an error"). The count is TRUE of the graded text and SILENT about the prompt: had build/b2-b3's five-section prompt been graded at cued, the numbered dialect would have counted ≥5 and the task lane would have REFUSED (5 > 2). FR-MEM-0045's hypothesis (2026-12-17, open) — "the pre-flight sizing scans the dispatch's task field only" — CONFIRMED at the code path.

## The verdict

## THE REFLEXIVE TEST, FIRED AT THE HAND (the collaborator, 2026-12-21 — the predicted behavior, confirmed live)

The demo (amendment 124's ruled invocation, the CLI at the source-tree editable):

```
uv run python -m kepric_decomp --cues "Do three things:
1) build the renderer
2) build the parse
3) write the ask file"
Expected: at most 2 work items per dispatch (the policy ceiling, max_p=2)
Found: 3 work items counted from numbered lines: build the renderer; build the parse; write the ask file
Next-action: decompose the dispatch into separate dispatches of one work item each, one at a time (the ceiling, max_p=2, is policy)
Exit: 1
```

THE GATE REFUSED THE RULING PARTY'S OWN FAT INSTRUCTION — the counted three, the found line naming them, the decomposition named in the next-action, exit 1 pre-record: the reflexive test's predicted behavior, confirmed byte-for-byte at the hand. The dogfooding verified in one command.

REAL measurement at the grain it grades (the full counting grammar, deterministic — no clock, no randomness, no environment read; the refusal branches live and battery-pinned); the grain is the ruled one at the law's letter (amendment 124: the gate fires over the task text; amendment 125: the [sizing] line IS the pre-flight) and NARROWER than the fat's residence at the intent: the prompt field — where the fat lives — is guarded only by the ask-ceiling (ASK_CEILING=3, the imperative-verb counter, additive+grandfathered, composed with the decomp gate). The prompt lane's measure-only posture is RULED (the birth's banked default: the prompt tier measures and never refuses — a veto is the consumer's policy); the coverage gap is the named, open friction (FR-MEM-0045 — the blind spot and its cure lane the record's own naming).

## The reflexive test's predicted behavior (cited)

A task field carrying a genuine line-broken counted list ("1) ... 2) ... 3) ..." at line starts) → counted (the [.)] class at measure.py:51) → 3 > max_p=2 → the dispatch REFUSES PRE-RECORD with the doctrine refusal (exit 1, the found line naming the three items, the next-action naming the decomposition). The honest edge: a ONE-LINE list ("do three things: 1) x 2) y 3) z", no line breaks) grounds to 0 (the numbered dialect needs line starts; the inline dialect counts the (1) form, never "1)"). THE GATE IS REAL: it would catch a fat TASK field; the prompt field is the named blind spot — the ask-ceiling its actual guard (build/b2-b3: prompt_asks 2 under the ceiling 3 over a five-section spec).

