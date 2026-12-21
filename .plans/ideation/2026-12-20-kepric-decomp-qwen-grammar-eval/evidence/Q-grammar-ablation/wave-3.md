# The third wave — the lane contracts measured (run 2026-12-21T04:56:56.250732+00:00, the collaborator's hand)

- The instrument: waves.py with p4/p5/p6/p7 (packet probe-contracts); the receipts: dist/probe-receipts/2026-12-21T04:56:56.250732+00:00.jsonl (35 rows).
- The two earlier outputs in the collaborator's paste (runs 02:47:07 and 03:14:36) are the scrollback of the two already-landed runs (wave-fired.md, wave-refired.md) — no new data there; the new run is 04:56:56.

## The new rows (verbatim from the run's close-out)

```
P4 chat-invalid-grammar status=200 verdict=other
P4 chat-survival status=200 verdict=constrained
P5 chat-counted status=200 verdict=constrained
P6 enum status=200 verdict=constrained
P6 additionalProperties-false status=200 verdict=constrained
P6 nested-object status=200 verdict=constrained
P6 array-of-strings status=200 verdict=constrained
P6 required status=200 verdict=constrained
P6 oneOf status=200 verdict=constrained
P6 anyOf status=200 verdict=constrained
P6 pattern status=None verdict=transport
P6 minItems status=200 verdict=constrained
P7 chat-identical status=200 verdict=constrained (x3)
P7 chat-alternating status=200 verdict=constrained (x3)
```

(The P9 twelve, P1/P2a/P2b/P2c/P3 rows unchanged from the prior runs — the P9 datum banked a third time, zero drift.)

## The reading (shinko)

- **P4 — THE SURPRISE: the malformed grammar returned 200, not 400.** The operator card's "invalid grammar returns HTTP 400 (fail-closed by design)" did NOT fire for the truncated rule (`root ::= "yes" | ` — the trailing pipe): the serve accepted the ask, returned 200 with a not-yes/no-legal content (verdict other — jikko's ruled dangerous class). The hypothesis (the raw read settles it): the GBNF parser accepts a trailing alternation as an EMPTY alternative (epsilon) — the grammar compiles as "yes" or nothing, and the model emitted the empty-or-free side. **The design consequence for B2's validation contract: the serve does NOT reliably refuse malformed renders of this class — the client-side compile-check (or the render's own completeness validation) is load-bearing, never optional.** The survival ask held (200 constrained): the serve survived — no per-serve damage.

- **P5 — COUNTED REPETITION SUPPORTED.** `root ::= "n=" [0-9]{3}` accepted (200) and the content held to n=DDD (constrained). The {n} counted form works in this serve's GBNF dialect — the length-prefixed payload framing is AVAILABLE; suisen's tag_delimited default stands, the upgrade path through the amendment lane proven lawful and cheap.

- **P6 — the fallback lane is highly expressive: 8/9 clean.** enum, additionalProperties-false, nested-object, array-of-strings, required, oneOf, anyOf, minItems all constrained — the json_schema converter handles the full ruled battery. **pattern: a transport death** (status=None — the anchored ^[0-9]+$ ask died in transport; a death is data, receipted; the construct unmeasured until a re-fire; the card's "anchor every pattern" was honored — the death is not a refusal).

- **P7 — the compile-tax data is on disk.** All six asks green (identical x3, alternating x3); the timings ride the receipts' raw — B7/B8's read (the diff of the two distributions) is the verdict stage's.
