# The renderer-design package — the B2/B3 naming + the dispatch envelope (packet renderer-design, suisen)

- Packet: renderer-design (dispatched 2026-12-21, member: suisen — the recommend seat)
- Landed 2026-12-21 by shinko — the member's package rides the ledger (self-filed, projected at reports/renderer-design.md); the ruled-form summary here.

## The act-statements, authored (the first words the names)

**B2 — renders.py:** "Renders the ratified registry into one static GBNF string per arm — the grammar as derived state (regenerated, never hand-edited; the registry the single mutation surface, the grammar never), deterministic given the registry bytes (the same registry renders the same grammar bytes — hashable, the grammar_hash provenance habit), the client-side compile-check at compose time (the serve does not reliably refuse a malformed render — P4's law; the renderer's structural self-validation, stdlib-only, load-bearing never optional), and no verb entering the grammar except through ratification — validates serves the ratified entries alone, the arm sets (B: GET, CHECK, MAKE, FIX · C: EXTRACT, VERIFY, DIFF, TRANSFORM · D: BISECT, FALSIFY, CORROBORATE) the renderer's ruled inputs selecting the registry's entries per arm, a missing ratification refusing loudly at the render."

**B3 — parses.py:** "Parses the served dispatch stream above the mask — the per-dispatch read validating what the rendered grammar guaranteed (the full schema, never the root shape alone: the wrapper pairs, the verb inside the arm's ratified set, the slots per the ruled valency in their ruled order, the payload alphabet's `</`-prefix exclusion), every residual refused loudly in the three-line Expected/Found/Next-action form — the third failure class (shape violations) receipted once as its own class, never a blind retry, never a silent null — a systematic pattern (the same class across rows) halting for judgment."

## The names

| Surface | Name | The reason |
|---|---|---|
| B2's module | `src/kepric_decomp/harness/renders.py` | the act's first word; the house's verb-module pattern (validates, crosses, fires, loads, waves) |
| B2's public surface | `renders(arm)` — the render function per arm | the arm sets the module's ruled data (the loads.py roster precedent); the registry served through validates; sha256[:12] the grammar_hash carried |
| B3's module | `src/kepric_decomp/harness/parses.py` | the act's first word; "the loud parse" the route's own named concept |
| B3's public surfaces | `parses(arm, content)`; `refuses(expected, found, next_action)` — the refusal builder PUBLIC (the texts the member-judgment surface at assess-refusal-texts; the third class's receipts mint here) | the private precedents stay private in their own modules |
| Entry commands | `python -m kepric_decomp.harness.renders` · `python -m kepric_decomp.harness.parses` | the house idiom (`raise SystemExit(main())`): the compose-time read (each arm rendered, the self-check fired, the hash printed — a malformed render refuses loudly, exit 1) and the offline check lane |
| Tests | `tests/test_renders.py`, `tests/test_parses.py` | the test_<module> inheritance; offline fixtures, no live asks |
| The ask file | `src/kepric_decomp/harness/arm-ask.md` | the strategy-ask.md precedent's `<lane>-ask.md` mapping; kebab-case; one file, the constant |
## The envelope ruling package

### (a) The wrapper — the bare `<dispatch>` wrapper, no attributes; the satellite tags CONFIRMED

The ruled envelope (the shape; B2's byte-exact layout is the build's, pinned by the hash):

```
root      ::= dispatch+
dispatch  ::= "\n<dispatch>\n" verb-op "\n</dispatch>"
verb-op   ::= the arm's ratified alternation (op-get | op-check | ... — the registry's entries in the arm's set)
op-get    ::= "<verb>GET</verb>\n" "<target>" safe-line "</target>\n" "<source_slice>\n" payload "\n</source_slice>"
safe-line ::= [^<\n]+
payload   ::= ([^<] | "<" [^/])*          <- the </-prefix exclusion, the ruling
```

The wrapper BARE (id and depends_on die with the DAG — B6); the satellite tags confirmed as the natural mapping: the ruled snake_case names as XML-style tags 1:1 — the directive slots (the bare role-words) single-line safe-line reads (the prompt-bloat bound); the `_slice` payload slots multi-line under the `</`-prefix exclusion; DIFF's slice_a before slice_b (the ruled order); every verb one directive + one payload (DIFF +1). The reasons: one delimiter class throughout; the dispatch is the ablation's UNIT (the gate's per-dispatch referee and the loud parse read the unit's extent from the wrapper); the corpus's tagless-satellite defect cured by construction (every slot wears its tag).

### (b) The cardinality — `dispatch+` (minimum one, unbounded)

