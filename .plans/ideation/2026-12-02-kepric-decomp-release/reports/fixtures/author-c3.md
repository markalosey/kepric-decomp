<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — fixtures/author-c3

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T20:15:38Z |
| 2 | report | jikko | 2026-12-02T20:26:07Z |
## Reported by jikko — 2026-12-02T20:26:07Z

# jikko report — packet fixtures/author-c3: THE DENSE BAND'S RUNGS 5-6, THE MID-BAND'S CLOSE

Sitting (c3) of the split mid-band (amendment 52). THREE artifacts landed through one patch (one malformed call refused first — nothing landed on it), the rung-5 pair and the rung-6 single, every row matched; the mid-band (prompt-09 through prompt-18, 10 texts) now stands whole across (c1)/(c2)/(c3).

## The inventory's verdict (the sitting's first act, my own reads)

fixtures/ at the sitting's start carried exactly 15 entries: manifest.json + the 14 texts from sittings (a)/(b)/(c1)/(c2) — prompt-16/17/18 absent, prompt-19/20/21 absent, zero partial files, zero stray bytes; the disk sat exactly at (c2)'s close. The remainder was the whole act (3 texts), composed and landed this session. The manifest read whole (445 lines); the three rows this sitting authors: prompt-16/17/18.

## The artifacts landed (3 files, one patch)

`fixtures/prompt-16-numbered-five.txt` (9 lines) · `fixtures/prompt-17-inline-five.txt` (7 lines) · `fixtures/prompt-18-apply-all-six.txt` (7 lines). The manifest untouched (read-only this sitting; the freeze waits on the post-authoring register-balance judgment, the ruled lane). Every text at the ≥150-word register, its row's word target landed exactly: **420 / 460 / 350**, hand-counted twice (composition, then read-back against the landed bytes) at the (a)/(b) convention — a word = a whitespace token carrying at least one letter or digit; bare em-dashes excluded; the numbered and inline markers counted (digits carried).

## THE CURE'S STANDING, priced first-hand (the dispatch's naming tension, named)

