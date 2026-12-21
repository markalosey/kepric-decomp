# The probe-naming recommendation — the lane-probe module's name (the naming returned to the team)

- Packet: probe-naming (dispatched 2026-12-20, member: suisen — the recommend seat)
- Question: Q-grammar-ablation — the naming lane per amendment 52 (executors never figure; naming returns to the team before the build re-fires)
- Landed 2026-12-20 by shinko (the recording seat) — the member's recommendation verbatim below, ready for the ruling party's ruling.

---

## 1. The act-statement, authored

> **Waves the lane probes at the served endpoints in route order — P9 first (the tokenizer probe over the twelve candidate verbs, zero generation cost), then P1 (the native /completion grammar-field probe), P2a/P2b (the chat endpoint's two grammar-carrying candidate forms), and P3 auto-gated on a raw lane's admission (the reasoning-split probe under the raw pin, thinking-on) — every fired ask receipted as one row at dist/probe-receipts/{run}.jsonl, stdlib-only at the env-driven serve, temperature 0 seed 0.**

One sentence, carrying the settled substance whole (amendment 51's instrument act). The authoring is the judgment: the act's natural verb — *fires* — is refused by the corpus (fires.py owns it), so the act is re-authored around the corpus's own noun for the thing fired, the **wave** (the composition's "three waves"; the dispatch's "the lane-probe wave"), promoted to the verb. Its first word **is** the name.

## 2. The name, the entry command, the receipt home

- **The name: `waves`** — module `src/kepric_decomp/harness/waves.py`. First word of the act-statement, byte-exact in the corpus's own module-act form (fires.py "Fires…", loads.py "Loads…", scores.py "Scores…").
- **The entry command: `python -m kepric_decomp.harness.waves`** — the fires.py/probe.py `__main__` idiom (`main() -> int` behind `raise SystemExit(main())`); the Makefile precedent extends naturally to a future `make wave` target.
- **The receipt home: `dist/probe-receipts/{run}.jsonl`** — settled by the act, and consistent with the corpus precedent on all three axes: (i) the *shape* matches fires.py's per-run archive exactly (per-run `{run}.jsonl`, appended live); (ii) the *naming principle* matches — receipts homes name the receipts' **family**, never the firing module's verb (there is no `dist/fires-receipts`; the battery's home is `harness-receipts`, the probes' home is `probe-receipts`), so the code symbol `waves` and the data home `probe-receipts` cannot collide by construction; (iii) `{run}` is fires.py's run-identity precedent (the UTC timestamp).
## 3. The public surface — derived by the same law, each collision-checked

Every harness and core module was read whole (serves 171, fires 442, loads 345, scores 370, probe 134, `__init__` 24, judge 215, measure 329, check 166, configure 57 lines); the checks below are against that full corpus.

| Symbol | Its act-statement (first word = name) | Collision check |
|---|---|---|
| `waves()` — the fire-wave function | "Waves the lane probes at the served endpoints in route order — P9 first, then P1, P2a/P2b, and P3 auto-gated on a raw lane's admission — returning every receipt." | No `wave`/`waves` symbol anywhere in the harness or core. The module-name-is-act-function precedent: fires.py's `fires()`, probe.py's `probe()`, loads.py's `loads()`. |
| `receipts(...)` — the receipt writer | "Receipts the fired ask as one row at dist/probe-receipts/{run}.jsonl, appended live at the run's home." | fires.py's receipt builder is the *private* `_receipt` (other module, private grain); no public `receipts` exists. The live-append discipline is fires.py's own. |
| `p9()` | "P9 tokenizes the twelve candidate verbs at the served tokenizer surface — zero generation cost, the alignment datum." | No `p9` symbol exists. The id is the route's ruled vocabulary (rule-arm-d's gate keys "P9's tokenizer-alignment datum"). |
| `p1()` | "P1 carries the grammar field to the native /completion endpoint — the acceptance datum, 200 vs 400 naming the field." | No `p1` symbol; the fork-lane gate's condition speaks "P1's receipt". |
| `p2a()` | "P2a pins the grammar as the chat endpoint's top-level grammar field — the first candidate form." | No `p2a` symbol; the gate speaks "P2's two receipts… in which form" — the composition's own split, honored as two functions. |
| `p2b()` | "P2b pins the grammar as the chat endpoint's response_format form — the second candidate form." | Same; the "pin" verb is the corpus's own (pinned/pin throughout serves.py, fires.py). |
| `p3()` | "P3 splits the reasoning under the raw pin, thinking-on — auto-gated on a raw lane's admission." | No `p3` symbol; the "split" verb is probe.py's own (`_split_of`, the reasoning_content/content split). |
| `main()` | the corpus's entry idiom, not a new act-symbol (probe.py:118, fires.py:406) | shared convention, no collision |
| `DIST`, `RECEIPTS` (constants) | noun-constants in the fires.py precedent | fires.py's constants are `ARCHIVE`/`CANONICAL` — no name shared |

The five probe functions carry the route's stable ids because those ids are already the ruled vocabulary — the composition names "the lane-probe ask shapes (P1, P2a/P2b, P3, P9)", the increments' steps are `fire-p1`/`fire-p2`/`fire-p3`/`fire-p9`, and the fork-lane gate's conditions key on P1's, P2's, and P3's receipts. Any descriptive renaming would mint new synonyms for already-ruled objects — a vocabulary collision worse than a symbolic one.

## 4. The alternatives considered and refused

**Every `probe-*` candidate — REFUSED (the probe.py collision refuses the family at the module level):**
- `probes.py` — probe.py *owns* "probe": the thinking-form probe (PROBE_TEXT, the clean/derailed/death verdicts, the rule's chosen form, the per-battery re-fire). A `probes.py` beside `probe.py` reads as the plural container of the same instrument — the cold reader would expect the wave's module to include or wrap the thinking-form probe; it does not. Structurally, probe.py's own act-statement begins "Probes…" — a second "Probes…" act shares the first word: the collision the law refuses.
- `probe_wave.py` / `probe-wave.py` — refused twice: (i) the naming law cannot mint it (no compound falls out of a deliberate authoring; the corpus's module convention is the single verb); (ii) the shared "probe" token leaves the reader guessing which module owns thinking-form probing.
- The family's name rides where the act settled it: the receipts home `dist/probe-receipts/` — the data artifact names the receipted family; the code symbol never carries it.

**Every `fire(s)-*` candidate — REFUSED (the fires.py collision):**
- `fires` — the hard collision: fires.py exists and owns the firing act for the labeled battery; two `fires.*` cannot coexist in one package. The boundary the corpus drew: fires.py fires the battery rows; the new module fires the lane probes — different objects, so different verbs.
- `fire.py` — reads as fires.py's parent or singular core: the same territory claimed twice; a fire/fires pair is precisely the collision jikko was left to figure out (the amendment's own occasion).
- `fire_wave.py` / `fire-probes.py` — the `fire-` prefix collides at the family level; both are structurally unlawful compounds.
- `refires.py` — misstates the act: these are the instrument's first fires; the re-fire law is the battery's discipline, not this module's.

**Every `lane-*` candidate — REFUSED (the term-of-art collision):**
- `lanes.py` / `lane_probes.py` / `laneprobes.py` — "lane" is owned at four grains: the gate's verdict lanes (`DecompConfig.lane: "task" | "prompt"`); the receipt's own `lane` field (`"strategy" | "whole" | "decomposed"`); the client's ask-lane toggles; the corpus-loading lane — plus the route's fork lanes. A module named `lane*` claims the term wholesale while its act *probes* lanes rather than governing any — and its own receipt rows would carry lane values of yet another grain, so the name would collide with its own data.

**Others weighed and refused:**
- `preflight.py` — overclaims: "preflight" is the route's *stage* (eleven probes, three waves); this module carries only the lane-probe wave (five asks).
- `receipts.py` — under-reads: the primary act is firing the wave in route order with the auto-gate; named `receipts.py`, the cold reader expects a utility, not the wave's entry point.
- `sweeps.py` — clean diction, wrong anchor: the corpus's own noun for the thing fired is "wave".
- `launches.py` — one-shot diction that misses the ordered, gated character (P3 fires only on a raw lane's admission).
- `asks.py` — `serve_ask` owns the ask vocabulary (the client's territory).
- `dispatches.py`, `routes.py`, `runs.py`, `gates.py`, `stages.py`, `forks.py`, `settles.py` — refused en masse: governed vocabulary owned elsewhere; and the fork is what the wave's evidence lets the *ruling party* settle — a `settles.py` would claim the ruling party's verb.
- `pokes.py`, `sounds.py`, `surveys.py` — metaphors with no corpus anchor; the cold reader gets nothing.

## 5. The recommendation, with its reasoning

**Recommend `waves`** — `src/kepric_decomp/harness/waves.py`, entry `python -m kepric_decomp.harness.waves`, receipt home `dist/probe-receipts/{run}.jsonl` as settled.

**Why it serves the law**: the name is the first word of the deliberately authored act-statement, byte-exact in the corpus's module-act form. The authoring is the judgment the dispatch asked for: the natural verb was refused by the collision, and rather than paraphrasing the act with an imported metaphor, the act is re-phrased around the corpus's own noun for the thing fired — the wave — promoted to the verb. The law is satisfied by authoring, not by loosening.

**Why it serves the corpus**: "wave" is the composition's own term — the preflight stage fires its probes "as receipted asks in three waves"; the dispatch names this module's charge "the lane-probe wave". The name imports zero new vocabulary, and it collides with nothing: no `wave`/`waves` symbol exists anywhere in the harness or the core (verified whole-read, plus the index enumeration of all 52 harness docs), and the term's other in-tree uses (Wave 1/2/3) are the *same concept* this module serves — an anchor, not a collision. The boundary the naming amendment demanded holds: probe.py keeps the thinking-form probe whole; fires.py keeps the labeled battery; waves.py takes only the lane probes; and the receipts homes carry the family names (`harness-receipts`, `probe-receipts`), never module verbs, so code and data never cross-collide.

**Why it serves the future reader opening the harness directory cold**: the directory reads as a labeled surface map — serves.py serves the asks, loads.py loads the battery, probe.py probes the thinking form, fires.py fires the labeled battery, scores.py scores the receipts, **waves.py waves the lane probes**. One verb, one object, each; no route record needed to keep them apart — and the reader *with* the route connects `waves.py` to the wave vocabulary instantly. And it leaves the future open: if the route's other probe waves (P4-P7, P8/P10/P11) later ride the same instrument, the waves module absorbs them without renaming; a `lane-*` or `preflight-*` name would have pre-claimed or pre-blocked that.

## 6. The stray-file report — verbatim

**No stray or unexpected file was found in the harness directory.** The evidence:

- The content index enumerates exactly **52 docs under `src/kepric_decomp/harness/`**, every one belonging to the eight expected files: `__init__.py`, `serves.py`, `fires.py`, `loads.py`, `probe.py`, `scores.py`, `strategy.gbnf`, `strategy-ask.md`. No other path appears.
- Direct raw probes of the cancelled build's most probable tentative names each refused identically (the file is absent) for: `src/kepric_decomp/harness/probe_wave.py`, `…/probes.py`, `…/lanes.py`, `…/lane_probes.py`, `…/fire_wave.py`, `…/waves.py`, `…/sweeps.py`. All seven absent — including `waves.py`, so the recommended name is free on disk *and* in the index.
- The discovery census's "ten files" is the **build-wide** count — the seven in-harness files plus `tests/test_harness.py`, `Makefile`, `pyproject.toml` — never an in-directory stray signal.
- `dist/` carries only fires.py's homes (the 581-line receipts, the archive, the runs log, the summary per the census); no `dist/probe-receipts/` exists — the wave never fired, consistent with a build cancelled at the naming.
- One limit named honestly: this seat's read surface enumerates indexed content and probes paths — it cannot list directories directly (no glob at this seat's surface), so gitignored build noise beneath the index's grain (a `__pycache__/` from an offline test run) cannot be ruled out by enumeration; nothing of that class surfaced anywhere in the reads, and **no cancelled-build code artifact exists under any probable name**. The disk confirms the amendment's record: jikko was blocked at the naming question before a byte was written.

---

*The recommendation stands ready for the ruling party: name the module `waves` by the act-statement above; the probe-build then re-fires fully specified — module `waves.py`, entry `python -m kepric_decomp.harness.waves`, surface `waves()` / `receipts()` / `p9()` / `p1()` / `p2a()` / `p2b()` / `p3()` / `main()`, receipts at `dist/probe-receipts/{run}.jsonl`, stdlib-only, temperature 0 seed 0 — no open judgment left in the executor's dispatch.*

