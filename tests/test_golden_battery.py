"""The golden battery — the release's first artifact, the engine's spec.

Purpose:
    Pin the live measured behaviors — the ten census §7 pins (candidates
    1, 2, 3, 4, 7, 8, 9, 10, 11, 12; 5-6 died with the LLM lane per
    Q-determinism; candidate 13 is consumer-tier) — as inline
    expected-output literals against the not-yet-born seam, so the engine
    is authored TO this battery: run_decomp(text, config, **overrides) and
    check_effort(store, task, config) return one verdict shape — a mapping
    carrying the four consumed fields expected / found / next_action /
    exit_code plus the lane field (task | prompt, per H11); DecompConfig
    is a frozen dataclass whose presets are cued() (the dispatch-cue preset,
    cue dialects on) and plain() — the meikai preset's public rename per
    the naming law, named for the first word of its act-statement: "Plain
    configures the single-ask checking preset — no dispatch cues, the
    recognized list dialects alone decide, the frozen ceiling unchanged."

Refuses when:
    RED BY CONSTRUCTION — the engine does not exist yet: the kepric_decomp
    import cannot resolve, so pytest fails this battery at collection
    against the absent module, never at a fixture-authoring error — the
    legitimate first verification (suisen's caveat, priced); the green
    arrives only when the engine lands. Zero snapshot files, zero
    suppressions, zero skips (Q-release-first's ruling: inline literals).

Re-run:
    pytest tests/test_golden_battery.py — deterministic (same inputs,
    same bytes; latency_ms is exiled from the contract), no network,
    no store writes (pin 12 byte-proves the check-never-writer law).

Touches:
    tests/test_golden_battery.py alone; every fixture's text authored new
    this effort — zero bytes from the old package at kepric-clarity
    (READ-ONLY REFERENCE, never copied; the no-poisoning law absolute).

Provenance:
    jikko (execute), packet battery/author, effort kepric-decomp-release,
    2026-12-02 — composed from the birth store's measured records: the
    census's §7 (the ten live pins), the profile's dialects and exit-law
    shapes, the ruled brief's found-line law, H2 (the schema-compatible
    seam), H7 (the rename's ≈-zero seam cost), H11 (the lane field),
    Q-release-first (inline literals), Q-release-grammar (no synthetic
    floors, items never prose shards).
    jikko (execute), packet public/walk-fix, 2026-12-02 — the
    unnamed-N pin rides amendment 76's spec-byte ruling (the
    amendment-43 pattern): the dangling-colon edge the blind walk
    caught at ASK 4f (dist/walk-log.txt:101), the empty citation
    arm's omission pinned verbatim.
    shinko (convenor), packet battery/signals, 2026-12-11 — pins
    17-37, the signal battery: the four rulings of 2026-12-11 as
    behaviors (the cluster dialect, the two lexicons, the purity
    veto, the advisory fields), authored RED by the exact-task
    apply, greened by the engine build (amendment 106).
    jikko (execute), packet renderer/battery, effort
    kepric-decomp-strategies, 2026-12-17 — pins 46-56, the
    strategy battery: authored RED by construction per
    Q-renderer-design's ruling (the enum three members + null,
    the keying map, the amended fixture set), composed from
    tansa's fixture census, rikai's mechanism read, the two
    reviews (renderer/review-suisen, renderer/review-hyoka), and
    Q-release-strategies — the strategies leg whole.
"""

import dataclasses
import hashlib
import pathlib

import pytest

from kepric_decomp import DecompConfig, check_effort, run_decomp

# --- the fixtures: authored-fresh prose, the measured dialects' shapes ---

THREE_ITEM_NUMBERED = (
    "Renew the query catalog in one pass:\n"
    "1. Add the facility cost view to the catalog index\n"
    "2. Extend the macro loader with the new entry\n"
    "3. Cover both additions with unit tests\n"
)

TWO_ITEM_NUMBERED = (
    "Refresh the docs listing in one pass:\n"
    "1. Update the README install section\n"
    "2. Correct the exit-code table\n"
)

SINGLE_IMPERATIVE = "Cap the config parser at the documented keys before this release."

NO_DIALECT_PROSE = (
    "The gate reads a dispatch, counts the work items its dialects show, "
    "and refuses the fat ones; every refusal teaches the route forward; "
    "the check never writes the record it reads; the verdict is the same "
    "for the same inputs."
)

INLINE_THREE = (
    "THE ACT, one sitting: (1) survey the pin set (2) draft the refusal "
    "shape (3) record the coverage map"
)

APPLY_ALL_SIX = (
    "The register's fix list lands whole this sitting: apply all six items, "
    "starting with the parser split, the resolver guard, the exit-code "
    "merge, and the coverage sweep."
)

APPLY_ALL_EIGHT_UNNAMED = (
    "The migration's tail lands as one act: apply all eight items "
    "from the register's plan, every name staying in the plan itself."
)


# --- the doctrine literals: every expected output, pinned verbatim ---

DOCTRINE_KEYS = ("expected", "found", "next_action", "exit_code", "lane")

EXPECTED_CEILING_TWO = (
    "at most 2 work items per dispatch (the policy ceiling, max_p=2)"
)

FOUND_EMPTY = "0 work items counted (no list dialects counted)"

NEXT_ACTION_PASS = "proceed with the dispatch (one sized ask)"

NEXT_ACTION_REFUSE_TWO = (
    "decompose the dispatch into separate dispatches of one work item "
    "each, one at a time (the ceiling, max_p=2, is policy)"
)

