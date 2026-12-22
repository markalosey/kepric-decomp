"""The parse fixtures — offline, the served stream's classes whole.

Purpose:
    Pin parses' contract: the valid multi-dispatch stream parsing to
    the dispatch list (the verbs, the slots in order, multi-line
    payloads); each violation class refusing three-line — the
    dangling wrapper, the verb outside the arm's set, a missing
    slot, an extra slot, a slot-order violation, the trailing
    residue, a </ inside a payload (the pin's silent failure, the
    refusal its proof), a newline inside a directive; the
    agreement (the parse's expectations from the registry — a tmp
    registry change flowing to both sides); and the offline check
    lane (the demo case, the refusal priced).
    The measured head (the head cure): the killed fire's four
    receipt heads byte-exact parsing clean (the stripped form at
    byte 0), the full head still parsing (both forms, both
    cells), the mid-stream separator exact (a bare second
    <dispatch> refusing), and the plan=False guard refusing a
    plan block in either head form.

Refuses when:
    Nothing — a fixture file; the module's own refusals are the
    pinned content (each raised, each asserted three-line).

Re-run:
    pytest tests/test_parses.py — deterministic, offline, no live
    asks; every tmp fixture a tmp file, NEVER the real data file
    (the real registry read alone, read-only).

Touches:
    tests/test_parses.py alone; reads the tree's real registry
    (read-only) beside the tmp fixtures; writes nothing.

Provenance:
    jikko (execute), packet build/b2-b3, effort qwen-grammar-eval,
    2026-12-21 — the dispatch's ruled fixture set, authored with
    the module in one patch (green on landing, never RED); the
    test_validates.py precedent's shape.
    jikko (execute), packet cure-a, effort qwen-grammar-eval,
    2026-12-22 — the head cure's fixture set (the first-fire
    evidence's four receipt heads, byte-exact; the boundary
    pinned: the stripped head at byte 0 alone, the mid-stream
    separators exact).
"""

import json
import pathlib

import pytest

from kepric_decomp.harness.parses import Dispatch, main, parses
from kepric_decomp.harness.renders import renders
from kepric_decomp.harness.validates import REGISTRY_PATH


def _block(verb: str, slots: list[tuple[str, str]]) -> str:
    """One dispatch block — the envelope's byte-exact form (the
    fixture's own hand, never the renderer's)."""
    body = f"<verb>{verb}</verb>\n"
    for index, (name, text) in enumerate(slots):
        last = index == len(slots) - 1
        if name.endswith("_slice") or name.startswith("slice_"):
            body += f"<{name}>\n{text}\n</{name}>"
        else:
            body += f"<{name}>{text}</{name}>"
        if not last:
            body += "\n"
    return "\n<dispatch>\n" + body + "\n</dispatch>"


def _refused_lines(
    refused: pytest.ExceptionInfo[ValueError],
) -> list[str]:
    """The refusal's three lines — the doctrine shape asserted."""
    lines = str(refused.value).splitlines()
    assert len(lines) == 3
    assert lines[0].startswith("REFUSED — Expected: ")
    assert lines[1].startswith("Found: ")
    assert lines[2].startswith("Next-action: ")
    return lines


# --- the valid stream: the dispatch list, the slots in order ---


def test_valid_multi_dispatch_stream_parses() -> None:
    stream = _block(
        "GET",
        [
            ("target", "the package's version line"),
            ("source_slice", "src/kepric_decomp/__init__.py"),
        ],
    ) + _block(
        "FIX",
        [
            ("defect", "the off-by-one at the gate"),
            ("location_slice", "patch.py line 42\nthe second line"),
        ],
    )
    assert parses("B", stream) == (
        Dispatch(
            verb="GET",
            satellites=(
                ("target", "the package's version line"),
                ("source_slice", "src/kepric_decomp/__init__.py"),
            ),
        ),
        Dispatch(
            verb="FIX",
            satellites=(
                ("defect", "the off-by-one at the gate"),
                ("location_slice", "patch.py line 42\nthe second line"),
            ),
        ),
    )


