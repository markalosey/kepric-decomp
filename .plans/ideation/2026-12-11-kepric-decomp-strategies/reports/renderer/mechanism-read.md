<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — renderer/mechanism-read

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T19:32:04Z |
| 2 | report | rikai | 2026-12-17T19:40:13Z |
## Reported by rikai — 2026-12-17T19:40:13Z

# THE RENDERER MECHANISM READ (packet renderer/mechanism-read, 2026-12-17)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the six line counts (323/190/166/148/57/51) match the tree census verbatim; the 0.2.1 field keys (measure.py:111-112, judge.py:146-147) match the release filings; the pin-42 composition (the cueless ints at :289-290, the cues-gated offload tuple at :292-293, the veto at judge.py:158) matches the filed measurement diagnosis; the cross-member overlaps agree with tansa's census whole.]

THE RETURN VERBATIM:

Read-back complete — all six files read whole; every line cited below verified against the raw reads (measure.py 323, judge.py 190, check.py 166, command.py 148, configure.py 57, __init__.py 51). Nothing written, nothing created.

# THE SIGNAL CHAIN

**Text → dialects** (`measure()`, measure.py:260-323). Cueless dialects, counted at both presets: numbered lines (`_NUMBERED` measure.py:51, matched 270-275) and PATCH N/TASK-N/LEG N headers (`_HEADERS` 52-55, 277-285). Cue-gated dialects, counted only under `config.dispatch_cues` (the gate at measure.py:292): inline (n) markers (`_INLINE` 56, 294-299); the apply-all floor (`_APPLY_ALL` 57 — word- or digit-N at 300-301, `_convert_word` 147-154 with two–twenty at 79-99; the floor *replaces* total only when larger, 312-313, never adds); and the cluster dialect — "either"-anchored clusters (`_EITHER` 59) with a live "or" partner (`_OR_PARTNER` 60, `_has_partner` 188-193, `_valid_or` 175-185 excluding hyphen/slash adjacency), cluster cut at `_CHOICE_STOP` `[.;:(!?\n]` (61, 237-239), one item per cluster (302-305).

**Claimed spans** — numbered spans (271) and header spans (278) claim territory before fork finding; `_find_forks` skips any either/or anchor inside a claimed span (235-236, 247-248). Inline spans are claimed at 295 — *after* `_find_forks` runs at 288 — so inline markers never exclude forks.

**The two state lexicons** (measure.py): `_OFFLOAD_PHRASES` = "your design choice", "the choice is yours" (64-67); `_RESOLUTION_MARKERS` = seven markers, "banked with defaults" through "whichever" (69-77). `_state_of` (211-221) is sentence-scoped (`_sentence_of` 196-200, `_sentence_start` 203-208): offload checked **first** (215-217), resolution second (218-220), neither → the fork is priced (221).

**Fork classes** (`_find_forks` 224-257): either-clusters carry `is_item = not resolution` (244) — resolution demotes, offload does not; bare-or joins (no "either" in their sentence, 253-254) are appended with `is_item=False` always (256) — state witnesses, never items.

**Inventory fields** (102-112): `count` (107); `dialects` (108); `offload` — the *phrases* (not clusters), populated **only under cues** (109, 291-293); `resolved` — the *first* resolution name, cue-independent (110, 314-315); `offloaded_forks`/`resolved_forks` — ints computed at 289-290, **before and outside** the cues gate at 292 (the 0.2.1 fields, __init__.py:38-41).

**Advisory keys** (judge.py): `_advisory` (88-105) returns `imperative_initial` (sentence-lead verbs read/apply/file/return/fire/compose/recommend — lexicon 64-72, lead regex 84, counted 96-98), `choice_verbs` (16 forms, 73-78, 99-101), `decision_nouns` (12 nouns, 79-83, 102-104); then 146-147 attach `offloaded_forks` and `resolved_forks` from the Inventory. Five keys total.

