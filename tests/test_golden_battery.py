"""The golden battery — the release's first artifact, the engine's spec.

Purpose:
    Pin the ten live measured behaviors — census §7 candidates 1, 2, 3, 4,
    7, 8, 9, 10, 11, 12 (candidates 5-6 died with the LLM lane per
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