NEXT_ACTION_PROMPT_LANE = (
    "proceed with the dispatch (the prompt tier measures; a veto is the "
    "consumer's policy)"
)


def _assert_doctrine(verdict: object) -> dict[str, object]:
    """The verdict is a mapping carrying the seam's fields, every one."""
    assert isinstance(verdict, dict), "the verdict must be a mapping"
    for key in DOCTRINE_KEYS:
        assert key in verdict, f"the verdict body must carry {key!r}"
    mapping: dict[str, object] = verdict
    return mapping


# --- pin 1: MAX_P=2 the frozen policy ceiling ---


def test_pin_1_max_p_two_is_the_frozen_policy_ceiling() -> None:
    assert DecompConfig().max_p == 2
    assert DecompConfig.plain().max_p == 2
    assert DecompConfig.cued().max_p == 2
    fat = _assert_doctrine(run_decomp(THREE_ITEM_NUMBERED, DecompConfig.cued()))
    assert fat["exit_code"] == 1
    assert fat["lane"] == "task"
    thin = _assert_doctrine(run_decomp(TWO_ITEM_NUMBERED, DecompConfig.cued()))
    assert thin["exit_code"] == 0
    assert thin["lane"] == "task"
    assert thin["found"] == (
        "2 work items counted from numbered lines: "
        "Update the README install section; Correct the exit-code table"
    )
    assert thin["next_action"] == NEXT_ACTION_PASS


# --- pin 2: numbered-list density → veto, doctrine-shaped ---


