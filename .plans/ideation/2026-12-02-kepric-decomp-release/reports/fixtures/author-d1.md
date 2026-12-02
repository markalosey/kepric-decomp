<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — fixtures/author-d1

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T20:42:05Z |
| 2 | report | jikko | 2026-12-02T20:50:08Z |
## Reported by jikko — 2026-12-02T20:50:08Z

# jikko report — packet fixtures/author-d1: THE SPLIT UPPER BAND'S LIGHTER PAIR, 2 TEXTS LANDED WHOLE

Sitting (d1) of the split upper band (amendment 53; the 3-text sitting (d) superseded). TWO artifacts landed through one patch (one malformed call refused first — nothing landed on it), the semicolon-shard cure and the apply-all-eight, every row matched; the upper band's remainder is the flagship alone (prompt-21, the next sitting's lane).

## The inventory's verdict (the sitting's first act, my own reads)

fixtures/ at the sitting's start carried exactly 22 entries: manifest.json + the 21 texts from sittings (a)/(b)/(c1)/(c2)/(c3) — task-01-advisory-long, task-02-advisory-short, task-03-imperative, prompt-01 through prompt-05 advisory-short, prompt-06-header-flagship, prompt-07-header-series, prompt-08-thin-long, prompt-09-one-item, prompt-10-boundary-numbered, prompt-11-boundary-inline, prompt-12-numbered-three, prompt-13-slash-facets, prompt-14-inline-four, prompt-15-apply-all-four, prompt-16-numbered-five, prompt-17-inline-five, prompt-18-apply-all-six. prompt-19/20/21 ABSENT, zero partial files, zero stray bytes, zero (d) residue — the superseded sitting left NOTHING on disk (double-empty, the disk state now priced first-hand); the disk sat exactly at (c3)'s close. The remainder was the whole act (2 texts), composed and landed this session. The manifest read whole (445 lines); the two rows this sitting authors: prompt-19/prompt-20.

## The artifacts landed (2 files, one patch)

`fixtures/prompt-19-semicolon-shards.txt` (9 lines) · `fixtures/prompt-20-apply-all-eight.txt` (7 lines). The manifest untouched (read-only this sitting; the freeze waits on the post-authoring register-balance judgment, the ruled lane). Each text at its row's word target landed exactly: **580 / 390**, hand-counted twice (composition, then read-back against the landed bytes) at the (a)/(b) convention — a word = a whitespace token carrying at least one letter or digit; bare em-dashes excluded.

## The 2 texts' shapes

- **prompt-19, THE SEMICOLON-SHARD CURE** (code, 580, plain): THE REWORK — the search service's ranking drift, one pass with seven faces riding semicolons (the stopword prune / the weights' derivation from the click log / the index grain off the document's stamp / the highlighter's measure / the suggest window pinned / the nightly size diff / the canary re-run) — the anatomy the retired grammar counted as seven shards, the named 577-word instance's class; the close teaches the cure twice over: "an older grammar would have read the semicolons as shards, counted seven, and refused the pass as fat... the shipped grammar counts lists and never prose... the count is zero, and the pass measures thin," and the anti-shard law's own honesty: "a list is a decision an author makes, never a punctuation mark left behind." Zero counted dialects in the text (isolation held: no numbered lines, no headers, no inline markers, no apply-all — the bytes fire 0 under BOTH presets).
- **prompt-20, THE APPLY-ALL-EIGHT** (infra, 390, junro): THE STANDBY — the failover leg's standing friction banked whole at eight chores; the declaration names exactly eight: "Apply all eight items starting with the standby's stale certificates, the firewall's unnamed openings, the DNS's hand-copied addresses, the restore path's untested drill, the load balancer's dead checks, the secrets' unrotated ages, the runbook's dead links, and the rota's uncovered nights" — the named-list floor at exactly eight names (a measured declaration, never a padded statement); the close teaches the floor's agreement AND the cue-gating ("the floor is cue-gated: under the cues the eight count whole; counted cuelessly these same bytes ground to the empty inventory"). The declaration the only counted dialect (pin 8's behavior, the row's note held).

The register one house style across both: ALL-CAPS heads (THE REWORK, THE STANDBY), semicolon chains, em-dashes, the boundary-taught closes; the landed bytes carry zero "dispatch" (grep over the two: zero — "the ask", "one sitting", "the frame", "the page" per the house).

## The grammar hand-applied at measure.py's own regexes (the engine read whole this sitting; the derivation named as such — a hand derivation, the fire owed at the coordinator's acceptance instrument and the refire lane; corroborated by grep at the same regexes over the landed bytes)