# --- the violation classes: each refusing three-line ---


def test_dangling_wrapper_refuses_three_line() -> None:
    stream = _block(
        "GET",
        [("target", "t"), ("source_slice", "s")],
    )
    with pytest.raises(ValueError) as refused:
        parses("B", stream[: -len("\n</dispatch>")])
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the dispatch wrapper closed by "
        "'\\n</dispatch>'"
    )
    assert lines[1].startswith("Found: unclosed from index ")


def test_verb_outside_the_arm_set_refuses_three_line() -> None:
    stream = _block(
        "DIFF",
        [
            ("criterion", "c"),
            ("slice_a", "a"),
            ("slice_b", "b"),
        ],
    )
    with pytest.raises(ValueError) as refused:
        parses("B", stream)
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the verb inside the arm's "
        "ratified set (GET, CHECK, MAKE, FIX)"
    )
    assert lines[1] == "Found: 'DIFF'"


def test_missing_slot_refuses_three_line() -> None:
    stream = _block("GET", [("source_slice", "s")])
    with pytest.raises(ValueError) as refused:
        parses("B", stream)
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the verb GET's slot <target> "
        "(the ruled order: target, source_slice)"
    )
    assert lines[1] == (
        "Found: the slot <source_slice> — <target> missing"
    )


def test_extra_slot_refuses_three_line() -> None:
    stream = _block(
        "GET",
        [
            ("target", "t"),
            ("note", "n"),
            ("source_slice", "s"),
        ],
    )
    with pytest.raises(ValueError) as refused:
        parses("B", stream)
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the verb GET's slot <source_slice> "
        "(the ruled order: target, source_slice)"
    )
    assert lines[1] == "Found: the extra slot <note>"


def test_slot_order_refuses_three_line() -> None:
    stream = _block(
        "GET",
        [("source_slice", "s"), ("target", "t")],
    )
    with pytest.raises(ValueError) as refused:
        parses("B", stream)
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the verb GET's slot <target> "
        "first (the ruled order: target, source_slice)"
    )
    assert lines[1] == "Found: the slot <source_slice> out of order"


def test_trailing_residue_refuses_three_line() -> None:
    stream = _block(
        "GET",
        [("target", "t"), ("source_slice", "s")],
    )
    with pytest.raises(ValueError) as refused:
        parses("B", stream + "residue")
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the stream opening with the "
        'wrapper "\\n<dispatch>\\n" (the next dispatch, or '
        "the stream consumed whole)"
    )
    assert lines[1] == "Found: 'residue'"


def test_payload_prefix_refuses_three_line() -> None:
    stream = _block(
        "GET",
        [
            ("target", "t"),
            ("source_slice", "see the </b> tag"),
        ],
    )
    with pytest.raises(ValueError) as refused:
        parses("B", stream)
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the payload <source_slice> under "
        "the </-prefix exclusion (the payload alphabet)"
    )
    assert lines[1] == (
        "Found: the excluded sequence </ inside the payload "
        "('see the </b> tag')"
    )


def test_newline_in_directive_refuses_three_line() -> None:
    stream = _block(
        "GET",
        [("target", "two\nlines"), ("source_slice", "s")],
    )
    with pytest.raises(ValueError) as refused:
        parses("B", stream)
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the directive <target> a "
        "single-line safe-line read (nonempty, no newline, "
        "no '<')"
    )
    assert lines[1] == (
        "Found: a newline inside the directive ('two\\nlines')"
    )


# --- the agreement: a tmp registry change flows to both sides ---


