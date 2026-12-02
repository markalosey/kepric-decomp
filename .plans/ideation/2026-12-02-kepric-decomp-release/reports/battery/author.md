<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — battery/author

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T14:03:40Z |
| 2 | report | jikko | 2026-12-02T14:28:18Z |
## Reported by jikko — 2026-12-02T14:28:18Z

# jikko report — packet battery/author: THE GOLDEN BATTERY AUTHORED FRESH

## The file born

`tests/test_golden_battery.py` — **520 lines**, born through patch (one hunk, a new file), **ruff clean at the tree's own gate** (`uv run ruff check .` → All checks passed!, 0 findings); pyright's spawn failure is the known FR-MEM-0002 deferred state (the [project]-less tree — the repack stage's one-act wires the dev legs; the battery's type-green rides the engine + the tool legs). **RED BY CONSTRUCTION, as ruled**: the tree carries no src/ and no engine — the `from kepric_decomp import ...` line fails at pytest collection, never at a fixture-authoring error; the state is named in the file's own docstring (Purpose / Refuses when / Re-run / Touches / Provenance — the five fields). kensho verifies the red run at the battery-gate (jikko never verifies own work).

## The pins' coverage map (the ten, by number; every expected output an inline literal)

- **pin 1** — `test_pin_1_max_p_two_is_the_frozen_policy_ceiling`: the presets' + bare default's max_p == 2; a 3-item numbered text refused (exit 1), a 2-item text passes (exit 0) with the full pass verdict pinned (found = the 2 items cited, next_action = the pass line).
- **pin 2** — `test_pin_2_numbered_list_density_vetoes_doctrine_shaped`: the refusal's expected / found / next_action pinned verbatim; found = "3 work items counted from numbered lines: <the three items cited>" — the count + the dialect + the true items, the found-line law priced (the old "N subjects bundled" wording appears NOWHERE in the file, not even as a negative assertion — the no-poisoning literal scan stays clean).
- **pin 3** — `test_pin_3_single_imperative_passes_at_the_plain_preset`: exit 0 at plain, the empty-inventory found line pinned.
- **pin 4** — `test_pin_4_prose_without_dialects_grounds_to_an_empty_inventory`: semicolon-carrying prose grounds to 0 items and passes — the shard-splitting disease's positive cure pinned (no clause counted).
- **pin 7** — `test_pin_7_inline_lists_count_only_under_cues`: the inline (1)(2)(3) text — 0 items at plain (cues off → pass), 3 items → refusal at junro (cues on), the cued found line pinned with the inline markers named.
- **pin 8** — `test_pin_8_apply_all_floors_the_count_at_n`: "apply all six items" over FOUR named items → counted 6 — the declaration is the count's source (named 4 ≠ count 6: the floor pinned sharp, no synthetic padding possible), refused at junro; plain passes it uncued.
- **pin 9** — `test_pin_9_cues_off_by_default_on_the_plain_preset`: dispatch_cues False on plain AND on the bare `DecompConfig()`, True on junro(); `DecompConfig() == DecompConfig.plain()`; the bare call `run_decomp(text)` ≡ the plain-preset call (H7's ≈-zero seam, pinned by whole-mapping equality).
- **pin 10** — `test_pin_10_explicit_config_is_env_proof`: the dead env surface's own names (DECOMP_ARM, DECOMP_LLM, MEIKAI_DECOMP_LLM, MAX_P, DECOMP_MAX_P, the DECOMP_LOCAL_* and DECOMP_MODEL* set, ASI_BASE_URL, ASI_MAX_TOKENS) + the CLI's TEXT/FILE/TASK/STORE — set to flipping values (MAX_P=9, DECOMP_MAX_P=9) → the explicit-config verdicts identical WHOLE (dict equality), the bare call still refuses at 2 with the widening vars set.
- **pin 11** — `test_pin_11_kwarg_beats_config_beats_preset_presets_frozen`: kwarg max_p=1 > preset's 2 (a two-item list refused); config (dataclasses.replace, max_p=3) > preset (three items pass); kwarg 2 > config 3 (refused); the preset object unchanged after the overrides; the mutation attempt raises FrozenInstanceError (via setattr — ZERO type ignores anywhere in the file).
- **pin 12** — four tests: (a) the three accept branches (the effort dir, the .junro/ dir, the junro.json file) → identical verdicts (whole-mapping equality), the refusal doctrine pinned (the check's expected/found/next_action == the gate's), the route's increments carried as `proposals` (compose/<id> × 3 — the store-read's observable), the whole tree byte-proven unchanged (sha256 hash before == after over junro.json + packets.jsonl); (b) three wrong forms (a missing path, a plain file, a bare directory) → exit 1 doctrine-shaped with path-free literals — never SystemExit(prose); (c) a malformed junro.json at an accepted form → **exit 2** (the check's own operational failure, the fail-open seam shape), byte-proven; (d) the thin task at the store passes, byte-proven.
- **the lane field per H11** — `test_the_lane_field_distinguishes_task_from_prompt`: lane "task" at the default; the `lane="prompt"` override → lane "prompt", exit 0 (the no-default-veto posture — the prompt tier measures), found identical to the task lane's (the same measurement), the prompt-lane next_action pinned ("a veto is the consumer's policy").
- **the determinism law** — `test_same_inputs_same_verdict`: whole-mapping equality across runs (latency_ms exiled by design, so every byte is stable).

## The preset's public name (the naming law)

`DecompConfig.plain()` — the meikai preset's public rename. Its act-statement (carried verbatim in the battery's docstring): **"Plain configures the single-ask checking preset — no dispatch cues, the recognized list dialects alone decide, the frozen ceiling unchanged."** The first word names it: plain. `junro()` keeps its name (the store-format referent, kept per the brief's vocabulary ruling).

## The read-back's findings and fixes

The whole file re-read post-landing (520 lines): the ten pins present by number; every expected output an inline literal (zero snapshot artifacts); the imports naming the seam exactly (run_decomp / check_junro / DecompConfig at line 52; the four consumed fields + lane at DOCTRINE_KEYS; the presets junro() + plain() with the act-statement); the found-line law priced (count + dialects + true items at every refusal, the old wording absent); the exit law priced (exit 1 every refusal doctrine-shaped, exit 2 the operational lane, never prose); the lane field per H11 pinned; the red-by-construction state named in the five-field docstring. **No finding left unfixed**: the two in-draft defects — a negative assertion that would have carried the old refusal string's bytes into the file (a no-poisoning literal-scan hazard), and two `# type: ignore[misc]` suppressions (a zero-suppressions violation) — were corrected BEFORE the landing patch (the assertion removed; setattr used for the mutation attempt); the file on disk carries neither. Two patch refusals preceded the landing (hunk-count checksum mismatches — my counting, never a content change).

## The composition choices (the details the dispatch left to composition, named for the engine's author)

1. **The verdict is a MAPPING (dict) at BOTH entry points** — uniform, JSON-native, schema-compatible with the old check body's consumed keys; keys: expected / found / next_action / exit_code / lane (+ ok); `run_decomp`'s config is optional (None → the default constructor = the plain form).
2. **The found-line format**: "{n} work items counted from {dialects}: {items}" — dialects named in public words (numbered lines / inline markers / the apply-all declaration), items cited verbatim "; "-joined; the zero case: "0 work items counted (no list dialects counted)".
3. **The cue split**: numbered lines count cuelessly; inline markers AND apply-all declarations count only under cues (pin 7's law composed to the whole cued apparatus — the census's old shape).
4. **The single imperative and the no-dialect prose both ground to the EMPTY inventory (0 items)** — the hardcoded verb list's death made behavioral; both pass (the census's pin 3/4 both pinned the pass, never the count).
5. **The store contract's split**: a wrong FORM → exit 1 (teaching, path-free literals); an accepted form with an UNREADABLE record → exit 2 (operational, the fail-open seam — the sizer breaking never blocks the packet plane).
6. **The check's verdict carries `proposals`** — the store's route increments as compose/<id> pointers, in structure order (the composition's CORE item 2, the store-read's observable; the fixture store's junro.json mirrors the real stores' shape — structure → stages → increments).
7. **The prompt lane**: measures (found identical to the task lane's), never refuses by default (exit 0), the consumer-policy teaching in next_action — the ruled (C)+(D) posture; any consumer wiring is a separate named consumer act per H11.

## Left open (honestly)

- The battery is RED; its green is the engine unit's act (engine/build) — the battery-gate verifies the red run's legitimacy first, the green after the engine lands.
- pyright's spawn failure (FR-MEM-0002): the typecheck's real verdict rides the repack stage's dev legs; ruff is green now (0 findings).
- The grammar's header dialects (PATCH N — / TASK-N / LEG N —) are NOT pinned in the battery — they are the engine unit's grammar per Q-release-grammar's ruling, graded at the corpus re-fire; the battery pins the census's ten measured behaviors alone, per the battery-gate's condition.
- No CLI pins: the JunroArgumentParser form and the bare-env-var-defaults death are engine-gate conditions; the battery pins the env-surface death at the API tier only.
- Zero store writes, zero git, no cycle-generated files touched; the old package at kepric-clarity read never (its behaviors came from the birth store's measured records — the no-poisoning law held by construction: every fixture's text and every doctrine literal is new prose).
