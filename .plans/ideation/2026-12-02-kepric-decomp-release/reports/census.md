<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — census

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-10T18:23:25Z |
| 2 | report | tansa | 2026-12-10T18:43:14Z |
## Reported by tansa — 2026-12-10T18:43:14Z

# THE CASE-BLIND SIGNAL CENSUS — tansa (探査), packet `census`, 2026-12-10

Read-only throughout: reads, greps, and the junro `query packets` read op; zero writes, zero creations, zero store mutations. Every count below carries its instrument and its path.

## §0 — THE WALL OUTCOMES FIRST (the refusals verbatim)

Four external reads were attempted, per the protocol. **Three read attempts refused with this identical envelope, verbatim:**

> `The user has specified a rule which prevents you from using this specific tool call. Here are some of the relevant rules [{"permission":"*","action":"allow","pattern":"*"},{"permission":"external_directory","pattern":"*","action":"ask"},{"permission":"external_directory","pattern":"/Users/marklosey/.local/share/opencode/tool-output/*","action":"allow"},{"permission":"external_directory","pattern":"/var/folders/mb/3b37nw4140j4yk2xf34n5mqc0000gn/T/opencode/*","action":"allow"},{"permission":"external_directory","pattern":"/Users/marklosey/projects/kepric/hikari/","action":"allow"},{"permission":"*","action":"deny","pattern":"*"},{"permission":"external_directory","pattern":"/Users/marklosey/.local/share/opencode/tool-output/*","action":"allow"}]`

The refusal fired for: (1) the calibration corpus at `/Users/marklosey/projects/kepric/hikari/.worktrees/tool-ambiguity-reduction/.scratch/decomp-corpus-profile.json` (cited at `.plans/ideation/2026-12-01-kepric-decomp-birth/profile/fire-battery-report.md:17`); (2) the sibling store `/Users/marklosey/projects/kepric/kepric-input/.junro/packets.jsonl`; (3) hikari's store `/Users/marklosey/projects/kepric/hikari/.plans/ideation/2026-12-03-decomp-inversion/.junro/packets.jsonl` (the corpus source texts). (4) A glob under hikari's `.scratch/` returned "No files found" — the wall's silent form (the external tree invisible to the instrument). The wall is the exact condition the refire-gate itself names ("the hikari wall may deny the read — the birth store's profile records the fallback, the fallback named", release `junro.json:33`): **the 3,206-fire corpus is UNREADABLE from this seat; every corpus-level projection below is named as OWED to the host-side refire** (§7). The readable fallback instruments are this tree's own dispatch history, the fixtures corpus, and the profile's published baselines — every bound named.

## §1 — THE CORPORA AND THE INSTRUMENTS

| Corpus | Path | Texts measured |
|---|---|---|
| Birth store dispatch history | `.plans/ideation/2026-12-01-kepric-decomp-birth/.junro/packets.jsonl` (71 events) | 25 dispatch events → 25 task texts + 25 prompt texts |
| Release store dispatch history | `.plans/ideation/2026-12-02-kepric-decomp-release/.junro/packets.jsonl` (210 events) | 67 dispatch events → 67 task + 67 prompt texts |
| Fixtures corpus | `fixtures/*.txt` (24 texts) + `fixtures/manifest.json` (frozen 2026-12-02) | 24 texts, known verdicts per row |

**Denominators: 92 dispatch events (92 task texts, 92 prompt texts) + 24 fixture texts.** Report/gate/result events are not dispatch texts and were excluded by field-scoped patterns (`"task": "…"` / `"prompt": "…"` windows).