**The purity veto's exact fire condition**: lane == "task" (prompt returns first, judge.py:148-157) **and** `inventory.offload` non-empty (judge.py:158) — which transitively requires `dispatch_cues=True` (measure.py:292-293 is the only writer of `offload`) and ≥1 fork with an offload phrase in its sentence. It precedes the ceiling check (158 before 168); the ceiling refusal is `count > max_p`, max_p frozen at 2 (configure.py:45, judge.py:168-181).

# THE KEYING INTERACTIONS

1. **Pin-42 composition** — `offloaded_forks` is measured cuelessly (289) and lands in the advisory at both presets (judge.py:146), but the veto keys the cues-only `offload` tuple (291-293 → judge.py:158). At the plain preset: offloaded_forks ≥ 1 with exit 0 — measured, not refused.
2. **Offload-first precedence** (215-220) — a sentence carrying both prices offloaded; the two fork ints are disjoint per fork; the advisory carries only the counts, never which resolution (the `resolved` name stays Inventory-side, 314-315).
3. **Offload does not demote from count** — an offloaded either-cluster is still `is_item=True` (244) and counts under cues (302-305); only *resolution* demotes. So the same fork can appear as a choice item, an offload-phrase entry, and offloaded_forks ≥ 1 at once.
4. **Witness asymmetry** — a bare-or join counts toward the fork ints but never toward count (256); a fork inside a numbered/header span counts nowhere (235, 247).
5. **Two distinct refusals** — an unresolved either-cluster with *no* marker adds to count (can trip the ceiling, 168) but never the veto; purity (158) shadows the ceiling whenever both fire.
6. **Prompt lane** — same five advisory keys, exit 0 always (148-157): exit_code/ok are policy, never a class signal.
7. **Multi-fork text in the fields** (per-decision-split key): `offloaded_forks ≥ 2` — any mix of either-clusters and bare-or witnesses, each with an offload phrase in its sentence; under cues the `offload` tuple then carries ≥2 phrase entries (293, duplicates possible — phrases, not clusters).
8. **Counted-list bundle in the fields** (per-item-split key): `dialects` names at 274/284/298/304/311 with verbatim items; `count` is their sum, floored by the apply-all N (312-313) — count can exceed the listed items (the floor is a declaration, not items).
9. **Size signals** (staging-discipline key): the Inventory's `count` (107) is the only size int; the advisory carries **no size key** — count reaches the verdict only inside the rendered `found` string (measure.py:128-136 → judge.py:144). From the advisory alone, size is absent — a fact, stated as found.
10. **Delivery surfaces**: check.py's store-form/operational refusals (56-72, 105-163) carry no advisory; only the measured verdict path does (164-165).

# THE DETERMINISTIC KEYING SURFACE

- **Stable, config-independent** (pure functions of the text; same text → same fields, the same-output law — measure.py:23-25, judge.py:25-26): all five advisory keys. The three lexicon counts read the lowered text only (judge.py:92-105); the two fork ints' claimed inputs are the cueless spans alone (numbered 271 + headers 278; inline claimed after fork finding at 295), so identical at both presets — lane and max_p never touch the advisory.
- **Not stable** (policy/preset-gated — never keying inputs): `exit_code`, `ok`, `next_action` (lane/cues/max_p, judge.py:148-181); `count`, `dialects`, `found` (cues add inline + choice + floor, measure.py:292-313); the `offload` tuple (cues-only).
- **Candidate set for keikaku (advisory alone, no text re-read)**: `offloaded_forks` (judge.py:146) — the class split at ≥1, with the veto's cues-carrying caveat; the per-decision split at ≥2; `resolved_forks` (147) — resolved state present; `choice_verbs` + `decision_nouns` + `imperative_initial` (96-104) — the style densities, zero on healthy styles (the silent pass). The per-item split and the staging-discipline keys key on `count`/`dialects`, which the advisory does not carry as it stands.
