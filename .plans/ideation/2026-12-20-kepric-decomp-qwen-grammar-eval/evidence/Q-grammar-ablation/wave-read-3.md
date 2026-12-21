# The wave read 3 — the third wave's receipts + the band file, verbatim (packet wave-read-3, tansa)

- Packet: wave-read-3 (dispatched 2026-12-21, member: tansa); the receipts: dist/probe-receipts/2026-12-21T04:56:56.250732+00:00.jsonl (35 rows, 27,973 bytes); the band: dist/harness-band.json (92 lines, 1,684 bytes).
- Landed 2026-12-21 by shinko — the member's read verbatim in the ledger (projected at reports/wave-read-3.md); the load-bearing findings here.

## P4 — the surprise resolved into an UNDISCRIMINATED pair, and the design consequence holds under both

The truncated rule's ask returned 200 with content exactly "yes" — a normal envelope, no error body, no grammar echo (the chat lane carries none). The two mechanisms cannot be discriminated by this row: (a) the parser compiled `root ::= "yes" | ε` and temp-0 argmax chose "yes"; (b) the malformed tail was silently dropped and the model answered the yes/no-inviting prompt unconstrained. Both paths yield "yes" here — the discriminator (a free-form-inviting prompt under the malformed grammar) was not this probe's ruled shape. **The consequence for B2's validation contract is identical under both readings: the serve does NOT reliably refuse malformed renders of this class — the client-side compile-check is load-bearing, never optional.** The survival ask held (200 constrained, the cache deepened 13→26): no per-serve damage. The operator card's "invalid grammar returns HTTP 400 (fail-closed by design)" is CONTRADICTED for this class at this serve — the card's claim holds for bad request FIELDS (P2b's 400), not for malformed GRAMMAR STRINGS on the chat-raw lane.

## P5 — counted repetition PROVEN at the content grain

Content exactly "n=000" — the {3} counted form held (n= plus exactly three digits), 6 completion tokens; the first accepted draft token in the chat corpus (draft_n 8 / accepted 1). The length-prefixed payload framing is available; suisen's tag_delimited default stands with the upgrade path proven.

## P6 pattern — a HANG class, not merely unmeasured

The pattern row: status null, raw the bare string "The read operation timed out" — a CLIENT-SIDE read timeout with no server body. The anchored ^[0-9]+$ schema consumed 302 seconds of wall (the neighbors' created stamps: anyOf 1797829115 → minItems 1797829417). The construct was anchored per the operator card's discipline and still hung: **pattern-bearing schemas are a hang class at this serve** — the re-fire question is a timeout-policy question, never a blind retry.

## P7 — the compile-tax signature's first read (the data on disk for the verdict stage)

Identical-three: predicted_ms 50.649 / 51.031 / 54.526 (mean 52.069; per-token ~26.0ms). Alternating-three: 60.384 / 63.502 / 158.787 (mean 94.224; per-token ~38.3ms — the "one"|"two" grammar the worst at 79.4ms/token, predicted_n 3). No first-ask signature on the prompt side (all six fully cached, prompt_ms flat 166-179); the tax rides the predicted window. Caveats carried: n=1 per cell; the drift mildly monotone across the block; row 33 (a yes/no repeat) already elevated — alternation itself, not only novelty, tracks the slowdown.

## THE P6 ANOMALY — named, never absorbed (the one open question the read surfaces)

Enum returned {"answer":"no"}; oneOf/anyOf returned {"choice":"a"}; array-of-strings/minItems returned a five-tag JSON array — JSON-shaped content, the constructs visibly binding. But **additionalProperties-false and required returned the IDENTICAL PROSE SENTENCE verbatim** ("The sky stretched overhead in a vast expanse of cerulean...") — not JSON-shaped — while both rows are classed constrained. Either those two schemas' constraints were silently dropped (the dangerous class P6 exists to catch — twice, identically, at temperature 0), or the module's legality check is loose for those two schema shapes (a fixture-level question). The deep construct-vs-content read is the verdict stage's; the anomaly is named here so it is never silently absorbed. The deterministic prose (two different schemas, one identical sentence) is itself a content-grain determinism datum.

## The band file verified whole + the minor facts

dist/harness-band.json in the ruled shape: runs (both 2026-12-18 stamps), join_grain "label-grain (pre-cure fire)", pairs {matched 162, a_only [], b_only []}, signal_deltas (all identical across fires; skips a=null the only asymmetry), **per_pair_diffs [] — empty, zero diffs** — traces carried (four count ops: 162/0/0/0). Minor facts carried: the serve's clock runs ~88s ahead of the receipts host (the created stamps vs the file mtime); the cache progression (13 → 60/64 at P3's thinking template → 13 → 26 onward); the P3 split row reconfirmed (content "" / reasoning_content "yes", cached 60).