The reasons: (1) the count is the model's own — the dispatch count is itself a signal (free-form's item count vs the grammar's dispatch count), unbounded keeps the counts comparable and adds no ceiling asymmetry (Arm A's count unbounded too); (2) a bound corrupts the count at the margin — dispatch{1,8} on a >8-item text forces bundle-or-lose: the grammar CAUSING the very bundling the ablation measures; (3) the lawful pair — the grammar pins the form, the GATE counts the items (the count bounds live at the gate: max_p=2, the task lane's refusal) — carrying a count into the grammar inverts the pair; (4) the corpus's no-ceiling defect is cured by the pair, not the grammar; (5) the operational cost priced elsewhere (the 300s timeout the degenerate emission's wall, deaths as data); (6) the minimum one closes the model-empty class on live returns (EOS mask-illegal until the grammar completes; the honest-zero case surfaces as a countable disagreement datum, never an ambiguous empty); (7) P5's proof keeps the upgrade path cheap for any future bound ruling — the default rides no speculation.

### (c) The arm ask — one system turn, arm-ask.md, the constant across A/B/C/D (Arm A carries it UNPINNED)

The authored ask: "You decompose dispatch texts. A dispatch text is an instruction bundle sent to a working agent. Read the text and decompose it into atomic, self-contained dispatches — one work item per dispatch, no dispatch referring to another dispatch's output. Emit as many dispatches as the text holds work items."

The reasons: (1) the ask carries the INTENT never the form — no tags, no verbs, no valency, no count (naming the verbs breaks the B-vs-C constant; naming the tags contaminates Arm A's free-form); (2) the completeness sentence serves the count signal (the dispatch count vs the gate's count the row-grain agreement); (3) Arm A carries the SAME ask unpinned — the A-vs-C composite collapses to the rendered grammar alone (one artifact), the confound named honestly at read time (A-vs-C read as the grammar's total effect under a fixed ask; the verb-class isolation lives in B-vs-C); (4) the refused alternative (the whole-execution Arm A) refused — it adds a THIRD variable (the ask shape) and makes SC4's read cross-intent; the honest cost named: the prior fire's whole-lane evidence was measured under the execution ask — under the decomposition ask Arm A is a new lane, SC4's prior lean weakens (carried openly — SC4 computed from the arms' own batteries); (5) the corpus's ask refused (the worker fiction, the DAG language, the compiler framing); (6) B5's plan toggle composes at render time — the ask unchanged by the toggle.

## The refused alternatives (compact; the full set rides the ledger's report)

Naming: renders PASSED (the tree's render family is the core's — _render_strategy the strategy renderer, Inventory.render the found line; neither a symbol named renders; the route's structure already ruled B2's act the render vocabulary — the gate validate-render, the step b2-renderer); parses PASSED ("the loud parse" the route's own concept; fires.py's _parse_of the silent private B3 cures; the arm lanes new surfaces, fires.py untouched); refuses fresh (three private builders, three names). Refused for B2: compiles (the corpus's GrammarCompiler — the cautionary shape, the Jinja2 dep; compilation the SERVE's act), composes (the route's structure verb), grammars (a noun), derives (the ruled ids are render-side). Refused for B3: extracts (the corpus's scavenging parser, R14), reads (generic; probe's _split_of blurs). Envelope: the attribute wrapper (the DAG), `<d>` (cryptic at the receipts' raw), wrapperless verb-op+ (the extent derived, not marked), a second delimiter class — refused; dispatch{1,8} / dispatch* / any bound — refused (the count corrupted at the margin; the empty conflation; the referee inversion); the corpus's ask / the form-carrying ask / the whole-execution Arm A — refused with the SC4-prior cost named honestly.

## The stray-file check

All five probable names absent (renders.py, parses.py, test_renders.py, test_parses.py, arm-ask.md) — the refusals the evidence; the harness inventory as found carries no render/parse module, no arm-ask file; the registry live with the eleven ratified entries (SYNTHESIZE absent).

## The honest boundary

The byte-exact render layout and the refusal texts' wordings are the build's (judged at their gates: validate-render, parse-loud, assess-refusal-texts). The arm ordering at the fire is B7's (P7's compile-tax finding carried). The band sizes and the timeout are §7's ruling points. The ≤8-dispatch framing: no tree record names a ≤8 law at the pinned-output lane — and the bound's refusal stands on the measurement reasoning regardless (the house's count disciplines, wherever they govern, are gate-side bounds the grammar does not carry — posture 1, the lawful pair).

*The package rides the ledger whole (the report event, projected at reports/renderer-design.md); the tree untouched — the ruling party rules the package, jikko builds on the ruling.*