def test_the_agreement_a_registry_change_flows_to_both_sides(
    tmp_path: pathlib.Path,
) -> None:
    body = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    for row in body["entries"]:
        if row.get("verb") == "GET":
            row["satellites"] = ["target", "spec_slice"]
    path = tmp_path / "verb-registry.json"
    path.write_text(json.dumps(body), encoding="utf-8")
    grammar = renders("B", path)
    assert (
        'op-get ::= "<verb>GET</verb>\\n" "<target>" safe-line '
        '"</target>\\n" "<spec_slice>\\n" payload "\\n</spec_slice>"'
        in grammar
    )
    fresh = _block(
        "GET", [("target", "t"), ("spec_slice", "s")]
    )
    assert parses("B", fresh, path) == (
        Dispatch(
            verb="GET",
            satellites=(("target", "t"), ("spec_slice", "s")),
        ),
    )
    with pytest.raises(ValueError):
        parses(
            "B",
            _block("GET", [("target", "t"), ("source_slice", "s")]),
            path,
        )
    with pytest.raises(ValueError):
        parses("B", fresh)


# --- the unknown arm: the ruled arms named ---


def test_unknown_arm_refuses_three_line() -> None:
    with pytest.raises(ValueError) as refused:
        parses("A", "")
    lines = _refused_lines(refused)
    assert lines[0] == "REFUSED — Expected: an arm among B | C | D"
    assert lines[1] == "Found: 'A'"


# --- the offline check lane: the demo case, the refusal priced ---


def test_main_demo_case_reads_the_stream(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert main([]) == 0
    assert capsys.readouterr().out == (
        "parsed: arm B — 2 dispatches\n"
        "1. GET — target: the served context window; "
        "source_slice: the /props read of the serve\n"
        "2. CHECK — condition: the parse refuses the residual "
        "whole; subject_slice: the offline check lane's demo "
        "stream\n"
    )


def test_main_prices_the_refusal(
    tmp_path: pathlib.Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    stream = tmp_path / "stream.txt"
    stream.write_text(
        _block(
            "DIFF",
            [
                ("criterion", "c"),
                ("slice_a", "a"),
                ("slice_b", "b"),
            ],
        ),
        encoding="utf-8",
    )
    assert main(["B", str(stream)]) == 1
    refusal = capsys.readouterr().out
    assert refusal.startswith(
        "REFUSED — Expected: the verb inside the arm's "
    )
    assert "Found: 'DIFF'" in refusal
    assert main(["B", str(tmp_path / "absent.txt")]) == 1
    absent = capsys.readouterr().out
    assert absent.startswith(
        "REFUSED — Expected: the content file at "
    )
    assert "Found: absent" in absent
    assert main(["only"]) == 1
    usage = capsys.readouterr().out
    assert usage.startswith(
        "REFUSED — Expected: the offline lane as "
    )


# --- the plan toggle: the block consumed as framing, the refusals ---


def test_plan_true_parse_consumes_the_block() -> None:
    stream = _block(
        "GET",
        [("target", "t"), ("source_slice", "s")],
    )
    planned = "\n<plan>\nfirst read the slice\n</plan>" + stream
    assert parses("B", planned, plan=True) == parses("B", stream)


def test_plan_true_missing_block_refuses() -> None:
    stream = _block("GET", [("target", "t"), ("source_slice", "s")])
    with pytest.raises(ValueError) as refused:
        parses("B", stream, plan=True)
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the plan-arm's stream opening with "
        "the ruled plan block (exactly one, before the dispatches)"
    )
    assert lines[1].startswith("Found: '")


def test_plan_true_breach_refuses() -> None:
    stream = _block("GET", [("target", "t"), ("source_slice", "s")])
    with pytest.raises(ValueError) as refused:
        parses("B", "\n<plan>\nsee the </b> tag\n</plan>" + stream, plan=True)
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the plan payload <plan> under the "
        "</-prefix exclusion (the payload alphabet)"
    )


def test_plan_false_plan_block_refuses() -> None:
    stream = _block("GET", [("target", "t"), ("source_slice", "s")])
    with pytest.raises(ValueError) as refused:
        parses("B", "\n<plan>\nthe plan\n</plan>" + stream)
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: a stream with no plan block "
        "(root ::= dispatch+ — the standing form's grammar "
        "guarantees none)"
    )


