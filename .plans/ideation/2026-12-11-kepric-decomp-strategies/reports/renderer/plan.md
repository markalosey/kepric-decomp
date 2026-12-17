<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — renderer/plan

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T20:42:55Z |
| 2 | report | keikaku | 2026-12-17T20:48:43Z |
## Reported by keikaku — 2026-12-17T20:48:43Z

# THE RENDERER PLAN (packet renderer/plan, 2026-12-17)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the five stable advisory keys and the cueless numbered/header counts (measure.py:270-285) match rikai's mechanism read whole; the multi-fork gap as the one true gap, the partial in-test gaps (size-band, bundle family), the healthy pass-silent set, and prompt-06/prompt-19's size-band anatomy match tansa's census verbatim; the refire condition cited (the strategies advisory at the union, tripwires silent) matches G-RENDERER-ENGINE's gate text; the precedence decomposition (per-decision ≥2 superseding class ≥1) composes with the offload-first precedence rikai's read filed.]

THE RETURN VERBATIM:

## Ask 1 — THE API SURFACE, RECOMMENDATION FIRST

**Recommendation: a `strategy` field at the verdict, NOT a compose op.** The renderer keys the ruled strategy to the verdict's signal mix at emission time; the advisory already carries the five stable keys, and the strategies mapping is a pure function of that mix (same inputs → same strategy, the same-output law). A `strategy` field on the measured verdict (judge.py's verdict dict, after the advisory) costs one writer and zero re-reads — the renderer consults `verdict["strategy"]`, the gate's refire condition (strategies advisory at the union, tripwires silent) is served because the field is computed from stable, config-independent keys only, so `make refire` on the strategies surface changes nothing preset-gated.

**The shapes named:** (a) *Strategy field at the verdict* — lives in judge.py's verdict assembly; touches the verdict dict and the renderer's read; refire serves it because the field derives from the advisory's five stable keys, so tripwires (exit_code/next_action/count/dialects/found) stay silent. (b) *Compose op* — a new op that composes verdict + strategy into a rendered artifact; touches the op surface and the hand's refire (a new artifact the make refire must know, a wider blast radius). (c) *Both* — the field plus an op; deferred: the op only earns itself if a composed artifact is asked for later.

**Against-instinct, named plainly:** the instinct is to compose (an op feels like "the renderer emits"), but composing is a mutation surface the tripwires must then cover and the battery must pin — while the field is one deterministic read. The compose op is deferral-shaped: earn it when a composed-artifact ask arrives, not now.

## Ask 2 — THE KEYING DECOMPOSITION

All keys read the advisory's five stable fields (`offloaded_forks`, `resolved_forks`, `choice_verbs`, `decision_nouns`, `imperative_initial`), never the preset-gated fields (`exit_code`, `ok`, `next_action`, `count`, `dialects`, `found`, `offload`).

- **Class split — `offloaded_forks ≥ 1`.** Caveat carried: the veto's fire is cue-gated (`offload` non-empty requires cues), so at the plain preset this key means *measured, not refused* — the renderer emits the class-split strategy on the signal, the refusal itself remains the judge's cue-gated act.
- **Per-decision split — `offloaded_forks ≥ 2`.** Same caveat; disjoint from the class split only by the ≥2 bound (precedence: the multi-fork mix fires the per-decision split, superseding the class split's ≥1 — offload-first precedence mirrors measure's own).
- **Per-item split — the counted-list mix.** The advisory does not carry `count`/`dialects`. Three lanes, decomposed: (i) extend the advisory with stable cueless keys — the numbered/header dialect counts are computed cuelessly at both presets (measure.py:270–285), so a cueless `counted_items` int attached beside the fork ints is stable and cheap; (ii) the Inventory in hand at the judge — judge.py already holds the Inventory, so a stable count could be attached without advisory changes; (iii) the renderer takes the Inventory direct — a wider coupling, refused (the renderer's surface is the verdict, not the Inventory). **Recommendation: lane (i), the advisory extended with the cueless counted-items int** — one stable key, same shape as the fork ints, tripwires silent because it is computed outside the cues gate. **Composition hazards carried whole:** the witness asymmetry (bare-or joins count toward fork ints but never count), the claimed-span exclusion (forks inside numbered/header spans count nowhere), and the preset-gated `count` (cues add inline/choice/floor) never keying — the stable key is the cueless core only.
- **Staging discipline — the size/stall mix.** The advisory carries no size key; size reaches the verdict only inside the found string. Recommendation: the renderer does NOT key staging on the advisory — the staged-order strategy rides the verdict's existing refusal path (a bounced fat text already carries the next-action; the staging prescription attaches there), and the anti-shard law (prompt-19: count 0, pass — size alone never fires) is honored by construction because the key is the refusal's own signals, never raw size. If a stable size key is later wanted, it is a follow-up question, not this build.

## Ask 3 — THE BUILD UNITS (battery-first)

1. **Battery unit** (first — RED by construction): each strategy pinned at its mix fixture — class split at `OFFLOADED_FORK`/task-s1 (exit 1, purity veto); per-decision split at the NEW multi-fork fixture (authored per the census's gap — the one true gap); per-item split at the numbered family (pin a multi-item bundle constant, the partial gap named: only the one-line `NUMBERED_CHOICE_LINE` probe exists); staging at prompt-06 (the only corpus size-band row); healthy pass-silent set pinned (task-s2–s6 verbatim the in-test constants, plus the prose rows); determinism pin (same inputs → same strategy bytes). Provenance: the field cites Q-release-strategies' ruling, tansa's census, rikai's mechanism read.
2. **Engine unit** (authored TO the battery): the strategy field's writer in judge.py + the advisory extension (cueless counted-items int); naming law held (first word of the act-statement); five-field docstrings (Purpose/Refuses when/Re-run/Touches/Provenance); ruff + pyright clean at zero findings.
3. **Refire unit** (last): the hand's `make refire` updated for the new field — the strategies advisory at the union, tripwires silent, the labeled band keyed; verified by a refire run whose diff shows only the intended surfaces.

## Ask 4 — THE FIXTURE GAP'S DISPOSITION

- **Multi-fork mix's home: the in-test constant is the battery's floor** — a two-fork offloaded text (two either-clusters, each with an offload phrase in its sentence; optionally one bare-or witness to pin the asymmetry) authored as a battery constant; the corpus row is a follow-up question, decomposed as a manifest-curation act per the warm-up's s1–s6 precedent (curate a `task-sX-multi-fork.txt` row with `expected_*` fields, verified by `run_gallery.py` PASS/FLIP).
- **Partial gaps named, not silently folded:** the size-band and multi-item-bundle in-test constants are authored alongside the multi-fork constant in the battery unit (the census's second gap), so every strategy is pinned at its mix in-test; the corpus homes already exist.

Nothing written, nothing created — reads only, both inputs read whole, the plan is this message.