- `_NUMBERED` `^\s*\d+[.)]\s+`: 0 across both (grep: no matches).
- `_HEADERS` `^(?:PATCH \d+|TASK-\d+[a-z]?|LEG \d+)\s*[—–-]`: 0 across both (grep: no files found).
- `_INLINE` `\((\d+)\)`: 0 across both (grep: no matches).
- `_APPLY_ALL` `apply all (\w+) items`: **prompt-20 → 1 match** ("Apply all eight items", line 1); prompt-19 → 0.
- `_STARTING_WITH` `starting with (.+)`: **prompt-20 → exactly one occurrence** (the declaration's own, line 1, to the line's end); prompt-19 → 0.
- **THE DERIVATIONS:** prompt-19 (plain, cues off) → count **0**, the empty inventory — no dialect fires, the semicolon chain is prose under the anti-shard law (pin 4's behavior; the same bytes ground to 0 under the junro preset too — no cue-gated shapes present, the isolation held). prompt-20 (junro, cues on) → floor **8** from the declaration's "eight" (`_WORD_NUMBERS`), the named list collected via "starting with" at exactly eight names (the "and " and the terminal period stripped by the collector), no other dialects → count **8** — under plain the same bytes ground to 0, the cue-gating. Both prompt lane → exit 0 at every row. would_bounce: prompt-19 FALSE (0 ≤ max_p=2), prompt-20 TRUE (8 > 2). **Every row's expected_count / expected_exit_code / expected_would_bounce matched** (0/0/false and 8/0/true per the rows).

## The eleven-class scan: ZERO MATCHES

Four grep passes over the two landed texts: (1) the combined class pattern (seat names, member ids, friction handles FR-, citations Q-/CASE_/RFC_/CURE-, private domains hospital/vitals/ndc/facility/macro, jargon systems stream-22/MVI/Keichō/onto-kg/junro/meikai, registry identities gitea/github/kepric, usernames, ISO-date stamps) — zero; (2) the paths/module-names/store-keys pass (/Users/, .venv, site-packages, worktree, junro.py, battery_, MACRO_CATALOG, .json, .plans, tool-ambiguity) — zero; (3) the git-baseline-like pass (`\b[0-9a-f]{7,}\b`) — zero; (4) the house vocabulary pass ("dispatch") — zero. The landed bytes are clean.

## The rotation map (23 of 24 texts authored — the flagship pending)

docs 3 (task-01, prompt-05, prompt-11) · **code 5 (task-02, prompt-06, prompt-10, prompt-13, prompt-19)** · **infra 3 (task-03, prompt-07, prompt-20)** · web 3 (prompt-01, prompt-08, prompt-14) · data 4 (prompt-02, prompt-09, prompt-12, prompt-16) · tooling 2 (prompt-03, prompt-15) · testing 2 (prompt-04, prompt-17) · release-ops 1 (prompt-18) — eight distinct domains, 23 texts (3+5+3+3+4+2+2+1 = 23, hand-verified; the arithmetic wrapper refused uniformly — "No module named kepric_calculate", the known FR-MEM-0008 [project]-less state whose dev-extra rides the repack one-act, the (a)/(b) precedent, named, not filed). The upper band's own spread: code (the cure side, plain) and infra (the cue-bouncer side) — the band's two sides at two domains, per the manifest's own rows. Pointer for the freeze's register-balance judgment, carried forward from (b)/(c1)/(c2)/(c3): the full 24-row allocation lands code at 6 (the flagship prompt-21 remains, the last row) and data at 4 (complete); infra completes at 3 this sitting. THE ≤3 BAR, named again: code stands at 5 across the 23 ((c2)'s named breach, grown by this sitting's own row — the manifest's allocation the cause, held), and data at 4 — the same class of tension; the full-allocation cluster is the judgment's own fact to weigh (the freeze's lane, unskippable).

## The findings

- **One tool-level patch refusal preceded the landing:** the first patch call was malformed (the operation field absent, the diff truncated mid-compose) — the tool refused "Unknown operation: undefined," NOTHING landed on it; the corrected call (the complete two-file diff) applied clean in one patch, zero hunk refusals — (c2)/(c3)'s precedent shape, recorded again.
- The word targets landed exactly (580 / 390) on the first composed draft set; the counts hand-verified twice (composition, then read-back against the landed bytes — the landed lines match the composition verbatim).
- The apostrophe convention priced at the corpus's own bytes: the landed texts carry the typographic apostrophe, matched in this sitting's bytes (the grep instrument normalizes the two forms — priced by the read-back's rendering instead).
- ruff over the tree: All checks passed (fixtures/ carries no Python; the tree unbroken).
- fixtures/ at the close: exactly 24 entries — manifest.json + 23 texts, prompt-19/20 present and named exactly, prompt-21 (the flagship) the corpus's one absent row.
- **What this sitting did NOT do:** the local fire (verifier two — no shell lane at the seat and the seat never verifies its own work; the counts above are the grammar's hand-application corroborated by grep at the engine's own regexes; the fire owed at the coordinator's acceptance instrument and the corpus's refire lane); the manifest (untouched — the freeze waits on the register-balance judgment over the authored bytes); the flagship prompt-21 (the 47-shard composition plan, the corpus's longest single authoring — the next sitting's lane); the fixtures README + gallery runner (sitting (e)).

The lighter upper pair lands whole: two texts, two rows matched, the false-fat cure at the extreme register (the anti-shard pin, fired 0) and the cue-bouncer floor at exactly eight names, the scan clean, the rotation carried to 23 with its tensions named for the judgment lane. The report closes the sitting.
