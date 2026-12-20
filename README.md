# kepric-decomp

To keep every dispatch one-sized: a zero-dependency decomposition gate that counts the work items a text bundles, refuses the fat ones doctrine-shaped — Expected, Found, Next-action, the measured count and the list dialects that produced it named as evidence — reads the effort record but never writes a byte of it, and returns the same output for the same inputs, every time.

[![PyPI](https://img.shields.io/pypi/v/kepric-decomp.svg)](https://pypi.org/project/kepric-decomp/) [![CI](https://github.com/markalosey/kepric-decomp/actions/workflows/ci.yml/badge.svg)](https://github.com/markalosey/kepric-decomp/actions/workflows/ci.yml) [![Python](https://img.shields.io/pypi/pyversions/kepric-decomp.svg)](https://pypi.org/project/kepric-decomp/) [![License](https://img.shields.io/pypi/l/kepric-decomp.svg)](https://github.com/markalosey/kepric-decomp/blob/main/LICENSE) [![Dependencies](https://img.shields.io/badge/dependencies-0-success.svg)](https://pypi.org/project/kepric-decomp/)

## What it is

A **dispatch** is the text you hand a worker — a person, a team, an agent — when you want work done: a task, a ticket, a prompt, a message. When one dispatch bundles several separate work items, the work goes badly: items get lost, sessions stall, half the ask ships. **kepric-decomp** is a gate over that text. It counts the work items the text bundles — by the list dialects the text is actually written in, never by guessing at meaning — and refuses the fat ones. A thin ask passes. A fat one bounces with its evidence attached, and the bounce teaches the fix: split the text into one-sized asks, one at a time.

The gate is a checker, never a writer: whatever it judges — text, or an effort record — the bytes it read stand untouched after the check.

## Install

    pip install kepric-decomp

Public PyPI, Python 3.12 or newer, **zero dependencies** — the package's dependency list is empty, and the whole engine is Python's standard library. Nothing to resolve, nothing to drift.

## Quickstart — one command, one verdict

The console script:

    kepric-decomp "add the changelog entry before the tag"

The module form does the same:

    python -m kepric_decomp "add the changelog entry before the tag"

Either way, the verdict prints and the exit code carries it:

    Expected: at most 2 work items per dispatch (the policy ceiling, max_p=2)
    Found: 0 work items counted (no list dialects counted)
    Next-action: proceed with the dispatch (one sized ask)
    Exit: 0

A text with no list dialects counts zero work items and passes. Hand the gate a fat one and it refuses — see [A refusal, verbatim](#a-refusal-verbatim).

## The judge's law

The gate counts **work items** by recognizing **list dialects** — the forms a text uses to enumerate work. It counts items, never prose: semicolon chains, comma lists, and slash-split facets are prose and count nothing. There are no synthetic floors either — nothing pads a count; the count is what the text's dialects measure, and prose with no list dialect grounds to zero.

| Dialect | Looks like | Counted |
|---|---|---|
| Numbered lines | `1. add the login page` · `2) wire the form` | always |
| Patch / task / leg headers | `PATCH 3 — the retry fix` · `TASK-7 — the migration` · `LEG 2 — the docs pass` | always |
| Inline markers | `(1) survey the pins (2) draft the shape (3) record the map` | only under the dispatch cues |
| The apply-all declaration | `apply all eight items` | only under the cues — the count floors at the named N |
| The unresolved choice | `either the field serves a truthful value or it is absent (your design choice)` | only under the cues — one valid cluster is one decision item |

- **The ceiling: `max_p=2`.** At most two work items per dispatch. The default is frozen policy, not a tuned threshold — a count over two is a refusal in the task lane. Override it per call (`--max-p`, `max_p=`); the shipped default is the ceiling.
- **The cues.** Numbered lines and the header dialects count on their own. The inline markers, the apply-all declaration, and the unresolved choice count only when the dispatch cues are on — `--cues` on the command line, `DecompConfig.cued()` in Python. Cues are off by default.
- **The found line.** A verdict's `Found` line carries evidence, never a bare number: the measured count, the dialects that produced it, and the true items cited verbatim.
- **The exit law.** `0` — the dispatch passes. `1` — a refusal, always doctrine-shaped: a fat dispatch, an offloaded choice (the purity law, under the cues), a malformed command line, a store in a wrong form. `2` — the check's own operational failure: an unreadable file, an unparseable record. The gate fails loudly, never silently.

## A refusal, verbatim

Hand the gate a text that bundles three:

```
kepric-decomp "Ship the search fixes in one sitting:
1. trim the query box input before the request
2. carry the pager offset through the results cache
3. load the empty-state art with the page bundle"
```

The refusal, byte for byte (the process exits 1):

```
Expected: at most 2 work items per dispatch (the policy ceiling, max_p=2)
Found: 3 work items counted from numbered lines: trim the query box input before the request; carry the pager offset through the results cache; load the empty-state art with the page bundle
Next-action: decompose the dispatch into separate dispatches of one work item each, one at a time (the ceiling, max_p=2, is policy)
Exit: 1
```

Every refusal carries the same three parts and nothing else — **Expected** (the law the text broke), **Found** (the evidence: the count, the dialects, the items), **Next-action** (the teaching: how the fat text decomposes into one-sized asks).

## The purity law: one kind per dispatch

The ceiling counts **work items**; the purity law counts **kinds**. A dispatch is one kind — a decision dispatch (a ruling sought) or an action dispatch (work to execute) — and the two belong in separate texts. Under the cues, the task lane refuses a text that hands an unresolved choice to its reader: a live fork (an `either … or …` with its partner in the same sentence) plus an offload phrase in that sentence (`your design choice`, `the choice is yours`). The refusal teaches the split:

```
Expected: one kind per dispatch: a decision dispatch or an action dispatch (an offloaded choice is a decision dispatch's work inside an action dispatch - the purity law)
Found: 1 work item counted from the unresolved choice: Either the field serves a truthful value for bridge outputs or it is absent from the bridge output shape; the offload phrase "your design choice" names the state unresolved
Next-action: decompose into the decision dispatch (route the choice to the ruling party, one ruling sought) and the action dispatches (one sized ask each)
Exit: 1
```

A choice resolved before the reader arrives passes silent: a fork banked with defaults, a `DEFAULT:` line, a granted choice (`your call, both lawful`), a fence (`NO decisions are yours`), an in-text resolver (`whichever`), a ruled form — the healthy composition styles all share this property, and the corpus refire holds them green. A pure decision dispatch — advice sought (`Recommend …`, `which option serves …`) — passes too: the law refuses the *offloaded* choice, never the asking one.

The **prompt lane never refuses** — and that boundary is deliberate. The choice language real dispatches carry rides prompt-shaped text; the prompt lane's found line names the offload as a measurement (the render's own note), never a veto. The veto governs the task lane. The mixed mark alone never fires: a text dense with decision language passes — what the law catches is the fork left unresolved and handed down.

## The two lanes

- **Task lane** (the default): the refusing lane. A count over the ceiling is a refusal, exit 1.
- **Prompt lane** (`--lane prompt`, `lane="prompt"`): the measuring lane. Long, plan-shaped texts get the same `Found` line — the count, the dialects, the items — and the density verdict always exits 0, whatever the count.

The prompt lane's never-refuse posture is deliberate, not an omission: whether an over-ceiling prompt is refused is **your policy, never the tool's default**. The teaching corpus below names that policy per row (`expected_would_bounce`) and never fires it. Use the prompt lane to measure plan-shaped text, and wire your own veto where you want one.

## The Python API

    from kepric_decomp import DecompConfig, check_effort, run_decomp

- **`run_decomp(text, config=None, **overrides)`** — the density verdict: a mapping carrying `expected`, `found`, `next_action`, `exit_code`, `ok`, `lane`, `strategy`, and `advisory`. The `strategy` field names the ruled decomposition discipline keyed to the verdict's stable signal mix — `class-split` (one unresolved offloaded choice), `per-decision-split` (two or more), `per-item-split` (a counted list of three or more), or `null` (the healthy mix silent; advisory, never a gate). The `advisory` is the choice-language density report: the three classes (`imperative_initial`, `choice_verbs`, `decision_nouns`) plus the two fork-state counts (`offloaded_forks`, `resolved_forks`) and the counted cueless core (`counted_items` — the numbered and header lines, counted at both presets) — lane-indexed, threshold-free, never a veto; the counts' measurement is always on at both presets (the detection cueless; the refusal and the counting stay cue-gated).
- **`check_effort(store, task, config=None, **overrides)`** — the store check (below): the same verdict plus `proposals`.
- **`DecompConfig`** — a frozen dataclass: `plain()` is the bare preset (cues off), `cued()` turns the dispatch cues on; `max_p` is 2, `lane` is `"task"`, and a mutation attempt raises `FrozenInstanceError`.

Precedence is `kwarg > config > preset`; an unknown override raises `TypeError`; and **no environment variable is ever read** — the config you pass is the only source of policy.

    verdict = run_decomp("1. add the login page\n2. wire the form")
    # {'expected': 'at most 2 work items per dispatch (the policy ceiling, max_p=2)',
    #  'found': '2 work items counted from numbered lines: add the login page; wire the form',
    #  'next_action': 'proceed with the dispatch (one sized ask)',
    #  'exit_code': 0, 'ok': True, 'lane': 'task', 'strategy': None,
    #  'advisory': {'imperative_initial': 0, 'choice_verbs': 0, 'decision_nouns': 0, 'offloaded_forks': 0, 'resolved_forks': 0, 'counted_items': 2}}

The CLI mirrors the API one for one: the text argument or `--file PATH` for the density ask, `--store STORE` for the store check, and `--cues`, `--lane {task,prompt}`, `--max-p` as the per-call overrides. Usage errors exit 1 doctrine-shaped — never argparse's prose.

## The effort record and the store check

An **effort record** is a work-tracking document: a directory whose `.junro/` heart carries a `junro.json` file — a plan's stages, increments, questions, and rulings. The record format the check reads is **the junro effort-store format — one form of the effort record, named here as a fact, never as this package's identity**: kepric-decomp is not junro, does not depend on it, and everything above works without one.

`check_effort(store, task, ...)` accepts the store in exactly three forms — the record's own contract:

1. the effort directory (the directory carrying `.junro/`),
2. the `.junro/` directory itself,
3. the `junro.json` file.

Any other form is refused doctrine-shaped — exit 1, the wrong form named. An accepted form whose record cannot be read is the operational lane, exit 2. The check reads the record and **writes nothing** — byte-proven: the test battery hashes every file under the store before and after the check and asserts the trees identical.

When the record carries a plan, the verdict also returns `proposals` — the plan's increments as `compose/<id>` pointers, in the record's order — so the sizing verdict and the plan's own next acts travel together. On the command line:

    kepric-decomp --store path/to/effort "the task text"

## Try your own dispatch

The repository ships a teaching corpus — [fixtures/](fixtures/) — thirty texts (nine task-tier, twenty-one prompt-tier), hand-authored for the gate's density, dialect, and choice shapes. Six of the nine task-tier texts are the signal series: `task-s1` the labeled offloaded fork (refused, exit 1 — the purity law's must-fire class) and `task-s2` through `task-s6` the healthy choice styles (priced, pre-adjudicated, granted, fenced — all passing, the must-not-fire classes). Each row in the [manifest](fixtures/manifest.json) carries its lane, preset, expected verdict, and a copy-paste command; the corpus's own [README](fixtures/README.md) is the gallery's home. The corpus rides the repository and the sdist — **an installed wheel carries no `fixtures/` directory**, so clone or download the source to walk it.

The corpus is a **named approximation, not a sample**: it teaches density and dialect shape — what a numbered list looks like when it fires, what an inline marker costs under the cues, what a semicolon chain is worth (nothing, and why) — and never "real dispatches look like this". The manifest's ten-entry curation table names every deviation from the measured baseline; read it before quoting any share the corpus appears to teach.

Three of the thirty, quoted:

**The single imperative** — `task-03-imperative.txt`, 12 words; fires 0, passes:

```
Raise the queue's retry ceiling to thirty seconds before the next deploy.
```

    python -m kepric_decomp --file fixtures/task-03-imperative.txt --lane task

**Two items at the ceiling** — `prompt-10-boundary-numbered.txt`, 210 words; its two numbered items fire 2 and pass (the ceiling is two):

```
1. lift the retry loop out of the connection pool so a dropped socket cannot eat the pool's whole budget mid-shutdown, the pool's owners named in the test's comment;
2. reseed the flaky test's clock fixture so the scheduled cold path runs on the same boundary every run, the seed pinned in the fixture file, not the runner.
```

    python -m kepric_decomp --file fixtures/prompt-10-boundary-numbered.txt --lane prompt

**The semicolon plan** — `prompt-19-semicolon-shards.txt`, 580 words, seven semicolon-joined clauses; fires 0 and passes, because semicolons are prose:

```
Seven clauses, one pass, and the count is the lesson this page teaches by surviving it: an older grammar would have read the semicolons as shards, counted seven, and refused the pass as fat — the refusal recorded, the complaint unanswered, the drift left to age; the shipped grammar counts lists and never prose, and the semicolon is prose’s own join, so no dialect fires here, the inventory grounds empty, the count is zero, and the pass measures thin.
```

    python -m kepric_decomp --file fixtures/prompt-19-semicolon-shards.txt --lane prompt

Every row's expected verdict is verifiable locally, no trust asked — the corpus's own fire:

    python fixtures/run_gallery.py

walks the manifest, fires the engine over all thirty texts, and prints one `PASS` or `FLIP` line per row — exit 0 whole, exit 1 at any flip.

## Determinism, unconditional

The same inputs return the same output bytes, every time — no exceptions claimed, none needed: the verdict path reads no model, no network, no clock, no randomness, no environment variable. The verdict carries no timing field — a timing field is the one thing that cannot be byte-stable, so the contract has none.

## Speed, size-qualified

The gate is a few regular-expression passes over the text — plus, under the cues, a per-sentence scan for the choice dialects. The claim is stated as measured: the 0.2.0 corpus refire (`make refire`, the instrument shipping in this repository) walks 56 live stores' ledgers and fires the engine over both presets and both lanes — ~1,559 task texts and ~1,371 prompt texts, over 5,800 verdicts — in about 1.3 seconds end to end, the ledger reads included. Per verdict that is a few hundred microseconds at the mean, both registers.

No universal number is claimed — the cost scales with the text; the instrument re-fires at any release and its receipt carries the current measurement.

## What changed in 0.3.1

One metadata surface, no behavior change:

- **Changed:** the support classifiers name the ruled matrix whole — 3.12, 3.13, 3.14 — the 3.14 leg completing the floor-consistency arc.

## What changed in 0.3.0

One additive surface, one advisory extension, a support floor, and an optional component:

- **Added:** the `strategy` field — every verdict carries the ruled decomposition discipline keyed to the verdict's stable signal mix: `class-split` (one unresolved offloaded choice), `per-decision-split` (two or more), `per-item-split` (a counted list of three or more), or `null` (the healthy mix silent). Advisory, never a gate — the refusals are unchanged.
- **Added (advisory):** `counted_items` — the counted cueless core (the numbered and header lines), the per-item strategy's own key, measured at both presets.
- **Changed:** the Python floor re-baselined to 3.12 — the 3.11 support retired at the family's harness plane.
- **Added:** the `harness` extra — the floor-model evaluation harness (`pip install kepric-decomp[harness]`, a marker — zero third-party; the default install's dependency list stays empty). The repository's `make probe` and `make fire` are its instruments.

## What changed in 0.2.0

One additive surface and two behavior changes, both confined to the cued preset:

- **Added:** the `advisory` field — every verdict carries a three-class choice-language density report (`imperative_initial`, `choice_verbs`, `decision_nouns`), lane-indexed, threshold-free. A style classifier's input, never a veto.
- **Changed (cued preset):** a fifth list dialect — the unresolved choice. An `either … or …` cluster with its partner in the same sentence counts one decision item, with five measured exclusions (hyphenated binaries, token-list adjacencies, claimed spans, data-payload classes, slash and pipe forms).
- **Changed (cued preset, task lane):** a second refusal class — the purity law. A live fork plus an offload phrase in its sentence refuses with the class split as the next action; a choice resolved in text passes silent; the prompt lane measures, never refuses.

The plain preset's behavior is unchanged from 0.1.1 — the corpus refire's plain run is its proof. See [CHANGELOG.md](CHANGELOG.md) for the full history.

## License

MIT — see [LICENSE](LICENSE). The repository lives at https://github.com/markalosey/kepric-decomp.