**Instruments and their measured bounds.** Counts by grep with telescoping series (line-level ≥k matching; totals = ΣNᵢ, each series closed at its zero). Case-blind via `(?i)` per the casing law (juxts of `.junro/junro.json:141,:153` — the collaborator's rulings, 2026-12-10). Three measured instrument bounds, named: (a) **display truncation** — both read and grep show ~2,000 chars per JSONL line, so deep-prompt occurrences were counted by regex and classified by field-window patterns; verbatim examples below come from the readable window or from the `junro query packets` op, which returns full untruncated prompt text (used for birth line 3 and release line 207). (b) **the JSONL word-boundary blind spot** — a token glued to an encoded `\n` escape fails `\b`-matching; measured empty: `\n(either|alternatively|or)` = **0 occurrences in both corpora**, so the `\b` counts are complete. (c) the task-field window `[^"]*` would truncate at an escaped quote; no task text carries one (verified across all 92 by eye from full reads). One read-back correction was caught under (a) and is folded into §5.

## §2 — ARM 1: ANCHOR RATES (case-blind)

Occurrence counts: **either** — birth task 0, birth prompt 2 (1 text), release task 0, release prompt 12 (2 texts), fixtures 1 (1 text), total **15**. **alternatively** — 0 / 0 / 0 / 5 (2 texts) / 0, total **5**. **bare or** — birth task 1 (1 text), birth prompt 19 (11 texts), release task 1 (1 text), release prompt 61 (27 texts), fixtures 4 (4 texts), total **86**.

Prompt-lane bare-or distribution (exact, series closed): birth — 7 texts ×1, 2 ×2, 2 ×4 = 19; release — 20 ×1, 2 ×2, 1 ×4, 2 ×5, 1 ×10 (line 210), 1 ×13 (line 207) = 61. Rate: **38/92 prompts (41.3%) carry ≥1 bare or; 2/92 task texts (2.2%); 4/24 fixtures (16.7%)**. **either: 3/92 prompts (3.3%); alternatively: 2/92 (2.2%); both 0/92 at the task lane.**

Classification — every either/alternatively occurrence. **Class A — token-naming meta-text (17 of 20 occurrences, 85%):** all in the two dispatches that discuss the signal question itself — release `packets.jsonl:207` (the signals dispatch) and `:210` (the census's own dispatch). Examples verbatim: the vocabulary enumeration "which token anchors count (EITHER / either / bare OR / or / alternatively)" (:207); the collaborator's quoted hypothesis "terms like OR, Either etc." (:207); the casing-law sentence "EITHER and either are one anchor; OR and or are one token" (:210); the resolver-phrase quotes '"either way", "either is fine"' (:207, :210). **Class B — the distributive fence idiom (2 occurrences):** birth `packets.jsonl:3` (shindan's profile dispatch), both read in full via the query op: "no store mutations **at either tree**" and "Nothing persisted from your seat **at either phase**" — either as scope determiner, no choice offered, no or-partner. **Class C — pronominal either (1):** `fixtures/prompt-18-apply-all-six.txt:5` — no partner.

**Valid cluster openers (either/alternatively + or-partner in the same sentence): ZERO.** The or-partner window matched exactly 2 lines — **both false positives of the naive window rule**, both Class-A token-list adjacencies: "(EITHER / either / bare OR / or / alternatively)" (:207) and "either, alternatively, and bare or" (:210). **The either→or window rule's cluster precision on this band: 0/2.** A measured false-positive class for the ruling: vocabulary-enumeration adjacencies (slash/comma-separated token lists) mimic clusters — any cluster rule needs a token-list exclusion.

Bare-or classification: continuation inside an open cluster **0**; sentence-opener (line-start) **0** (`\nor` measured empty); sentence-opener (after period) **0** (`. or` measured empty); and/or idiom **1** (release `:156` "the console script **and/or** the module form"); "more or less" idiom **2** (meta only, :207/:210); ordinary mid-sentence conjunction (unanchored) **83** (e.g. birth task `:11` "the verdict GREEN **or** BLOCKED"; release task `:177` "every gap fixed **or** named as a priced deferral"; `fixtures/prompt-01:1` "whether the index **or** the template dropped them"; `prompt-06:30`, `prompt-07:16`).

**The headline of the anchor arm: on the readable band, either/alternatively NEVER mark a real choice.** 90 of 92 prompts carry neither anchor at all; the 4 anchor-bearing texts carry fence idiom (1), pronominal use (1 fixture), and meta-discussion (2). Bare-or is common but structurally flat — no openers, no continuations, no clusters.

## §3 — ARM 2: CLUSTER ANATOMY

**Valid clusters: 0. Alternatives-per-cluster distribution: N/A (empty). Extent-rule exercise: N/A.** No cluster text exists on the readable band to test the extent rule. The nearest shapes measured: (a) the false-positive token lists above (delimited by slashes/commas, not by the extent rule); (b) the closest real alternative-joins — release `:51` "the collaborator's relay, or the hikari sitting, or authorship from the profile's measured statistics" (a three-way option list, unanchored, mid-sentence — under the ruled shape, bare or never opens, so a non-item) and `fixtures/prompt-02:1` "whether the gap belongs to the loader's window or the feed's schedule" (a two-way investigative choice inside a thin advisory, unanchored).

## §4 — ARM 3: RESOLVER CLASSES

Resolver-phrase scan (whichever / your choice / at your discretion / either is fine / up to you / your call / you decide / your preference / as you see fit / or both), both lanes, all three corpora: **whichever** 2 hits — both meta (the quoted '"whichever list is shorter"' in `:207` and `:210`); **either is fine** 2 hits — both meta; **your choice / at your discretion / your call / up to you / you decide / your preference / as you see fit / or both: 0**. **Genuine resolvers near a real cluster: 0** (no clusters to resolve). **The earned-lexicon lane admits NOTHING on the readable band.** The fixtures carry a resolved-decision *shape* rather than a resolver phrase: "the team **has decided** the third payment is the last" (`prompt-15:1`, `prompt-18:1`, `prompt-20:1`) — decisions already made, the dispatch executing them. A resolver lexicon would ship unearned on this band; only the 3,206-fire refire (owed) can admit entries.

## §5 — ARM 4: VERB DENSITIES

Sentence-initial tokens (case-blind), task lane — enumerated from full reads of all 92 task texts: **the/The ×77, sitting ×12, Fire ×1, Compose ×1, Recommend ×1.** Imperative-initial yield: **3/92 task texts (3.3%)** — "Fire the corpus-profile battery host-side…" (birth `:4`), "Compose the birth build's route…" (birth `:14`), "Recommend the signal architecture…" (release `:207`) — all coordinator-summary imperatives, not work items. (Read-back note: the in-flight count of 75/11 was corrected to 77/12 on the line-by-line recount.)

Sentence-initial candidate imperatives, prompt lane (92 prompts jointly): **62/92 prompts (67.4%) carry ≥1 sentence-initial candidate imperative** (position = after an encoded newline or a period; word set = the 25 candidate verbs). Per-word splits measured: **read 15 lines** (6 newline-branch — "READ FIRST:" birth `:3,:7,:9,:11,:14`, release `:127`; 9 after-period), **apply 1** (release `:27`), **file 1** (release `:36`), **return 2** (the "RETURN:" headers, `:207,:210`). The remaining after-period lines (58 in that branch) are not per-word split — **a display bound, named**. Examples verbatim: "**READ** FIRST-HAND: the repack/refire increment's composed steps…" (release `:127`); "…the ten pins and every expected shape untouched. **Apply** it through patch…" (release `:27`).

Choice tokens (decide/choose/evaluate/recommend + inflections): **decide/decided/deciding** — release prompt 4 texts (incl. `:54`, `:207`, `:210`), fixtures **decided ×4** (`prompt-06:42`, `prompt-15:1`, `prompt-18:1`, `prompt-20:1`); **choose/chose/chosen** — release prompt 2 texts (`:207`, `:210`), fixtures **chosen ×1** (`prompt-06:24`); **evaluate/evaluated** — release prompt 3 texts (incl. `:36` "users **evaluate** on their own dispatches"); **recommend** — birth prompt 3 texts (`:14,:31,:52`), release prompt 6 texts (incl. `:54` "THE RECOMMENDED PLAN", `:57`), task lane **2** (`:54`, `:207`), fixtures **recommended ×1** (`prompt-08:1`). **11/92 prompts (12.0%) carry a choice-verb form** — dominated by process vocabulary and the meta token lists, not offloaded decisions. No other choice-shaped verbs observed beyond the four families (weigh, judge, pick, select appeared only as non-choice senses).

**The verb arm's finding for the ruling:** the register is imperative-saturated at the prompt tier (67% of prompts open a sentence with a candidate imperative) and noun-initial at the task tier (3.3%). A verb-density signal **separates lanes, not fat-from-thin within a lane** — corroborating the profile's measured history (the old 17-verb list's entire live yield: one item on 88/1,664 task texts, all passes, never a veto — `profile/kepric-decomp-birth.md:18-20,:75`) and suisen's advisory-not-item recommendation (recommendations.md §3).

## §6 — ARM 5: CO-OCCURRENCE

Anchor-bearing texts × dialect items (current-grammar counts from `measure.py:41-48` semantics + the manifest's frozen rows): birth `:3` (shindan profile) — either ×2, current items 0, no dialects; release `:207` (signals) — either ×5, alternatively ×2, or ×13, current items **11** (numbered lines: the 3 quoted questions + the 8 asks); release `:210` (this census) — either ×7, alternatively ×3, or ×10, current items 0; `fixtures/prompt-18` — either ×1, 6 items (apply-all); `prompt-01`, `prompt-02` — or ×1 each, 0 items; `prompt-06` — or ×1, 14 items (PATCH/TASK/LEG headers); `prompt-07` — or ×1, 7 items. 4 of 7 anchor-bearing texts carry dialect items — but the only dispatch text where anchors co-occur with counted items is the signals meta-dispatch itself. **Clusters × choice-verbs in the same sentence: 0** (no clusters). The two-witnesses question has no instance on this band to price.

## §7 — ARM 6: THE VERDICT-DELTA PROJECTION

**Under the ruled shape being priced (one decision item per valid unresolved cluster): +0 items on the entire readable band → 0 verdicts move** (all 92 + 24 texts, both lanes — valid clusters measured at zero).

Under the **most aggressive alternative** (any bare-or-bearing text gains one decision item): birth task `:11` 0→1 (pass, ≤ max_p=2); release task `:177` 0→1 (pass); `prompt-01` 0→1 (pass); `prompt-02` 0→1 (pass); `prompt-06` 14→15 (would-bounce either way); `prompt-07` 7→8 (same); `prompt-18` 6→7 (same); `:210` 0→1 (pass). **No measured verdict flips even under the any-or rule.** The remaining or-bearing prompts' current counts were not per-text measured at this seat — bounded by the same arithmetic: a flip requires a text currently at exactly 2 items carrying an or — named as unmeasured, not guessed.

**The 3,206-fire corpus projection: OWED to the host-side refire** — the wall denied the corpus (§0); no corpus number is claimed. What the readable baselines bound structurally: the measured task lattice (profile §2 — 1,576 texts at n_p=0, 88 at n_p=1, **zero at n_p≥2**) means a +1 decision item **cannot flip any task-lane verdict** unless it lands on an 88-class text *and* pushes it to 3; at the prompt tier the would-bounce boundary sits at n_p=2 (118 measured texts), so the ceiling exposure of a +1 rule is **≤118/1,542 (7.65%)** prompt texts, and only if every one carried a valid cluster. The actual rates are the host-side refire's to fire (release `junro.json:33`; the rider standing from the inversion sitting's receipt, `packets.jsonl:203-204`).

## §8 — THE HONEST BOUNDS

**What this census prices on the readable band:** either/alternatively are fence-idiom and meta-discussion tokens that never open a real choice (0 clusters in 116 texts); bare-or is a common, flat, unanchored conjunction (0 openers, 0 continuations, 0 idioms outside meta); the naive either→or window rule's precision is 0/2 with a named false-positive class (token-list adjacencies); the resolver lexicon admits nothing; the verb signal separates lanes (67% vs 3.3%) rather than fat-from-thin; and no verdict moves under any rule strength from anchor-gated to any-or, on every text whose count is measured.

**What remains OWED:** the 3,206-fire corpus's anchor rates per lane, cluster-size distribution, resolver-phrase yields, imperative/choice densities, and the per-row verdict-delta — all owed to the host-side refire at hikari's worktree (the profile's own battery precedent, `profile/kepric-decomp-birth.md:3`). **Instrument bounds named:** the ~2,000-char display window (deep occurrences counted by telescoping regex and classified by window patterns; full texts recovered via the `junro query packets` op where cited); the JSONL `\n`-escape boundary blind spot (measured empty); the after-period sentence-initial per-word split (branch totals measured, per-word splits only for read/apply — the display bound); the unmeasured per-prompt current counts for the non-anchor-bearing or-bearing prompts (bounded arithmetically, not guessed).

## §9 — THE READ-BACK (the recounts, as dispatched)

Samples of every classification class were recounted before this return: **either** — birth `:3` recounted against the full query-op text (2 ✓), release `:207` recounted against the full text (5 ✓), release `:210` recounted against this session's own dispatch text (7 ✓), fixtures `prompt-18:5` visible recount (1 ✓). **alternatively** — `:207` = 2 ✓, `:210` = 3 ✓. **bare-or** — both series closed at zero; the arithmetic re-derived (61 ✓, 19 ✓); line `:210`'s 10 and line `:207`'s 13 recounted token-by-token against the full texts — the recount **caught two in-flight misses** and the counts closed at the measured 10 and 13 ✓. **Resolver** — both "whichever" hits re-verified as meta-quotes ✓. **Choice tokens** — spot-recounts visible ✓. **Sentence-initial task lane** — full re-enumeration of all 92 first words corrected the in-flight count (the ×77, sitting ×12 — the correction shown in §5). **Task-lane cue dialects** — inline-marker and apply-all greps re-verified 0 ✓. The census stands as measured; the corrections are part of the record, not erasures of it.

**The fence:** read-only throughout — every number above was produced by reads, greps, and the read-only `junro query packets` op; zero writes, zero creations, zero modifications, no git, no shell; the four wall refusals recorded verbatim first (§0). This return is the report. [Filed by the convenor from the member's verbatim return — shinko]
