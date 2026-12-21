# The P6 anomaly settled — no anomaly: a quoting artifact (packet p6-anomaly, rikai)

- Packet: p6-anomaly (dispatched 2026-12-21, member: rikai — the understand seat)
- Question: Q-grammar-ablation — rows 22/25 of the third wave (prose classed constrained): the serve's silently-dropped class vs the module's loose check vs no anomaly
- Landed 2026-12-21 by shinko — the member's read verbatim in the ledger (projected at reports/p6-anomaly.md); the finding here.

## The root cause: (b) NO ANOMALY

The content of both rows is a JSON object whose value is the sentence — not bare prose. Row 22 (additionalProperties-false), byte-exact: `{"answer":"The sky stretched overhead in a vast expanse of cerulean, streaked with wisps of cirrus clouds catching the golden light of the late afternoon sun."}`; row 25 (required): byte-identical. The earlier read (wave-read-3's §"The P6 anomaly") quoted the content's INNER VALUE as the whole content — a quoting artifact, now corrected on the record. The serve honored both constructs: row 22's object carries exactly the one declared property (satisfying additionalProperties:false); row 25's carries the required answer key. The battery corroborates enforcement throughout (enum bound "no" against the prompt's pull; oneOf/anyOf bound; the arrays held; pattern a transport death, not a refusal). _json_legal correctly returns True (the code trace: waves.py:408-427 — the content parses, isinstance dict); the fixture pinned exactly this shape from the start (test_waves.py:465-467, 487-491); the verdict "constrained" stands on both rows.

## Why the sentences are identical — the mechanism

The two schemas differ only in constructs that bind the object's KEY SET and KEY PRESENCE — neither touches the answer string's value (both declare {"answer": {"type": "string"}} only). The prompt identical, the decode greedy (temp 0 seed 0): both masks admit the same highest-probability continuation, so the free string value decodes identically inside the same conformant wrapper — 38 tokens, byte-identical. The battery's signature throughout: where the construct leaves the value free, the free value repeats (22=25, 24=29, 26=27); where the construct binds the value, the output obeys it (21 "no").

## The consequences (real, carried forward)

- **B3's design input (the load-bearing consequence):** the mask guaranteed the FULL SCHEMA (key set / required presence, carried verbatim in the request); the current check validated only the ROOT SHAPE (isinstance parsed dict). A serve that enforced only "must be a JSON object" while ignoring additionalProperties/required would ALSO class constrained on these very rows — the loud parse's contract ("validate what the mask guaranteed") is wider than the current check's surface by exactly these constructs: the parse must validate the parsed content against the request's schema, not the root shape alone.
- **The named floor:** schema-validating the output certifies the OUTPUT'S CONFORMANCE, not the MASK'S REJECTION POWER — P6 fires no deliberately-violating probe, so mask-rejection remains unmeasured by design, a fact carried openly.
- **The fallback lane's expressible space:** no converter limit for additionalProperties-false or required (both converted, 200, conformant output); all nine constructs accepted (zero refused-naming-field rows); pattern's expressibility stands unmeasured by this run (the transport death — a re-run datum).

*The correction to wave-read-3's anomaly section rides this record: the dangerous class did NOT fire; the deterministic prose is the greedy-decode signature, itself a content-grain determinism datum (two different schemas, one identical value, two separate asks).*
