"""The renderer fixtures — offline, the real registry read beside the
tmp refusals.

Purpose:
    Pin renders' contract at both reads: the determinism (the same
    registry renders the same bytes twice, the hash stable, the
    sha256[:12] derivation), the per-arm content (the op rules per
    the arm's set, the satellite tags per the ruled valency, DIFF's
    slice_a before slice_b), the missing-ratification refusal (a
    tmp registry with a staged-only verb refusing loudly), the
    structural-check refusal (a deliberately broken render path
    pinned by fixture), and main's printed read (each arm's hash +
    verb count, the refusal priced exit 1).

Refuses when:
    Nothing — a fixture file; the module's own refusals are the
    pinned content (each raised, each asserted three-line).

Re-run:
    pytest tests/test_renders.py — deterministic, offline, no live
    asks (the build touches no serve); every tmp fixture a tmp
    file, NEVER the real data file (the real registry read alone,
    read-only).

Touches:
    tests/test_renders.py alone; reads the tree's real registry
    (read-only) beside the tmp fixtures; writes nothing.

Provenance:
    jikko (execute), packet build/b2-b3, effort qwen-grammar-eval,
    2026-12-21 — the dispatch's ruled fixture set, authored with
    the module in one patch (green on landing, never RED); the
    test_validates.py precedent's shape.
"""

import hashlib
import json
import pathlib

import pytest

from kepric_decomp.harness import renders as renders_module
from kepric_decomp.harness.renders import (
    ARM_SETS,
    ARMS,
    grammar_hash,
    main,
    renders,
)
from kepric_decomp.harness.validates import REGISTRY_PATH


def _registry_with(
    tmp_path: pathlib.Path, verb: str, change: dict[str, object]
) -> pathlib.Path:
    """One tmp registry — the tree's real registry copied with one
    verb's fields changed (the tree's file read, the tmp file
    written; NEVER the real data file)."""
    body = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    for row in body["entries"]:
        if row.get("verb") == verb:
            row.update(change)
    path = tmp_path / "verb-registry.json"
    path.write_text(json.dumps(body), encoding="utf-8")
    return path


def _three_line(
    refused: pytest.ExceptionInfo[ValueError],
) -> list[str]:
    """The refusal's three lines — the doctrine shape asserted."""
    lines = str(refused.value).splitlines()
    assert len(lines) == 3
    assert lines[0].startswith("REFUSED — Expected: ")
    assert lines[1].startswith("Found: ")
    assert lines[2].startswith("Next-action: ")
    return lines


# --- the determinism: the same registry renders the same bytes ---


def test_determinism_the_same_registry_renders_the_same_bytes() -> None:
    assert grammar_hash("x") == hashlib.sha256(b"x").hexdigest()[:12]
    for arm in ARMS:
        first = renders(arm)
        second = renders(arm)
        assert first == second
        assert grammar_hash(first) == grammar_hash(second)


# --- the per-arm content: the op rules and the satellite tags ---


def test_per_arm_content_op_rules_and_satellite_tags() -> None:
    arm_b = renders("B")
    assert "verb-op ::= op-get | op-check | op-make | op-fix" in arm_b
    assert (
        'op-get ::= "<verb>GET</verb>\\n" "<target>" safe-line '
        '"</target>\\n" "<source_slice>\\n" payload "\\n</source_slice>"'
        in arm_b
    )
    assert "op-extract" not in arm_b
    arm_c = renders("C")
    assert (
        "verb-op ::= op-extract | op-verify | op-diff | op-transform"
        in arm_c
    )
    op_diff = next(
        line for line in arm_c.splitlines() if line.startswith("op-diff")
    )
    assert op_diff == (
        'op-diff ::= "<verb>DIFF</verb>\\n" "<criterion>" safe-line '
        '"</criterion>\\n" "<slice_a>\\n" payload "\\n</slice_a>\\n" '
        '"<slice_b>\\n" payload "\\n</slice_b>"'
    )
    arm_d = renders("D")
    assert (
        "verb-op ::= op-bisect | op-falsify | op-corroborate"
        in arm_d
    )
    for rule in (
        "root ::= dispatch+",
        'dispatch ::= "\\n<dispatch>\\n" verb-op "\\n</dispatch>"',
        "safe-line ::= [^<\\n]+",
        'payload ::= ([^<] | "<" [^/])*',
    ):
        assert rule in arm_b


# --- the missing ratification: the staged-only verb refuses ---


def test_missing_ratification_refuses_loudly(
    tmp_path: pathlib.Path,
) -> None:
    path = _registry_with(tmp_path, "FIX", {"status": "staged"})
    with pytest.raises(ValueError) as refused:
        renders("B", path)
    lines = _three_line(refused)
    assert lines[0] == (
        "REFUSED — Expected: the arm 'B''s verbs "
        "('GET', 'CHECK', 'MAKE', 'FIX') ratified"
    )
    assert lines[1] == "Found: ['FIX'] without ratification"
    assert "ratification lane" in lines[2]


# --- the structural check: a deliberately broken render path ---


def test_structural_check_refuses_a_broken_render(
    tmp_path: pathlib.Path,
) -> None:
    path = _registry_with(
        tmp_path, "GET", {"satellites": ["tar\nget", "source_slice"]}
    )
    with pytest.raises(ValueError) as refused:
        renders("B", path)
    lines = _three_line(refused)
    assert lines[0] == (
        "REFUSED — Expected: every grammar line a rule "
        "carrying ' ::= '"
    )
    assert "tar" in lines[1]


# --- main's printed read: the hash + verb count, the refusal priced ---


def test_main_prints_the_read_and_prices_the_refusal(
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: pathlib.Path,
) -> None:
    assert main() == 0
    expected = "".join(
        f"arm {arm}{suffix}: {grammar_hash(renders(arm, plan=plan))} "
        f"({len(ARM_SETS[arm])} verbs)\n"
        for arm in ARMS
        for plan, suffix in ((False, ""), (True, " plan=True"))
    )
    assert capsys.readouterr().out == expected
    monkeypatch.setattr(
        renders_module,
        "REGISTRY_PATH",
        tmp_path / "absent.json",
    )
    assert main() == 1
    refusal = capsys.readouterr().out
    assert refusal.startswith(
        "REFUSED — Expected: the registry data file at "
    )
    assert "Found: absent" in refusal


# --- the plan toggle: the plan rule composed, the pair's hashes ---


def test_plan_true_render_composes_the_plan_rule() -> None:
    standing = renders("C")
    planned = renders("C", plan=True)
    assert 'plan ::= "\\n<plan>\\n" payload "\\n</plan>"' in planned
    assert "root ::= plan dispatch+" in planned
    assert "plan ::=" not in standing
    assert "root ::= dispatch+" in standing
    assert grammar_hash(planned) != grammar_hash(standing)
    for arm in ARMS:
        for plan in (False, True):
            grammar = renders(arm, plan=plan)
            assert grammar == renders(arm, plan=plan)
