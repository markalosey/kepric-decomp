<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — warmup/engine-read

**Route:** strategies (validated) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-11T18:40:39Z |
| 2 | report | tansa | 2026-12-11T18:42:57Z |
## Reported by tansa — 2026-12-11T18:42:57Z

# THE ENGINE ANATOMY READ (packet warmup/engine-read, 2026-12-12)

[Filed by the convenor's hand from the member's verbatim return — the seat's report op the owed durable cure, FR-MEM-0036; the return tansa's own, verbatim below. — shinko]

## 1. measure.py (309 lines) — the fork machinery's home

THE INVENTORY DATACLASS (:73-95, whole): @dataclass(frozen=True) — count: int; dialects: tuple[tuple[str, tuple[str, ...]], ...]; offload: tuple[str, ...] = (); resolved: str | None = None. THE RENDER (:80-94): the empty-inventory zero case carrying the resolved-in-text naming ("0 work items counted (the choice resolved in text: {resolved})" when resolved is not None, else FOUND_EMPTY's form); the non-empty case at the singular ("work item" at count==1); the offload note appended per phrase ('; the offload phrase "{phrase}" names the state unresolved'); the resolved note appended when present.

THE _FIND_FORKS FUNCTION (:212-245, whole): the either-anchored clusters (the claimed-span exclusion, the extent stop at _CHOICE_STOP, the partner check at _has_partner, the state at _state_of — offload phrase → unresolved; resolution marker → resolved; neither → unpriced) and the bare-or joins (witnesses only, is_item=False). Each fork carries (is_item, cluster, offload_phrase, resolution_name) — THE STATE DATA ALREADY FLOWS HERE: the tuple's third and fourth elements are exactly the offloaded_forks and resolved_forks counts' source.

THE MEASURE() FUNCTION (:251-308, whole): the claimed spans from numbered/headers/inline; THE CUE GATE at :278 (`if config.dispatch_cues:`) — the inline markers, the apply-all floor, AND THE FORK FINDER all live inside it; the fork arm (:279-287): forks = _find_forks(text, tuple(claimed)); choices = the is_item forks → the "the unresolved choice" dialect, total += len(choices); offload = tuple(fork[2] for fork in forks if fork[2]); resolutions = [fork[3] for fork in forks if fork[3]]; resolved = resolutions[0] if resolutions else None. THE RETURN: Inventory(count=total, dialects=tuple(dialects), offload=offload, resolved=resolved).

## 2. judge.py (178 lines) — the advisory's home

THE _ADVISORY FUNCTION (:78-95, whole): the three-class density — lowered text, _SENTENCE_LEAD.findall, _WORD.findall; returns {"imperative_initial": ..., "choice_verbs": ..., "decision_nouns": ...} — preset-independent, lane-independent, fired at :146 (before every branch).

THE RUN_DECOMP FUNCTION (:140-178, whole): resolved = resolve(...); inventory = measure(text, resolved); found = inventory.render(); advisory = _advisory(text); THE FOUR BRANCHES — prompt (:148-158, the advisory attached), the purity veto (:159-169, inventory.offload → exit 1), the count ceiling (:170-181), the pass (:182-189) — the advisory attached at every branch.

## THE INTEGRATION POINTS NAMED

THE FORK STATE DATA FLOWS: measure()'s fork arm computes offload (the tuple of phrases) and resolved (the first marker name) — but both live INSIDE the cue gate (:278), and the Inventory's fields carry them to judge only when the cues are on. THE ENGINE DIFF'S TWO INTEGRATION SEAMS: (1) the fork finder's call moves OUTSIDE the cue gate (the detection cueless — Q-warmup-field's ruling: the measurement always on; the counting and the veto stay cue-gated): _find_forks fires at every measure() call, the choices/total bookkeeping stays inside the cue gate (only the is_item forks count under the cues), the offload/resolved state riding the Inventory at both presets; (2) judge.py's _advisory gains the two ints — offloaded_forks = len(inventory.offload), resolved_forks = the demoted fork count — sourced from the Inventory (the measure's return), not recomputed (single-source: the state determined once, in measure). THE FOUND LINE UNTOUCHED (the render never reads the new fields — the found-line law: additive structure). THE COUNT SEMANTICS: offloaded_forks = the forks whose sentence carries an offload phrase (the inventory.offload tuple's length); resolved_forks = the forks demoted by a resolution marker — THE COUNT THE INVENTORY DOES NOT YET CARRY (resolved is the first marker's name, not a count; the demoted count needs the forks list's fourth element tallied) — the diff adds the tally in measure's fork arm.

THE TOTALS: measure.py 309; judge.py 178; the docstring spans (:1-34 the measure's, :1-30 the judge's) carrying their sitting-3 updates.