The dispatch names "the cue-colon slash-facet cure" among this sitting's 3 texts; the manifest's rows (the spec the dispatch itself names first) carry the rung-5 pair (prompt-16, prompt-17) and the rung-6 single (prompt-18) — the cure's row (prompt-13, the slash-facet flip) sits at (c2)'s rung-3 batch and STANDS LANDED on disk (340 words, its five slash-split facets and the close teaching the flip — read whole this sitting, unchanged by this sitting's bytes). Amendment 52's own phrasing carries the same echo (the split's wording inherited the superseded (c) sitting's "the cue-colon cure among them," whose 10-text scope did include the cure). I held the manifest (a re-authoring would duplicate (c2)'s landed text and rewrite the ruled allocation); the tension is named here for the judgment lane, never resolved unilaterally. THE CURE IS PRESENT AT THE MID-BAND'S CLOSE — as (c2)'s landed bytes, verified first-hand.

## The 3 texts' shapes, rung by rung

**THE RUNG-5 PAIR:**
- **prompt-16, THE NUMBERED COMPOSITION PLAN AT RUNG 5** (data, 420): THE FIVE — the reconciliation pipeline's rework agreed at five items and only five; **five numbered lines** (the query rebuilt / the exception reports rewired / the balance law pinned in a nightly test / the override log cut over / the shadow copy retired), the cueless bouncer's close teaching the dialect ("the numbered lines fire with no cue, no gate, no help from the frame") and the over-ceiling verdict priced honestly ("the refusal at five is the ceiling telling the truth, not the plan failing it") — numbered lines the only counted dialect, isolation held.
- **prompt-17, THE INLINE-MARKER PLAN AT RUNG 5** (testing, 460): THE SUITE — the integration harness's five flake families carried as **five inline (1)(2)(3)(4)(5) markers** on one line, the cue-gated shape; the close teaches the gate twice over — under the cue-bearing preset the five count whole; "counted cuelessly these same bytes ground to the empty inventory." Inline markers the only counted dialect (pin 7's behavior, the row's note held).

**THE RUNG-6 SINGLE:**
- **prompt-18, THE APPLY-ALL DECLARATION AT RUNG 6** (release-ops, 350): THE RELEASE DAY — the shipping run's six banked chores; **"Apply all six items starting with the notes' broken anchors, the wheel's stale provenance, the migration's missing stamp, the mirror's silent skew, the tag's unprotected push, and the announcement's hand-copied numbers"** — the named-list floor with exactly six names (a measured declaration, never a padded statement, the row's anatomy — the dense band's edge); the close teaches the floor ("the count floored at the named number and never padded above it"). The declaration the only counted dialect (pin 8's behavior, the row's note held).

The register one house style across all three: ALL-CAPS heads (THE FIVE, THE SUITE, THE RELEASE DAY), semicolon chains, em-dashes, the boundary-taught closes; the landed bytes carry **zero "dispatch"** (grep over the three: zero — "the ask", "one sitting", "the frame" per the house).

## The grammar hand-applied at measure.py's own regexes (the engine read whole this sitting; the derivation named as such — a hand derivation, the fire owed at the coordinator's acceptance instrument and the refire lane; corroborated by grep at the same regexes over the landed bytes)

- `_NUMBERED` `^\s*\d+[.)]\s+`: **prompt-16 → 5 matches** (lines 3-7, grep evidence exact); prompt-17/18 → 0 (grep: no matches).
- `_HEADERS` `^(?:PATCH \d+|TASK-\d+[a-z]?|LEG \d+)\s*[—–-]`: 0 across all three (grep: no files found).
- `_INLINE` `\((\d+)\)`: **prompt-17 → exactly the five markers** on line 3 ((1) captures "give … the night" ahead of (2); (2) ahead of (3); (3) ahead of (4); (4) ahead of (5); (5) "fold … named" to the line's end); prompt-16/18 → 0.
- `_APPLY_ALL` `apply all (\w+) items`: **prompt-18 → 1 match** ("Apply all six items", line 1); prompt-16/17 → 0.
- **THE DERIVATIONS:** prompt-16 (plain) → count **5** from numbered lines — cueless, no gate, the bouncer; prompt-17 (junro, cues on) → count **5** from inline markers — under plain the same bytes ground to 0, the cue-gating; prompt-18 (junro, cues on) → floor **6** from the declaration's "six" (`_WORD_NUMBERS`), the named list collected via "starting with" at exactly six names (the "and " and the terminal period stripped by the collector), count **6** — under plain 0, the cue-gating. All prompt lane → exit 0 at every row. would_bounce: prompt-16 TRUE (5 > max_p=2), prompt-17 TRUE (5), prompt-18 TRUE (6). **Every row's expected_count / expected_exit_code / expected_would_bounce matched.**

## The eleven-class scan: ZERO MATCHES

Four grep passes over the three landed texts: (1) the combined class pattern (seat names, member ids, friction handles FR-, citations Q-/CASE_/RFC_/CURE-, private domains hospital/vitals/ndc/facility/macro, jargon systems stream-22/MVI/Keichō/onto-kg/junro/meikai, registry identities gitea/github/kepric, usernames, ISO-date stamps) — zero; (2) the paths/module-names/store-keys pass (/Users/, .venv, site-packages, worktree, junro.py, battery_, MACRO_CATALOG, .json, .plans, tool-ambiguity) — zero; (3) the git-baseline-like pass (`\b[0-9a-f]{7,}\b`) — zero; (4) the house vocabulary pass ("dispatch") — zero. The landed bytes are clean.

## The rotation map (21 of 24 texts authored — the full picture for the judgment lane)

docs 3 (task-01, prompt-05, prompt-11) · **code 4 (task-02, prompt-06, prompt-10, prompt-13)** · infra 2 (task-03, prompt-07) · web 3 (prompt-01, prompt-08, prompt-14) · **data 4 (prompt-02, prompt-09, prompt-12, prompt-16)** · tooling 2 (prompt-03, prompt-15) · **testing 2 (prompt-04, prompt-17)** · **release-ops 1 (prompt-18, the corpus's eighth domain)** — eight distinct domains, 21 texts. The dense band's own spread (prompt-12..18): data 2, code 1, web 1, tooling 1, testing 1, release-ops 1 — no band cluster above 2. Pointer for the freeze's register-balance judgment, carried forward from (b)/(c1)/(c2): the full 24-row allocation lands code at 6 (prompt-19, prompt-21 remain at sitting (d)) and data at 4 (complete at this sitting); infra lands at 3 once prompt-20 lands. THE ≤3 BAR, named again: code stands at 4 across the 21 ((c2)'s named breach, unchanged here), and prompt-16's row lands data at 4 — the same class of tension, the manifest's own allocation the cause in both cases; the full-allocation cluster is the judgment's own fact to weigh (the freeze's lane, unskippable).

## The findings

- **THE DISPATCH'S CURE NAMING vs THE MANIFEST'S ROWS — named, the sitting's headline finding** (priced in its own section above): "the cue-colon slash-facet cure among them" is the superseded (c) sitting's scope-echo; the cure stands landed at (c2) (verified on disk this sitting), and this sitting's 3 texts are the manifest's rung-5 pair + rung-6 single. Held the manifest; named for the judgment lane.
- **One tool-level patch refusal preceded the landing:** the first patch call was malformed (the operation field absent, the diff truncated mid-compose) — the tool refused "Unknown operation: undefined," NOTHING landed on it; the corrected call (the complete three-file diff) applied clean in one patch, zero hunk refusals — (c2)'s precedent shape, recorded again.
- The word targets landed exactly (420 / 460 / 350) on the first composed draft set; the counts hand-verified twice (composition, then read-back against the landed bytes).
- ruff over the tree: All checks passed (fixtures/ carries no Python; the tree unbroken).
- **What this sitting did NOT do:** the local fire (verifier two — no shell lane at the seat and the seat never verifies its own work; the counts above are the grammar's hand-application corroborated by grep at the engine's own regexes; the fire owed at the coordinator's acceptance instrument and the corpus's refire lane); the manifest (untouched — the freeze waits on the register-balance judgment over the authored bytes); the remaining 3 prompt rows prompt-19/20/21 (sitting (d) — the upper band, the 47-shard flagship the longest single authoring); the fixtures README + gallery runner (sitting (e)).

The mid-band closes whole: three texts, three rows matched, the cueless bouncer and the cued pair at rung 5, the apply-all floor at the dense band's edge, the cure's standing priced first-hand, the scan clean, the rotation carried to 21 with its tensions named for the judgment lane. The report closes the sitting.
