# The route composition — Q-grammar-ablation, the design chain's closing leg (route composition)

- Packet: ablation-composition (dispatched 2026-12-20, member: keikaku — the plan seat)
- Question: Q-grammar-ablation — the composition leg (amendment 12's chain closes here: discover → understand → synthesize → route composition)
- Landed 2026-12-20 by shinko — the composition APPLIED to the route record (the stages, gates, and increments live in the store's junro.json, queryable at `query route --field structure` / `--field gates`); this evidence file carries the composition note, the step verifications (the check details the route record's lean step schema does not carry), the checkpoint map, the stop-computation plan, and the application notes.

## The composition note (keikaku, verbatim)

This is the spec-to-plan handoff from the synthesis brief (§0–§9, read whole, 193 lines), composed onto the executing route `qwen-grammar-eval`. The brief is the sole spec: nothing designed, nothing ruled ahead of data — the eight §7 decision points ride as collaborator-ruling gates with their firing evidence named as entry conditions, per the composition-posture ruling (2026-12-20). B6 (the DAG validation) is NOT carried, per §2's synthesis call. Every stage, gate, and increment traces to a brief section, cited inline. All ids follow the naming law (first word of the act-statement). Nothing was written — READ-ONLY; the deliverable is the composition.

## The applied structure (summary; the full records at the store)

- **5 stages**: preflight → build → ratify → fire → verdict (each with its purpose and entry condition, verbatim as composed, at the route record).
- **18 gates**: fork-lane (collaborator-ruling, the fork's settlement) · validate-render, parse-loud, check-registry-schema, check-band-instrument, check-toggle, check-join (deterministic-check) · assess-refusal-texts, assess-arm-form, assess-sc (assessment) · rule-band-sizes, rule-full-window, rule-lane-thinking, rule-arm-d, rule-synthesize-standing, rule-tps, rule-plan-lane, rule-canary (the eight §7 checkpoint gates, collaborator-ruling, each carrying its entry evidence as the first condition).
- **15 increments**: probe-fork, probe-contracts, probe-serve (preflight) · build/b1, build/b8, build/b2, build/b3, build/b4, build/b5, build/b7 (build) · ratify-verbs (ratify) · fire-arms (fire) · verdict-read (verdict).

## The step verifications (keikaku's check details — the route record carries the lean schema {id, member|tool, executor, verification-kind}; the details ride here)

### probe-fork (owner moho, gate fork-lane)

- fire-p1 (moho, deterministic, gate): One POST to /completion with the trivial GBNF pin; the receipt records status + content; "constrained 200 vs 400 naming the unknown field" — the refusal IS the answer.
- fire-p2 (moho, deterministic, gate): Two one-shot POSTs to the chat endpoint, one per candidate form; receipts record accept/refuse per form.
- fire-p3 (moho, deterministic, gate): Only on a raw lane admitted: one pinned ask at the tiny PROBE_TEXT, enable_thinking true; the receipt records the reasoning_content/content split and content legality.
- settle-fork (shinko, semantic, assessment): The fork-lane gate closes on the three receipts — the lane ruled, never assumed (member judgment at the gate).
### probe-contracts (owner moho, gate fork-lane)

- fire-p4 (moho, deterministic, gate): One POST with a broken grammar, then one valid ask confirming the serve survived; the receipt pair records the refusal class (per-request 4xx vs per-serve 5xx) — re-targets the proven lane's invalid-schema surface if the raw lane died.
- fire-p5 (moho, deterministic, gate): One request with root ::= "n=" [0-9]{3}; the receipt records whether counted repetition is accepted.
- fire-p6 (moho, deterministic, gate): A small battery of one-shot pinned asks, one JSON Schema construct each; receipts record clean vs error vs silently-unconstrained (the dangerous class).
- fire-p7 (moho, deterministic, gate): Pairs of identical-grammar vs alternating-grammar asks at a fixed tiny prompt; the timing distributions' diff is receipted — B7's ordering and B8's first-ask treatment read it.

### probe-serve (owner moho, gate fork-lane)

- fire-p9 (moho, deterministic, gate): The serve's tokenize/encode surface over the candidate verb strings — zero generation cost; the datum sorts registry candidates before any battery ask; fires first among this wave.
- fire-p8 (moho, deterministic, gate): One unpinned long ask; the receipt records finish_reason + totals (+ props if exposed) — the completion-reserve term and the rework trigger's reachability.
- fire-p10 (moho, deterministic, gate): The pinned ask fired twice under temperature 0 seed 0; the content bytes diffed — byte-identical vs differing fixes B8's interpretation.
- fire-p11 (moho, deterministic, gate): The props read or one long-context ask past a probe threshold; the served n_ctx re-earned as §4's denominator.

### build/b1 (owner jikko, gate check-registry-schema)

- b1-registry (jikko, deterministic, gate): Schema check via the tool lane — verb/satellites/payload-class present, unknown fields refuse, duplicates refuse (find-before-create); the data file lives in the linted tree, never .plans/; starts immediately (gated by nothing).

### build/b8 (owner jikko, gate check-band-instrument)

- b8-band (jikko, deterministic, gate): The pairing key exact on post-cure receipts; the band computed from dist/harness-receipts.jsonl + per-run archives with traces carried; P10's result and P7's first-ask treatment read as inputs; fire 1's join grain named honestly (label/positional) or the arms' own consecutive post-cure batteries named as the band's source — the builder names which, honestly.

### build/b2 (owner jikko, gate validate-render)

- b2-renderer (jikko, deterministic, gate): Hash-equality on re-render (same registry bytes → same grammar bytes); the validation contract per P4; the payload mechanism per P5; the fallback's expressible space per P6; stdlib-only imports.
- b2-assess-contract (hyoka, semantic, assessment): Member judgment: the validation contract judged against the spec — a bad render a receipt class, never a battery-killer (gated by the fork, P4, P5, P6; consumes B1's ratified entries).

### build/b3 (owner jikko, gate parse-loud)

- b3-parse (jikko, deterministic, gate): Fixture tests per violation class each produce the three-line refusal; no arm lane returns silent nulls; the parse's validation agrees with the grammar's framing (co-designed with B2).
- b3-assess-texts (hyoka, semantic, assessment): Member judgment at the assess-refusal-texts gate: each Next-action names the right next action; the rework policy held — a shape violation receipts once, never a retryable empty, a systematic pattern halts for judgment (M §3's priced three-asks cost).

### build/b4 (owner shinko, gate check-registry-schema)

- b4-propose (shinko, deterministic, gate): The B/C/D sets exist only as staged proposal candidates through B1's governed lane — never untrusted text; gated by P9's sort (before any battery ask is spent) and the fork (the grammar shape they render into); the ruling party ratifies in the ratify stage, the build never self-ratifies.

### build/b5 (owner jikko, gate check-toggle)

- b5-toggle (jikko, deterministic, gate): The toggle composes the ask with/without the plan lane at render time (registry unchanged); receipts carry the toggle state; the pair's signals at the gate's grain + usage.completion_tokens per receipt; gated by P3 and the fork.

### build/b7 (owner jikko, gate check-join)

- b7-referee (jikko, deterministic, gate): The join key (run, family, label, ordinal, arm) present on every arm receipt; Wilson bounds (z=1.96) recomputed from receipts; None-on-missing honored; the improves form per §5; the skip counter's structural blindness named wherever skips ride a guard rail; the cured label#ordinal key inherited, never the label alone; gated by B2/B3/B4, P7, B8.
- b7-assess-read (hyoka, semantic, assessment): Member judgment at the assess-arm-form gate: the primary signal's arm-form read inside the band.

### ratify-verbs (owner shinko, gate check-registry-schema)

- ratify-first-entries (shinko, semantic, assessment): The ruling party ratifies the B/C/D sets through the governed lane as the registry's FIRST entries, each with an evidence pointer (P9's datum + the fork's lane); SYNTHESIZE stays staged-only; the sets exist only as ratified entries and the renderer consumes only ratified entries.

### fire-arms (owner moho, gate rule-band-sizes)

- re-earn-probes (moho, deterministic, gate): The probe re-earn law: P8/P9/P11 re-fire FIRST at every battery (the mutable-serve law, §9 item 2); receipts land.
- fire-battery-1 (moho, deterministic, gate): All arms × all ruled bands at matched rows, temperature 0 seed 0, thinking-on, every ask receipted; a death is data (posture 12); the strategy lane rides unchanged as the canary.
- fire-battery-2 (moho, deterministic, gate): The second consecutive battery (SC1's grain) — identical discipline; the two-fire diff feeds B8's band.

### verdict-read (owner togo, gate assess-sc)

- compute-signals (kensho, deterministic, gate): Deterministic zero-errors/zero-warnings: all signals computed per arm at the matched-row receipt grain, Wilson-bounded at z=1.96, inside B8's band; the three-class taxonomy live (transport / model / shape-violation).
- compute-improves (kensho, deterministic, gate): improves(arm, control) at the family grain over matched rows — strict primary improvement AND Wilson-disjoint no guard-rail worsening; missing data → None, never a verdict.
- compute-sc (shindan, semantic, assessment): SC1-SC4 evaluated as computed verdicts against §8's grain — the noise verdict computed, not judged; SC4's live risk carried openly (the route's own stop is the honest exit).
- return-to-registry (shinko, semantic, assessment): The per-verb battery evidence (counted-item distributions, purity hits, shape-violation receipts, death/empty classes, P9's datum) returns to the registry; each verb's standing — ratified, staged, or retired — ruled on that evidence (posture 11).

## The checkpoint map (§7 decisions → firing evidence → carrying gate — nothing ruled ahead of data)

| §7 decision | Firing evidence | Carrying gate |
|---|---|---|
| 1. Large-band sizes | P8 + P11 receipts (budget + denominator) | rule-band-sizes (before the fire stage composes its bands) |
| 2. Full-window band / timeout | P8's finish_reason data + §4's measured timeout arithmetic | rule-full-window |
| 3. TPS admission (if ever) | P7's timing distributions + the receipts' timings | rule-tps — never before; token/step economy is NEVER a metric in the verdicts |
| 4. Plan lane drop-or-govern | The C+plan vs C pair's verdict (B7's improves) | rule-plan-lane |
| 5. Lane×thinking posture | P3's receipt — fires only on the only-P1-admits branch | rule-lane-thinking |
| 6. Arm D's set | P9's tokenizer-alignment datum (sorts candidates) | rule-arm-d (before ratification of D's entries) |
| 7. SYNTHESIZE's standing | Battery evidence not yet gathered | rule-synthesize-standing — until then, staged candidate only |
| 8. The strategy-lane canary | The first fired run's priced ask cost | rule-canary — if trimmed, agreement's new home named in the ruling |

## The stop-computation plan (SC1–SC4, brief §8)

- **SC1 (arms within noise)** — computed in verdict-read/compute-sc: build/b8 computes the band from the two consecutive batteries' receipts; fire-arms provides the two fires; build/b7 computes improves inside the band; shindan evaluates the noise verdict — computed, not judged. If no improves escapes the band on counted-items and no guard-rail separates outside it: the route stops; shinko rules the route's stop (route set-route-status), recording the computed verdict.
- **SC2 (the lawful-grammar posture)** — evaluated at build/b2 + build/b3's gates in the build stage: if the settled lane cannot carry the governed registry or the loud parse above the mask, the grammar path stops as unlawful — the silent logit-mask shape the standing rejection; shinko rules.
- **SC3 (the stdlib shape)** — evaluated continuously across the preflight and build stages: every probe lane and build item stdlib-reachable (urllib + json); any non-stdlib demand stops the route; shinko rules.
- **SC4 (the gate already achieves it)** — computed in verdict-read/compute-sc from Arm A's counted-item distributions vs the grammar arms at matched rows (the prior fire's clean-on-bundling evidence leans toward it — carried openly, §9 item 9); shindan evaluates; shinko rules the stop.

All four return through verdict-read's increment to shinko (the lead) who rules the route's status — the stops are the route's own honest exits, never design failures.

## The application notes (shinko)

- **The lean step schema**: Part 1's step schema carries {id, member|tool, executor, verification-kind}; keikaku's long verification texts ride this evidence file — the route record holds the structure, this doc holds the check details.
- **fire-arms carries no gate in the composition**; the application attaches it to rule-band-sizes per the fire stage's own entry condition (the band sizes ruled before the fire) — the checkpoint map names the same ordering.
- **The engine stamped pipeline references on the build increments** (G-B1-BRIEF + synthesize/b1, etc.) — noted as the engine's own stamping; no action taken.
- **The parallel-write lesson**: the five stage compositions fired in one parallel block returned inconsistent snapshot counts (2/5/1/4/3) but the store's lock held every write — the query route read-back verified all five stages present; subsequent op blocks proceeded with verification standing behind them.