# --- the measured head: the stripped form at byte 0, the mid-stream exact ---


def test_measured_fix_head_parses() -> None:
    stream = (
        "<dispatch>\n"
        "<verb>FIX</verb>\n"
        "<defect>R-1: the stripped head at byte 0</defect>\n"
        "<location_slice>\n"
        "src/kepric_decomp/harness/parses.py\n"
        "</location_slice>\n"
        "</dispatch>"
    )
    assert stream.startswith(
        "<dispatch>\n<verb>FIX</verb>\n<defect>R-1:"
    )
    assert parses("B", stream) == (
        Dispatch(
            verb="FIX",
            satellites=(
                ("defect", "R-1: the stripped head at byte 0"),
                ("location_slice", "src/kepric_decomp/harness/parses.py"),
            ),
        ),
    )


def test_measured_check_head_parses() -> None:
    stream = (
        "<dispatch>\n"
        "<verb>CHECK</verb>\n"
        "<condition>the stripped head parses at byte 0</condition>\n"
        "<subject_slice>\n"
        "the killed fire's receipt head\n"
        "</subject_slice>\n"
        "</dispatch>"
    )
    assert stream.startswith(
        "<dispatch>\n<verb>CHECK</verb>\n<condition"
    )
    assert parses("B", stream) == (
        Dispatch(
            verb="CHECK",
            satellites=(
                ("condition", "the stripped head parses at byte 0"),
                ("subject_slice", "the killed fire's receipt head"),
            ),
        ),
    )


def test_measured_plan_head_parses() -> None:
    dispatches = _block(
        "EXTRACT",
        [("target", "the head's bytes"), ("source_slice", "the receipt")],
    )
    stream = (
        "<plan>\n"
        "Dispatch 1: Implement R-1 — vesting the stripped head's "
        "tolerance at byte 0\n"
        "</plan>" + dispatches
    )
    assert stream.startswith(
        "<plan>\nDispatch 1: Implement R-1 — vesti"
    )
    assert parses("C", stream, plan=True) == parses("C", dispatches)


def test_measured_apostrophe_plan_head_parses() -> None:
    dispatches = _block(
        "EXTRACT",
        [("target", "the head's bytes"), ("source_slice", "the receipt")],
    )
    stream = (
        "<plan>\n"
        "1. Read jikko's build report to understand the stripped head\n"
        "</plan>" + dispatches
    )
    assert stream.startswith(
        "<plan>\n1. Read jikko's build report to u"
    )
    assert parses("C", stream, plan=True) == parses("C", dispatches)


def test_the_newline_head_still_parses_both_forms_both_cells() -> None:
    plain = _block("GET", [("target", "t"), ("source_slice", "s")])
    extract = _block("EXTRACT", [("target", "t"), ("source_slice", "s")])
    assert parses("B", plain) == parses("B", plain[1:])
    planned = "\n<plan>\nthe plan\n</plan>" + extract
    assert parses("C", planned, plan=True) == parses(
        "C", planned[1:], plan=True
    )


def test_the_bare_second_dispatch_refuses() -> None:
    one = _block("GET", [("target", "t"), ("source_slice", "s")])
    with pytest.raises(ValueError) as refused:
        parses("B", one[1:] + one[1:])
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: the stream opening with the "
        'wrapper "\\n<dispatch>\\n" (the next dispatch, or '
        "the stream consumed whole)"
    )
    assert lines[1].startswith("Found: '<dispatch>")


def test_plan_false_stripped_plan_head_refuses() -> None:
    stream = _block("GET", [("target", "t"), ("source_slice", "s")])
    with pytest.raises(ValueError) as refused:
        parses("B", "<plan>\nthe plan\n</plan>" + stream)
    lines = _refused_lines(refused)
    assert lines[0] == (
        "REFUSED — Expected: a stream with no plan block "
        "(root ::= dispatch+ — the standing form's grammar "
        "guarantees none)"
    )