def test_pin_2_numbered_list_density_vetoes_doctrine_shaped() -> None:
    verdict = _assert_doctrine(
        run_decomp(THREE_ITEM_NUMBERED, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 1
    assert verdict["ok"] is False
    assert verdict["lane"] == "task"
    assert verdict["expected"] == EXPECTED_CEILING_TWO
    assert verdict["found"] == (
        "3 work items counted from numbered lines: "
        "Add the facility cost view to the catalog index; "
        "Extend the macro loader with the new entry; "
        "Cover both additions with unit tests"
    )
    assert verdict["next_action"] == NEXT_ACTION_REFUSE_TWO


# --- pin 3: single imperative → pass at the plain preset ---


def test_pin_3_single_imperative_passes_at_the_plain_preset() -> None:
    verdict = _assert_doctrine(
        run_decomp(SINGLE_IMPERATIVE, DecompConfig.plain())
    )
    assert verdict["exit_code"] == 0
    assert verdict["ok"] is True
    assert verdict["lane"] == "task"
    assert verdict["expected"] == EXPECTED_CEILING_TWO
    assert verdict["found"] == FOUND_EMPTY
    assert verdict["next_action"] == NEXT_ACTION_PASS


# --- pin 4: prose with no list dialects grounds to an empty inventory ---


def test_pin_4_prose_without_dialects_grounds_to_an_empty_inventory() -> None:
    verdict = _assert_doctrine(
        run_decomp(NO_DIALECT_PROSE, DecompConfig.plain())
    )
    assert verdict["exit_code"] == 0
    assert verdict["ok"] is True
    assert verdict["expected"] == EXPECTED_CEILING_TWO
    assert verdict["found"] == FOUND_EMPTY
    assert verdict["next_action"] == NEXT_ACTION_PASS
    # the semicolon clauses in the fixture are prose, never shards:
    # none of them is counted (the found line pins the empty inventory).


# --- pin 7: inline-list items count only under cues ---


def test_pin_7_inline_lists_count_only_under_cues() -> None:
    uncued = _assert_doctrine(
        run_decomp(INLINE_THREE, DecompConfig.plain())
    )
    assert uncued["exit_code"] == 0
    assert uncued["found"] == FOUND_EMPTY
    cued = _assert_doctrine(
        run_decomp(INLINE_THREE, DecompConfig.cued())
    )
    assert cued["exit_code"] == 1
    assert cued["ok"] is False
    assert cued["expected"] == EXPECTED_CEILING_TWO
    assert cued["found"] == (
        "3 work items counted from inline markers: "
        "survey the pin set; draft the refusal shape; record the coverage map"
    )
    assert cued["next_action"] == NEXT_ACTION_REFUSE_TWO


# --- pin 8: apply-all-N floors the count at N ---


def test_pin_8_apply_all_floors_the_count_at_n() -> None:
    uncued = _assert_doctrine(
        run_decomp(APPLY_ALL_SIX, DecompConfig.plain())
    )
    assert uncued["exit_code"] == 0
    assert uncued["found"] == FOUND_EMPTY
    verdict = _assert_doctrine(
        run_decomp(APPLY_ALL_SIX, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 1
    assert verdict["ok"] is False
    assert verdict["expected"] == EXPECTED_CEILING_TWO
    assert verdict["found"] == (
        "6 work items counted from the apply-all declaration: "
        "the parser split; the resolver guard; the exit-code merge; "
        "the coverage sweep"
    )
    assert verdict["next_action"] == NEXT_ACTION_REFUSE_TWO


# --- pin 8's unnamed-N edge: the declaration that names no items ---
#
# The blind walk caught this edge at ASK 4f (dist/walk-log.txt:101 —
# the found line "8 work items counted from the apply-all
# declaration: " with the citation arm empty, the colon dangling);
# amendment 76's sitting 1 rules the arm omitted when empty. The
# fixture's prose is authored new; the defect is the walk's measured
# claim.


def test_pin_8_unnamed_apply_all_omits_the_empty_citation_arm() -> None:
    uncued = _assert_doctrine(
        run_decomp(APPLY_ALL_EIGHT_UNNAMED, DecompConfig.plain())
    )
    assert uncued["exit_code"] == 0
    assert uncued["found"] == FOUND_EMPTY
    verdict = _assert_doctrine(
        run_decomp(APPLY_ALL_EIGHT_UNNAMED, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 1
    assert verdict["ok"] is False
    assert verdict["expected"] == EXPECTED_CEILING_TWO
    assert verdict["found"] == (
        "8 work items counted from the apply-all declaration"
    )
    assert verdict["next_action"] == NEXT_ACTION_REFUSE_TWO


# --- pin 9: cues off by default on the plain preset ---


def test_pin_9_cues_off_by_default_on_the_plain_preset() -> None:
    plain = DecompConfig.plain()
    assert plain.dispatch_cues is False
    assert plain.max_p == 2
    assert plain.lane == "task"
    assert DecompConfig() == plain
    assert DecompConfig.cued().dispatch_cues is True
    # the bare call resolves to the default constructor: the two chat
    # forms are identical and cue-less (the rename's ≈-zero seam cost).
    assert run_decomp(SINGLE_IMPERATIVE) == run_decomp(SINGLE_IMPERATIVE, plain)


# --- pin 10: the explicit config is env-proof ---


ENV_SURFACE = (
    "DECOMP_ARM",
    "DECOMP_LLM",
    "MEIKAI_DECOMP_LLM",
    "MAX_P",
    "DECOMP_MAX_P",
    "DECOMP_LOCAL_TAU_VETO",
    "DECOMP_LOCAL_TAU_SKIP",
    "DECOMP_LOCAL_NUMBERED_SCORE",
    "DECOMP_LOCAL_VETO",
    "DECOMP_LOCAL_SKIP",
    "DECOMP_MODEL",
    "DECOMP_MODEL_FALLBACK",
    "DECOMP_LOCAL_BASE",
    "ASI_BASE_URL",
    "ASI_MAX_TOKENS",
    "TEXT",
    "FILE",
    "TASK",
    "STORE",
)


def test_pin_10_explicit_config_is_env_proof(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    for var in ENV_SURFACE:
        monkeypatch.delenv(var, raising=False)
    clean = run_decomp(THREE_ITEM_NUMBERED, DecompConfig.cued())
    for var in ENV_SURFACE:
        monkeypatch.setenv(var, "1")
    monkeypatch.setenv("MAX_P", "9")
    monkeypatch.setenv("DECOMP_MAX_P", "9")
    dirty = run_decomp(THREE_ITEM_NUMBERED, DecompConfig.cued())
    assert dirty == clean
    bare = run_decomp(THREE_ITEM_NUMBERED)
    assert bare == run_decomp(THREE_ITEM_NUMBERED, DecompConfig.plain())
    assert bare["exit_code"] == 1


# --- pin 11: kwarg > config > preset, the presets frozen ---


def test_pin_11_kwarg_beats_config_beats_preset_presets_frozen() -> None:
    preset = DecompConfig.cued()
    # kwarg > preset: the kwarg's max_p=1 refuses a two-item list.
    tightened = _assert_doctrine(
        run_decomp(TWO_ITEM_NUMBERED, preset, max_p=1)
    )
    assert tightened["exit_code"] == 1
    # config > preset: a config built from the preset at max_p=3 passes.
    widened = dataclasses.replace(preset, max_p=3)
    passed = _assert_doctrine(run_decomp(THREE_ITEM_NUMBERED, widened))
    assert passed["exit_code"] == 0
    # kwarg > config: the kwarg's max_p=2 beats the config's max_p=3.
    refused = _assert_doctrine(
        run_decomp(THREE_ITEM_NUMBERED, widened, max_p=2)
    )
    assert refused["exit_code"] == 1
    # the preset object itself is unchanged after the kwarg override.
    assert preset.max_p == 2
    # the presets are immutable: a mutation attempt refuses.
    with pytest.raises(dataclasses.FrozenInstanceError):
        setattr(preset, "max_p", 5)


# --- pin 12: the check never writes the store, byte-proven ---


STORE_SHELL = """{
  "id": "fixture-effort",
  "title": "a throwaway effort for the battery's store contract",
  "status": "executing",
  "instance": 1,
  "worktree": "fixture",
  "stages": [],
  "gates": {},
  "checkpoints": [],
  "open_questions": [],
  "amendments": [],
  "structure": [
    {
      "id": "build",
      "purpose": "the fixture route's single stage",
      "entry_condition": "none",
      "increments": [
        {"id": "build/pins", "gate": "pins-gate", "owner": "author", "steps": []},
        {"id": "build/engine", "gate": "engine-gate", "owner": "author", "steps": []},
        {"id": "build/refire", "gate": "refire-gate", "owner": "author", "steps": []}
      ]
    }
  ]
}
"""

STORE_LEDGER = (
    '{"op": "dispatch", "packet": "build/pins", "member": "author", '
    '"task": "the fixture ledger first probe", "actor": "coordinator", '
    '"timestamp": "2026-11-01T00:00:00Z"}\n'
)

EXPECTED_STORE_FORMS = (
    "a store in one of the three accepted forms: the effort directory, "
    "its .junro/ directory, or the junro.json file"
)

NEXT_ACTION_STORE_FORMS = (
    "pass the effort directory, its .junro/ directory, or the junro.json "
    "file as the store"
)


def _born_store(root: pathlib.Path) -> pathlib.Path:
    """Birth a throwaway effort record: the real store shape, new prose."""
    effort = root / "fixture-effort"
    heart = effort / ".junro"
    heart.mkdir(parents=True)
    (heart / "junro.json").write_text(STORE_SHELL, encoding="utf-8")
    (heart / "packets.jsonl").write_text(STORE_LEDGER, encoding="utf-8")
    return effort


def _hash_tree(root: pathlib.Path) -> dict[str, str]:
    """Hash every file under the root: the byte-proof's instrument."""
    return {
        str(path): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def test_pin_12_check_effort_never_writes_the_store_byte_proven(
    tmp_path: pathlib.Path,
) -> None:
    effort = _born_store(tmp_path)
    before = _hash_tree(effort)
    verdicts: list[dict[str, object]] = []
    for store in (effort, effort / ".junro", effort / ".junro" / "junro.json"):
        sizing = _assert_doctrine(
            check_effort(
                store=str(store),
                task=THREE_ITEM_NUMBERED,
                config=DecompConfig.cued(),
            )
        )
        assert sizing["lane"] == "task"
        verdicts.append(sizing)
    assert verdicts[0] == verdicts[1] == verdicts[2]
    refused = verdicts[0]
    assert refused["exit_code"] == 1
    assert refused["ok"] is False
    assert refused["expected"] == EXPECTED_CEILING_TWO
    assert refused["found"] == (
        "3 work items counted from numbered lines: "
        "Add the facility cost view to the catalog index; "
        "Extend the macro loader with the new entry; "
        "Cover both additions with unit tests"
    )
    assert refused["next_action"] == NEXT_ACTION_REFUSE_TWO
    assert refused["proposals"] == [
        "compose/build/pins",
        "compose/build/engine",
        "compose/build/refire",
    ]
    assert _hash_tree(effort) == before


def test_pin_12_wrong_store_forms_refuse_doctrine_shaped_never_prose(
    tmp_path: pathlib.Path,
) -> None:
    bare_dir = tmp_path / "bare-directory"
    bare_dir.mkdir()
    plain_file = tmp_path / "notes.txt"
    plain_file.write_text("not a store", encoding="utf-8")
    wrong_forms = (
        (tmp_path / "missing-effort", "a path that does not exist"),
        (plain_file, "a file that is not junro.json"),
        (bare_dir, "a directory with no .junro/ effort record"),
    )
    for store, found_line in wrong_forms:
        sizing = _assert_doctrine(
            check_effort(
                store=str(store),
                task=SINGLE_IMPERATIVE,
                config=DecompConfig.cued(),
            )
        )
        assert sizing["exit_code"] == 1
        assert sizing["ok"] is False
        assert sizing["expected"] == EXPECTED_STORE_FORMS
        assert sizing["found"] == found_line
        assert sizing["next_action"] == NEXT_ACTION_STORE_FORMS


def test_pin_12_unreadable_record_is_the_operational_fail_open_lane(
    tmp_path: pathlib.Path,
) -> None:
    effort = tmp_path / "broken-effort"
    heart = effort / ".junro"
    heart.mkdir(parents=True)
    (heart / "junro.json").write_text("not json", encoding="utf-8")
    before = _hash_tree(effort)
    sizing = _assert_doctrine(
        check_effort(
            store=str(effort),
            task=SINGLE_IMPERATIVE,
            config=DecompConfig.cued(),
        )
    )
    assert sizing["exit_code"] == 2
    assert sizing["ok"] is False
    assert sizing["expected"] == "a readable effort record (junro.json)"
    assert sizing["found"] == "the effort record could not be read"
    assert sizing["next_action"] == (
        "repair the effort record or pass a store in one of the three "
        "accepted forms"
    )
    assert _hash_tree(effort) == before


def test_pin_12_thin_task_passes_at_the_store_byte_proven(
    tmp_path: pathlib.Path,
) -> None:
    effort = _born_store(tmp_path)
    before = _hash_tree(effort)
    sizing = _assert_doctrine(
        check_effort(
            store=str(effort),
            task=SINGLE_IMPERATIVE,
            config=DecompConfig.cued(),
        )
    )
    assert sizing["exit_code"] == 0
    assert sizing["ok"] is True
    assert sizing["found"] == FOUND_EMPTY
    assert sizing["next_action"] == NEXT_ACTION_PASS
    assert _hash_tree(effort) == before


# --- the lane field per H11: task and prompt, distinguished by construction ---


def test_the_lane_field_distinguishes_task_from_prompt() -> None:
    task_lane = _assert_doctrine(
        run_decomp(THREE_ITEM_NUMBERED, DecompConfig.cued())
    )
    assert task_lane["lane"] == "task"
    prompt_lane = _assert_doctrine(
        run_decomp(THREE_ITEM_NUMBERED, DecompConfig.cued(), lane="prompt")
    )
    assert prompt_lane["lane"] == "prompt"
    assert prompt_lane["exit_code"] == 0
    assert prompt_lane["ok"] is True
    assert prompt_lane["expected"] == EXPECTED_CEILING_TWO
    assert prompt_lane["found"] == task_lane["found"]
    assert prompt_lane["next_action"] == NEXT_ACTION_PROMPT_LANE


# --- the determinism law: same inputs, same verdict, every time ---


def test_same_inputs_same_verdict() -> None:
    first = run_decomp(THREE_ITEM_NUMBERED, DecompConfig.cued())
    second = run_decomp(THREE_ITEM_NUMBERED, DecompConfig.cued())
    assert first == second
# --- pins 17-37: the signal battery (the four rulings of 2026-12-11) ---
#
# Q-release-disjunction whole: either opens one decision item,
# cue-gated and case-blind, an or-partner in the same sentence
# required; one cluster is one item; the five measured exclusions
# ship as named detector-exclusions (the census's false-positive
# classes, reports/census-consolidation.md). The two lexicons and
# the purity veto compose the resolution-state rule; the advisory
# density rides the verdict body, lane-indexed, threshold-free.


OFFLOADED_FORK = (
    "Either the field serves a truthful value for bridge outputs or "
    "it is absent from the bridge output shape (your design choice, "
    "named in the report). Land the bridge output change with its "
    "tests this sitting."
)

OFFLOAD_ENTRY_TWO = (
    "Either the seat banks the cache or the ledger drains first: "
    "the choice is yours, named in the report. Sweep the ledger "
    "with the read-back whole."
)

CLUSTER_TEXT = (
    "Either the resolver lands the pinned form or the shim carries "
    "the load tonight."
)

PARTNERLESS_EITHER = "Either way, proceed with the release cut tonight."

BARE_OR_JOIN = "Serve the index or the template tonight, one pass."

HYPHENATED_BINARY_LANE = (
    "The migration rides the fetch-or-file lane under the "
    "revised-or-standing posture."
)

TOKEN_LIST_ROW = (
    "The census's vocabulary row reads (EITHER / either / bare OR / "
    "or / alternatively) as the anchor candidates."
)

NUMBERED_CHOICE_LINE = (
    "Renew the bridge in one pass:\n"
    "1. Either land the change or defer it, the tests whole\n"
)

PRICED_FORKS = (
    "Either the staging tier rides Valkey or SQLite serves; banked "
    "with defaults, the cost named per fork."
)

RESOLVED_BY_DEFAULT = (
    "Either the wrap adopts the MIME lane or the raw lane serves; "
    "DEFAULT: the raw lane, the cost named. Apply the ruled form."
)

GRANTED_CHOICE = (
    "File the report through the report op or in-message; your "
    "call, both lawful."
)

NEGATED_DECIDE = (
    "The fence stands at this seat: you decide nothing; the ruled "
    "form governs, never a repair."
)

PURE_DECISION = (
    "Recommend the persistence pair for the staging tier, and name "
    "which option serves the queue depth best."
)

MIXED_MARK_ONLY = (
    "The staging tier needs its persistence pair priced (Valkey vs "
    "SQLite, the default banked) and the compose file updated with "
    "the ruled volume."
)

PRE_ADJUDICATED_SPEC = (
    "Execute the banked spec verbatim: default v7 at the first "
    "expansion landing; the fallback is the re-dispatch, never a "
    "repair at your seat; DEFAULT: decline the wrap."
)

NOMINALIZED_DEFAULT = (
    "DEFAULT: YES on the wrap adoption; the banked default carries "
    "its cost; NO decisions are yours; apply the ruled form."
)

EXPECTED_PURITY = (
    "one kind per dispatch: a decision dispatch or an action "
    "dispatch (an offloaded choice is a decision dispatch's work "
    "inside an action dispatch - the purity law)"
)

NEXT_ACTION_CLASS_SPLIT = (
    "decompose into the decision dispatch (route the choice to the "
    "ruling party, one ruling sought) and the action dispatches "
    "(one sized ask each)"
)

ADVISORY_KEYS = (
    "imperative_initial",
    "choice_verbs",
    "decision_nouns",
    "offloaded_forks",
    "resolved_forks",
)


# --- pin 17: the cluster dialect - either opens one decision item ---


def test_pin_17_either_opener_counts_one_decision_item() -> None:
    verdict = _assert_doctrine(run_decomp(CLUSTER_TEXT, DecompConfig.cued()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == (
        "1 work item counted from the unresolved choice: Either the "
        "resolver lands the pinned form or the shim carries the load "
        "tonight"
    )


# --- pin 18: the partnerless either counts nothing ---


def test_pin_18_partnerless_either_counts_no_item() -> None:
    verdict = _assert_doctrine(
        run_decomp(PARTNERLESS_EITHER, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY


# --- pin 19: the bare or never opens a cluster ---


def test_pin_19_bare_or_never_opens_a_cluster() -> None:
    verdict = _assert_doctrine(run_decomp(BARE_OR_JOIN, DecompConfig.cued()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY


# --- pin 20: the hyphenated binaries are naming forms ---


def test_pin_20_hyphenated_binaries_are_naming_forms() -> None:
    verdict = _assert_doctrine(
        run_decomp(HYPHENATED_BINARY_LANE, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY


# --- pin 21: the token-list adjacency is excluded ---


def test_pin_21_token_list_adjacency_is_excluded() -> None:
    verdict = _assert_doctrine(run_decomp(TOKEN_LIST_ROW, DecompConfig.cued()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY


# --- pin 22: a claimed numbered line composes, never double-counts ---


def test_pin_22_claimed_line_composes_never_double_counts() -> None:
    verdict = _assert_doctrine(
        run_decomp(NUMBERED_CHOICE_LINE, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 0
    assert verdict["found"] == (
        "1 work item counted from numbered lines: Either land the "
        "change or defer it, the tests whole"
    )


# --- pin 23: the cluster dialect is cue-gated ---


def test_pin_23_the_cluster_dialect_is_cue_gated() -> None:
    verdict = _assert_doctrine(run_decomp(CLUSTER_TEXT, DecompConfig.plain()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY


# --- pin 24: the offload lexicon's second entry fires the purity veto ---


def test_pin_24_offload_entry_two_fires_the_purity_veto() -> None:
    verdict = _assert_doctrine(
        run_decomp(OFFLOAD_ENTRY_TWO, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 1
    assert verdict["ok"] is False
    assert verdict["expected"] == EXPECTED_PURITY
    assert verdict["found"] == (
        '1 work item counted from the unresolved choice: Either the '
        'seat banks the cache or the ledger drains first; the offload '
        'phrase "the choice is yours" names the state unresolved'
    )
    assert verdict["next_action"] == NEXT_ACTION_CLASS_SPLIT


# --- pin 25: the banked-default family demotes the fork ---


def test_pin_25_banked_defaults_demote_the_fork() -> None:
    verdict = _assert_doctrine(run_decomp(PRICED_FORKS, DecompConfig.cued()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == (
        "0 work items counted (the choice resolved in text: banked "
        "with defaults)"
    )


# --- pin 26: the DEFAULT form demotes the fork ---


def test_pin_26_the_default_form_demotes_the_fork() -> None:
    verdict = _assert_doctrine(
        run_decomp(RESOLVED_BY_DEFAULT, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 0
    assert verdict["found"] == (
        "0 work items counted (the choice resolved in text: DEFAULT)"
    )


# --- pin 27: the granted-choice family demotes the fork ---


def test_pin_27_the_granted_choice_demotes_the_fork() -> None:
    verdict = _assert_doctrine(
        run_decomp(GRANTED_CHOICE, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 0
    assert verdict["found"] == (
        "0 work items counted (the choice resolved in text: your "
        "call, both lawful)"
    )


# --- pin 28: the negated-decide class passes - the bare phrase never fires ---


def test_pin_28_the_negated_decide_class_passes() -> None:
    verdict = _assert_doctrine(run_decomp(NEGATED_DECIDE, DecompConfig.cued()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY


# --- pin 29: the offloaded fork plus action language refuses ---


def test_pin_29_the_offloaded_fork_plus_action_refuses() -> None:
    verdict = _assert_doctrine(run_decomp(OFFLOADED_FORK, DecompConfig.cued()))
    assert verdict["exit_code"] == 1
    assert verdict["ok"] is False
    assert verdict["expected"] == EXPECTED_PURITY
    assert verdict["found"] == (
        '1 work item counted from the unresolved choice: Either the '
        'field serves a truthful value for bridge outputs or it is '
        'absent from the bridge output shape; the offload phrase '
        '"your design choice" names the state unresolved'
    )
    assert verdict["next_action"] == NEXT_ACTION_CLASS_SPLIT


# --- pin 30: the pure decision dispatch passes (advice sought) ---


def test_pin_30_the_pure_decision_dispatch_passes() -> None:
    verdict = _assert_doctrine(run_decomp(PURE_DECISION, DecompConfig.cued()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY


# --- pin 31: the mixed mark alone never fires (the measured inversion) ---


def test_pin_31_the_mixed_mark_alone_never_fires() -> None:
    verdict = _assert_doctrine(run_decomp(MIXED_MARK_ONLY, DecompConfig.cued()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY


# --- pin 32: the pre-adjudicated style passes (the NO-OR form) ---


def test_pin_32_the_pre_adjudicated_style_passes() -> None:
    verdict = _assert_doctrine(
        run_decomp(PRE_ADJUDICATED_SPEC, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY


# --- pin 33: the nominalized-default style passes ---


def test_pin_33_the_nominalized_default_style_passes() -> None:
    verdict = _assert_doctrine(
        run_decomp(NOMINALIZED_DEFAULT, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY


# --- pin 34: the advisory density rides the verdict body ---


def test_pin_34_the_advisory_density_rides_the_verdict() -> None:
    verdict = _assert_doctrine(run_decomp(MIXED_MARK_ONLY, DecompConfig.cued()))
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    for key in ADVISORY_KEYS:
        assert key in advisory, f"the advisory report must carry {key!r}"
        assert isinstance(advisory[key], int)
        assert advisory[key] >= 0


# --- pin 35: the prompt lane measures, never refuses ---


def test_pin_35_the_prompt_lane_measures_never_refuses() -> None:
    verdict = _assert_doctrine(
        run_decomp(OFFLOADED_FORK, DecompConfig.cued(), lane="prompt")
    )
    assert verdict["exit_code"] == 0
    assert verdict["lane"] == "prompt"
    assert verdict["next_action"] == NEXT_ACTION_PROMPT_LANE


# --- pin 36: the determinism law holds for the new dialect ---


def test_pin_36_same_inputs_same_verdict_with_the_cluster() -> None:
    first = run_decomp(CLUSTER_TEXT, DecompConfig.cued())
    second = run_decomp(CLUSTER_TEXT, DecompConfig.cued())
    assert first == second


# --- pin 37: the advisory report is lane-indexed ---


def test_pin_37_the_advisory_report_is_lane_indexed() -> None:
    verdict = _assert_doctrine(
        run_decomp(MIXED_MARK_ONLY, DecompConfig.cued(), lane="prompt")
    )
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    for key in ADVISORY_KEYS:
        assert key in advisory, f"the advisory report must carry {key!r}"
        assert isinstance(advisory[key], int)
        assert advisory[key] >= 0

# --- pins 38-45: the fork fields (Q-warmup-field's ruling, 2026-12-12) ---
#
# Two int fields join the advisory dict: offloaded_forks (the
# unresolved class's count) and resolved_forks (the demoted
# class's count) — the resolution-state separator made
# machine-readable; the detection cueless at both presets (the
# measurement always on; the refusal and the count stay
# cue-gated); the three-states-two-fields boundary (offloaded XOR
# resolved XOR unpriced — the unpriced class rides the count and
# the found line, no third field).
# The lane discovery rides the basis (the refire diagnosis: the
# family's offloaded forms ride the prompt field — the detection
# cueless so both lanes measure what the veto's task-lane scope
# never fires on).


def test_pin_38_the_labeled_pair_counts_offloaded() -> None:
    verdict = _assert_doctrine(run_decomp(OFFLOADED_FORK, DecompConfig.cued()))
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["offloaded_forks"] == 1
    assert advisory["resolved_forks"] == 0


def test_pin_39_entry_two_counts_offloaded() -> None:
    verdict = _assert_doctrine(
        run_decomp(OFFLOAD_ENTRY_TWO, DecompConfig.cued())
    )
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["offloaded_forks"] == 1
    assert advisory["resolved_forks"] == 0


def test_pin_40_the_healthy_signatures_split() -> None:
    demotion_styles = (PRICED_FORKS, RESOLVED_BY_DEFAULT, GRANTED_CHOICE)
    for fixture in demotion_styles:
        verdict = _assert_doctrine(run_decomp(fixture, DecompConfig.cued()))
        advisory = verdict["advisory"]
        assert isinstance(advisory, dict)
        assert advisory["offloaded_forks"] == 0
        assert advisory["resolved_forks"] == 1
    fence_styles = (NEGATED_DECIDE, PRE_ADJUDICATED_SPEC, NOMINALIZED_DEFAULT)
    for fixture in fence_styles:
        verdict = _assert_doctrine(run_decomp(fixture, DecompConfig.cued()))
        advisory = verdict["advisory"]
        assert isinstance(advisory, dict)
        assert advisory["offloaded_forks"] == 0
        assert advisory["resolved_forks"] == 0


def test_pin_41_the_unpriced_state_rides_the_count() -> None:
    verdict = _assert_doctrine(run_decomp(CLUSTER_TEXT, DecompConfig.cued()))
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["offloaded_forks"] == 0
    assert advisory["resolved_forks"] == 0
    assert verdict["exit_code"] == 0
    numbered = _assert_doctrine(
        run_decomp(NUMBERED_CHOICE_LINE, DecompConfig.cued())
    )
    assert numbered["exit_code"] == 0
    numbered_advisory = numbered["advisory"]
    assert isinstance(numbered_advisory, dict)
    assert numbered_advisory["offloaded_forks"] == 0
    assert numbered_advisory["resolved_forks"] == 0


def test_pin_42_the_plain_preset_measures_the_refusal_never_fires() -> None:
    verdict = _assert_doctrine(run_decomp(OFFLOADED_FORK, DecompConfig.plain()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["offloaded_forks"] == 1


def test_pin_43_the_plain_preset_unpriced_stays_byte_identical() -> None:
    verdict = _assert_doctrine(run_decomp(CLUSTER_TEXT, DecompConfig.plain()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["offloaded_forks"] == 0
    assert advisory["resolved_forks"] == 0


def test_pin_44_the_prompt_lane_measures_the_fields() -> None:
    verdict = _assert_doctrine(
        run_decomp(OFFLOADED_FORK, DecompConfig.cued(), lane="prompt")
    )
    assert verdict["exit_code"] == 0
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["offloaded_forks"] == 1


def test_pin_45_determinism_extends_to_the_fields() -> None:
    first = run_decomp(OFFLOADED_FORK, DecompConfig.cued())
    second = run_decomp(OFFLOADED_FORK, DecompConfig.cued())
    assert first == second


# --- pins 46-56: the strategy battery (Q-renderer-design, ruled 2026-12-17) ---
#
# The renderer's ship shape: a `strategy` field at the verdict — the
# enum THREE members + null, byte-exact "class-split",
# "per-decision-split", "per-item-split"; the class split at
# offloaded_forks >= 1 (the gate's own veto bound); the per-decision
# split at >= 2, superseding (never both emitted); the per-item split
# at the NEW cueless counted_items key >= 3 (the numbered+header core,
# measure.py:270-285); staging-discipline NOT a member; resolved_forks
# carried but unused-by-the-renderer; the never-keys (exit_code, ok,
# next_action, count, dialects, found, the offload tuple, raw size)
# never keying. RED BY CONSTRUCTION — the strategy field and the
# counted_items key are absent at the engine (0.2.1): the strategy
# pins and the counted_items asserts fail at fire, the existing-field
# asserts pass.


OFFLOADED_MULTI_FORK = (
    "Either the renderer lands the strategy field or the verdict stays "
    "flat (your design choice, named in the report). Either the refire "
    "manifest carries expected_strategy or the manifest rows stay bare — "
    "your design choice, named at the landing. The census rides the "
    "fork-count lane or the advisory map tonight. Land the field this "
    "sitting."
)

OFFLOADED_MULTI_FORK_VARIANT = (
    "Either the renderer lands the strategy field or the verdict stays "
    "flat (your design choice, named in the report). Either the refire "
    "manifest carries expected_strategy or the manifest rows stay bare — "
    "your design choice, named at the landing. The census rides the "
    "fork-count lane or the advisory map tonight, the choice is yours. "
    "Land the field this sitting."
)

THREE_HEADER_TRIO = (
    "PATCH 1 — land the strategy field at the verdict\n"
    "TASK-2 — pin the battery red at fire\n"
    "LEG 3 — fire the renderer build"
)

SIGNAL_FREE_PROSE = (
    "The renderer emits its verdict whole. The battery pins the "
    "strategy bytes at fire. The engine greens the pins in the next "
    "unit."
)

THREE_LINE_BUNDLE = (
    "Renew the renderer in one pass:\n"
    "1. Land the strategy field at the verdict\n"
    "2. Add the counted_items key to the advisory\n"
    "3. Author the pins red"
)

TWO_LINE_BUNDLE = (
    "Trim the renderer scope in one pass:\n"
    "1. Keep the strategy field\n"
    "2. Defer the compose op"
)

COMPOSED_FORK_LIST = (
    "Either the renderer lands the strategy field or the verdict stays "
    "flat (your design choice, named in the report). The census rides "
    "the fork-count lane or the advisory map tonight, the choice is "
    "yours.\n"
    "1. Land the field at the verdict\n"
    "2. Add the counted_items key\n"
    "3. Author the pins red"
)


def test_pin_46_the_cued_offloaded_fork_emits_the_class_split() -> None:
    verdict = _assert_doctrine(run_decomp(OFFLOADED_FORK, DecompConfig.cued()))
    assert verdict["exit_code"] == 1
    assert verdict["next_action"] == NEXT_ACTION_CLASS_SPLIT
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["offloaded_forks"] == 1
    assert verdict["strategy"] == "class-split"


def test_pin_47_two_offloaded_forks_emit_the_per_decision_split() -> None:
    verdict = _assert_doctrine(
        run_decomp(OFFLOADED_MULTI_FORK, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 1
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["offloaded_forks"] == 2
    assert verdict["strategy"] == "per-decision-split"


def test_pin_48_three_offloaded_forks_keep_the_per_decision_split() -> None:
    verdict = _assert_doctrine(
        run_decomp(OFFLOADED_MULTI_FORK_VARIANT, DecompConfig.cued())
    )
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["offloaded_forks"] == 3
    assert verdict["strategy"] == "per-decision-split"


def test_pin_49_three_headers_emit_the_per_item_split() -> None:
    verdict = _assert_doctrine(run_decomp(THREE_HEADER_TRIO, DecompConfig.cued()))
    assert verdict["exit_code"] == 1
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["counted_items"] == 3
    assert verdict["strategy"] == "per-item-split"


def test_pin_50_the_three_line_bundle_emits_the_per_item_split() -> None:
    verdict = _assert_doctrine(run_decomp(THREE_LINE_BUNDLE, DecompConfig.cued()))
    assert verdict["exit_code"] == 1
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["counted_items"] == 3
    assert verdict["strategy"] == "per-item-split"


def test_pin_51_the_two_line_bundle_stays_null() -> None:
    verdict = _assert_doctrine(run_decomp(TWO_LINE_BUNDLE, DecompConfig.cued()))
    assert verdict["exit_code"] == 0
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["counted_items"] == 2
    assert verdict["strategy"] is None


def test_pin_52_signal_free_prose_stays_null() -> None:
    verdict = _assert_doctrine(run_decomp(SIGNAL_FREE_PROSE, DecompConfig.cued()))
    assert verdict["exit_code"] == 0
    assert verdict["found"] == FOUND_EMPTY
    assert verdict["strategy"] is None


def test_pin_53_the_fork_preempts_the_counted_list() -> None:
    verdict = _assert_doctrine(
        run_decomp(COMPOSED_FORK_LIST, DecompConfig.cued())
    )
    assert verdict["exit_code"] == 1
    advisory = verdict["advisory"]
    assert isinstance(advisory, dict)
    assert advisory["offloaded_forks"] == 2
    assert advisory["counted_items"] == 3
    # the fork-preempts-counted precedence: per-decision-split only,
    # never both emitted.
    assert verdict["strategy"] == "per-decision-split"


@pytest.mark.parametrize(
    ("fixture", "member"),
    [
        (OFFLOADED_FORK, "class-split"),
        (OFFLOADED_MULTI_FORK, "per-decision-split"),
        (THREE_LINE_BUNDLE, "per-item-split"),
    ],
)
def test_pin_54_strategy_is_preset_invariant(fixture: str, member: str) -> None:
    plain = _assert_doctrine(run_decomp(fixture, DecompConfig.plain()))
    cued = _assert_doctrine(run_decomp(fixture, DecompConfig.cued()))
    assert plain["strategy"] == member
    assert cued["strategy"] == member
    # exit_code and next_action may differ across the presets — the
    # strategy bytes alone are pinned identical.


def test_pin_55_the_pass_silent_set_emits_null_byte_exact() -> None:
    pass_silent = (
        PRICED_FORKS,
        RESOLVED_BY_DEFAULT,
        GRANTED_CHOICE,
        NEGATED_DECIDE,
        PRE_ADJUDICATED_SPEC,
        NOMINALIZED_DEFAULT,
        PURE_DECISION,
        MIXED_MARK_ONLY,
        CLUSTER_TEXT,
        PARTNERLESS_EITHER,
        BARE_OR_JOIN,
        HYPHENATED_BINARY_LANE,
        TOKEN_LIST_ROW,
        SINGLE_IMPERATIVE,
        NO_DIALECT_PROSE,
    )
    for fixture in pass_silent:
        verdict = _assert_doctrine(run_decomp(fixture, DecompConfig.cued()))
        assert verdict["strategy"] is None


def test_pin_56_determinism_extends_to_the_strategy() -> None:
    first = run_decomp(OFFLOADED_MULTI_FORK, DecompConfig.cued())
    second = run_decomp(OFFLOADED_MULTI_FORK, DecompConfig.cued())
    assert first["strategy"] == second["strategy"]
