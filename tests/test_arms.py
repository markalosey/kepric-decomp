"""The arm fire's fixtures — offline, the fake-transport precedent.

Purpose:
    Pin arms' contract at the offline lane (NO live asks — the
    fake serve injected, the default fire never reached): the
    pre-flight refusal (a broken render, nothing fired), the
    arm-major order (the CELLS' blocks, the rows in the battery's
    order within each block), the rework policy (a transport death
    retried at the ruled bound, never a fourth; a shape violation
    receipted ONCE, never retried), the fire-time join (the gate
    called per dispatch at the row's source lane, the verdicts
    index-aligned; the unpinned control's stream graded whole as
    its single unit), the row's ten fields + the (run, family,
    label, ordinal, arm) five-tuple, the archive/canonical/
    runs-log discipline (the archive appended live and preserved
    per run, the canonical accumulated across fires — the
    existing rows plus this fire's at the close, the absent
    case the fire's rows alone), and the summary at the close.
    The cell selector's pins (cure-b2): one cell fires just that
    cell's rows; the selection always the roster's order (the
    argv reversed still roster order — the entry's parse and the
    fire's loop both); the unknown name's three-line refusal at
    the entry (exit 1, nothing fired); no argument all five.

Refuses when:
    A pin fails — the assertion names the surface and the
    expectation.

Re-run:
    pytest tests/test_arms.py — deterministic, offline, no
    network, no serve; the fake serve's canned Measured answers
    the fixtures; the tree's real registry read read-only through
    the pre-flight's renders.

Touches:
    tests/test_arms.py alone; reads the arms module, the loads
    Row shape, and the tree's real registry (read-only); the tmp
    homes at tmp_path (never the dist home).

Provenance:
    jikko (execute), packet build/b5-b7, effort
    qwen-grammar-eval, 2026-12-21 — the dispatch's ruled fixture
    set, authored with the module in one patch (green on landing,
    never RED); the test_waves.py fake-transport precedent's
    shape.
    The cell selector's fixtures (jikko, packet cure-b2, effort
    qwen-grammar-eval, 2026-12-22): the cells parameter and the
    entry's argv lane pinned offline.
    The accumulated canonical's fixtures (jikko, packet
    cure-b3, effort qwen-grammar-eval, 2026-12-22): the prior
    rows plus the fire's both present after the close, the
    absent case the standing form.
"""

import json
import pathlib
from typing import Any, cast

import pytest

import kepric_decomp.harness.arms as arms_module
from kepric_decomp import DecompConfig, run_decomp
from kepric_decomp.harness.arms import CELLS, arms
from kepric_decomp.harness.loads import Row
from kepric_decomp.harness.renders import grammar_hash, renders
from kepric_decomp.harness.serves import Measured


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


A_STREAM = "1. first work item\n2. second work item"
B_STREAM = (
    _block(
        "GET",
        [
            ("target", "the version line"),
            ("source_slice", "src/kepric_decomp/__init__.py"),
        ],
    )
    + _block(
        "CHECK",
        [
            ("condition", "the parse refuses the residual whole"),
            ("subject_slice", "the offline check lane"),
        ],
    )
)
C_STREAM = _block(
    "EXTRACT",
    [("target", "the served window"), ("source_slice", "the props read")],
)
D_STREAM = _block(
    "BISECT",
    [("symptom", "the stall at the gate"), ("range_slice", "the first half")],
)
PLAN_STREAM = "\n<plan>\nread the slice first\n</plan>" + C_STREAM


def _row(text: str, family: str, label: str, lane: str = "task") -> Row:
    """One synthetic battery row — the gate's live verdict computed
    at the row's source lane (the loads.py precedent)."""
    return Row(
        text=text,
        family=family,
        label=label,
        ledger=None,
        verdict=dict(run_decomp(text, DecompConfig.cued(), lane=lane)),
    )


ROWS = (
    _row("Ship the release notes for the package.", "band", "r1"),
    _row(
        "1. first work item\n2. second work item\n3. third work item",
        "bundle",
        "r2",
    ),
)
ROW_ONE = (_row("Ship the release notes for the package.", "band", "r1"),)


def _measured(content: str) -> Measured:
    """One live canned answer — the content whole, the served
    envelope's raw with the usage object (the serve's word)."""
    raw = json.dumps(
        {
            "choices": [
                {"message": {"content": content}, "finish_reason": "stop"}
            ],
            "usage": {"completion_tokens": 42, "total_tokens": 99},
        }
    )
    return Measured(content=content, finish="stop", death=None, raw=raw)


DEAD = Measured(content=None, finish="error", death="transport", raw="boom")


class FakeServe:
    """The offline serve — the canned answers keyed by the cell's
    grammar (None the unpinned control's), the calls recorded; a
    list answer pops per call (the rework fixtures' lane)."""

    def __init__(self, answers: dict[str | None, Any]) -> None:
        self.answers = dict(answers)
        self.calls: list[dict[str, Any]] = []

    def __call__(
        self,
        messages: tuple[tuple[str, str], ...],
        pinned: bool = False,
        enable_thinking: bool = True,
        grammar: str | None = None,
    ) -> Measured:
        self.calls.append(
            {
                "messages": messages,
                "pinned": pinned,
                "enable_thinking": enable_thinking,
                "grammar": grammar,
            }
        )
        answer: Any = self.answers.get(grammar)
        served: Measured
        if isinstance(answer, list):
            served = cast(Measured, answer.pop(0))
        elif isinstance(answer, Measured):
            served = answer
        else:
            served = DEAD
        return served


def _answers() -> dict[str | None, Any]:
    """The canned answers per cell — the real grammars keyed (the
    pre-flight's own renders), the streams per the registry's
    valencies."""
    return {
        None: _measured(A_STREAM),
        renders("B"): _measured(B_STREAM),
        renders("C"): _measured(C_STREAM),
        renders("C", plan=True): _measured(PLAN_STREAM),
        renders("D"): _measured(D_STREAM),
    }


def _patched(monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path) -> None:
    """The arms module's homes re-anchored at tmp — the fixtures
    never touch the dist home."""
    monkeypatch.setattr(arms_module, "DIST", tmp_path)
    monkeypatch.setattr(arms_module, "ARCHIVE", tmp_path / "arm-receipts")
    monkeypatch.setattr(
        arms_module, "CANONICAL", tmp_path / "arm-receipts.jsonl"
    )
    monkeypatch.setattr(arms_module, "RUNS", tmp_path / "arm-runs.log")
    monkeypatch.setattr(arms_module, "SUMMARY", tmp_path / "arm-summary.json")


def test_the_preflight_refusal_nothing_fired(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The pre-flight pin — a malformed render refuses loudly
    with NOTHING fired (the whole fire refused, never a partial
    battery)."""
    _patched(monkeypatch, tmp_path)

    def broken(arm: str, path: object = None, plan: bool = False) -> str:
        """The broken render — the structural check's refusal."""
        raise ValueError(
            "REFUSED — Expected: every grammar line a rule\n"
            "Found: a malformed render\n"
            "Next-action: fix the renderer, never the serve"
        )

    monkeypatch.setattr(arms_module, "renders", broken)
    serve = FakeServe({})
    with pytest.raises(ValueError) as refused:
        arms(serve=serve, rows=ROWS, run="preflight-run")
    assert str(refused.value).startswith(
        "REFUSED — Expected: every grammar line a rule"
    )
    assert serve.calls == []


def test_the_run_print_first(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: pathlib.Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The run print pin — the fire's first stdout the run's own
    line, printed BEFORE the pre-flight hash lines."""
    _patched(monkeypatch, tmp_path)
    serve = FakeServe(_answers())
    arms(serve=serve, rows=ROWS, run="first-run")
    out = capsys.readouterr().out.splitlines()
    assert out[0] == "run: first-run"
    assert out[1] == f"pre-flight B: {grammar_hash(renders('B'))}"


def test_the_arm_major_order(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The order pin — the CELLS' blocks arm-major (A's whole
    block, then B, C, C+plan, D), the rows in the battery's order
    within each block; every ask the chat-raw lane (pinned=False,
    thinking-off, the cell's grammar — None on A)."""
    _patched(monkeypatch, tmp_path)
    serve = FakeServe(_answers())
    arms(serve=serve, rows=ROWS, run="order-run")
    assert CELLS == ("A", "B", "C", "C+plan", "D")
    grammars = [call["grammar"] for call in serve.calls]
    assert grammars == [
        None, None,
        renders("B"), renders("B"),
        renders("C"), renders("C"),
        renders("C", plan=True), renders("C", plan=True),
        renders("D"), renders("D"),
    ]
    for call in serve.calls:
        assert call["pinned"] is False
        assert call["enable_thinking"] is False
    users = [
        next(content for role, content in call["messages"] if role == "user")
        for call in serve.calls
    ]
    assert users == [row.text for _ in CELLS for row in ROWS]
    system = arms_module.ASK_PATH.read_text(encoding="utf-8")
    assert serve.calls[0]["messages"][0] == ("system", system)


def test_the_rework_policy(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The rework pin — a transport death RETRIED (the terminal
    state recorded at the bound, never a fourth blind); a shape
    violation receipted ONCE, never retried."""
    _patched(monkeypatch, tmp_path)
    answers = _answers()
    answers[renders("B")] = [DEAD, DEAD, DEAD]
    answers[renders("D")] = _measured("never the envelope")
    serve = FakeServe(answers)
    receipts = arms(serve=serve, rows=ROW_ONE, run="rework-run")
    b_receipts = [r for r in receipts if r["arm"] == "B"]
    d_receipts = [r for r in receipts if r["arm"] == "D"]
    assert [r["attempt"] for r in b_receipts] == [1, 2, 3]
    assert all(r["measured"]["death"] == "transport" for r in b_receipts)
    assert all(r["measured"]["usage"] is None for r in b_receipts)
    assert len(d_receipts) == 1
    assert d_receipts[0]["attempt"] == 1
    assert d_receipts[0]["measured"]["refusal"] is not None
    assert d_receipts[0]["measured"]["dispatches"] == []
    assert d_receipts[0]["measured"]["verdicts"] == []


def test_the_fire_time_join(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The join pin — the gate called per dispatch at the row's
    source lane (the satellites' texts joined with newlines);
    the verdicts index-aligned; the unpinned control's stream
    graded whole as its single unit."""
    _patched(monkeypatch, tmp_path)
    serve = FakeServe(_answers())
    receipts = arms(serve=serve, rows=ROWS, run="join-run")
    lane = str(ROWS[0].verdict["lane"])
    expected = [
        dict(
            run_decomp(
                "the version line\nsrc/kepric_decomp/__init__.py",
                DecompConfig.cued(), lane=lane,
            )
        ),
        dict(
            run_decomp(
                "the parse refuses the residual whole"
                "\nthe offline check lane",
                DecompConfig.cued(), lane=lane,
            )
        ),
    ]
    b = next(r for r in receipts if r["arm"] == "B")
    assert b["measured"]["verdicts"] == expected
    assert [d["verb"] for d in b["measured"]["dispatches"]] == ["GET", "CHECK"]
    a = next(r for r in receipts if r["arm"] == "A")
    assert a["measured"]["dispatches"] == [{"verb": None, "satellites": []}]
    assert a["measured"]["verdicts"] == [
        dict(run_decomp(A_STREAM, DecompConfig.cued(), lane=lane))
    ]


def test_the_rows_ten_fields_and_the_five_tuple(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The row pin — the ten fields (run, ordinal, family, label,
    arm, attempt, request, raw, measured, verdict); the (run,
    family, label, ordinal, arm) five-tuple present with its
    values; measured's nine fields; grammar_hash None on A and
    the pinned cells' own; thinking False; usage the serve's
    object."""
    _patched(monkeypatch, tmp_path)
    serve = FakeServe(_answers())
    receipts = arms(serve=serve, rows=ROWS, run="row-run")
    assert receipts
    for receipt in receipts:
        assert set(receipt) == {
            "run", "ordinal", "family", "label", "arm",
            "attempt", "request", "raw", "measured", "verdict",
        }
        assert receipt["run"] == "row-run"
        assert receipt["arm"] in CELLS
        assert isinstance(receipt["ordinal"], int)
        assert receipt["family"] in {"band", "bundle"}
        assert receipt["label"] in {"r1", "r2"}
        assert set(receipt["measured"]) == {
            "content", "finish", "death", "thinking", "grammar_hash",
            "usage", "dispatches", "verdicts", "refusal",
        }
        assert receipt["measured"]["thinking"] is False
    a = next(r for r in receipts if r["arm"] == "A")
    assert a["measured"]["grammar_hash"] is None
    assert a["measured"]["usage"] == {
        "completion_tokens": 42, "total_tokens": 99,
    }
    assert a["request"][0]["role"] == "system"
    assert a["request"][1]["content"] == ROWS[0].text
    b = next(r for r in receipts if r["arm"] == "B")
    assert b["measured"]["grammar_hash"] == grammar_hash(renders("B"))


def test_the_archive_canonical_and_runs_log(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The homes pin — the archive appended live (one line per
    receipt, preserved per run), the canonical accumulated
    across fires (a prior canonical's rows plus this fire's,
    written whole at the close — the prior rows' run field
    differing; the summary still this fire's receipts alone),
    the runs log carrying the pre-flight hashes, the cell
    openers, and the per-ask progress lines."""
    _patched(monkeypatch, tmp_path)
    prior = json.dumps({"run": "prior-run", "arm": "A"}, sort_keys=True)
    home = tmp_path / "arm-receipts.jsonl"
    home.write_text(prior + "\n", encoding="utf-8")
    serve = FakeServe(_answers())
    receipts = arms(serve=serve, rows=ROWS, run="homes-run")
    archive = tmp_path / "arm-receipts" / "homes-run.jsonl"
    lines = archive.read_text(encoding="utf-8").splitlines()
    assert len(lines) == len(receipts)
    canonical = home.read_text(encoding="utf-8").splitlines()
    assert canonical[0] == prior
    assert canonical[1:] == lines
    assert {json.loads(row)["run"] for row in canonical} == {
        "prior-run",
        "homes-run",
    }
    summary = json.loads(
        (tmp_path / "arm-summary.json").read_text(encoding="utf-8")
    )
    assert summary["cells"]["A"]["asks"] == 2
    log = (tmp_path / "arm-runs.log").read_text(encoding="utf-8")
    assert f"pre-flight B: {grammar_hash(renders('B'))}" in log
    assert f"pre-flight C: {grammar_hash(renders('C'))}" in log
    assert (
        f"pre-flight C+plan: {grammar_hash(renders('C', plan=True))}" in log
    )
    assert f"pre-flight D: {grammar_hash(renders('D'))}" in log
    assert "pre-flight A" not in log
    for cell in CELLS:
        assert f"=== cell {cell}: 2 rows" in log
    assert "[1] A band r1 attempt=1" in log
    assert "[10] D bundle r2 attempt=1" in log


def test_the_absent_canonical_no_prior(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The absent-canonical pin — no prior canonical at the close:
    the fire's rows alone (the standing form — the canonical the
    same bytes as the run's archive)."""
    _patched(monkeypatch, tmp_path)
    serve = FakeServe(_answers())
    arms(serve=serve, rows=ROW_ONE, cells=("B",), run="absent-run")
    archive = tmp_path / "arm-receipts" / "absent-run.jsonl"
    canonical = (tmp_path / "arm-receipts.jsonl").read_text(encoding="utf-8")
    assert canonical == archive.read_text(encoding="utf-8")


def test_the_summary_at_the_close(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The close pin — the summary computed (referees called on
    the receipts) and dist/arm-summary.json written; the cells'
    signals, the contrasts, the plan cost, and the skips note
    carried."""
    _patched(monkeypatch, tmp_path)
    serve = FakeServe(_answers())
    arms(serve=serve, rows=ROWS, run="close-run")
    summary = json.loads(
        (tmp_path / "arm-summary.json").read_text(encoding="utf-8")
    )
    assert set(summary["cells"]) == {"A", "B", "C", "C+plan", "D"}
    assert set(summary["contrasts"]) == {"B/A", "C/A", "D/A", "C+plan/C"}
    assert "plan_cost" in summary
    assert "skips_note" in summary
    assert summary["cells"]["B"]["asks"] == 2
    assert summary["cells"]["B"]["units"] == 4
    assert summary["cells"]["A"]["units"] == 2
    assert summary["cells"]["A"]["primary"]["k"] == 2
    assert summary["cells"]["A"]["primary"]["n"] == 2


def test_one_cell_fires_just_that_cell(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The one-cell pin — the cells parameter honored: just that
    cell's block, the receipts' arm values all the one cell, the
    battery's rows in loads' order within it."""
    _patched(monkeypatch, tmp_path)
    serve = FakeServe(_answers())
    receipts = arms(serve=serve, rows=ROWS, cells=("B",), run="one-run")
    assert [r["arm"] for r in receipts] == ["B", "B"]
    assert [call["grammar"] for call in serve.calls] == [
        renders("B"),
        renders("B"),
    ]


def test_multiple_cells_roster_order_never_argv(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The selection pin — the argv reversed (D, B) still the
    roster's order (B's block then D's): the entry's parse and
    the fire's loop both, never argv's."""
    _patched(monkeypatch, tmp_path)
    serve = FakeServe(_answers())
    receipts = arms(serve=serve, rows=ROWS, cells=("D", "B"), run="roster-run")
    assert [r["arm"] for r in receipts] == ["B", "B", "D", "D"]
    assert [call["grammar"] for call in serve.calls] == [
        renders("B"),
        renders("B"),
        renders("D"),
        renders("D"),
    ]
    seen: dict[str, Any] = {}

    def stub(run: str, cells: tuple[str, ...]) -> tuple[dict[str, Any], ...]:
        seen["cells"] = cells
        return ()

    monkeypatch.setattr(arms_module, "arms", stub)
    (tmp_path / "arm-summary.json").write_text("{}", encoding="utf-8")
    assert arms_module.main(["D", "B"]) == 0
    assert seen["cells"] == ("B", "D")


def test_the_unknown_cell_refusal_three_line(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: pathlib.Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The refusal pin — an unknown cell name refuses loudly at
    the entry: the three-line Expected/Found/Next-action form,
    the legal set named, exit 1, nothing fired."""
    _patched(monkeypatch, tmp_path)
    assert arms_module.main(["nope"]) == 1
    out = capsys.readouterr().out
    assert out.startswith(
        "REFUSED — Expected: cell names from the roster"
        " (A, B, C, C+plan, D)"
    )
    assert "Found: nope" in out
    assert "Next-action: name the cells to fire, or none for all five" in out
    assert not (tmp_path / "arm-runs.log").exists()


def test_no_argument_all_five(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """The standing-form pin — no cells named (the empty argv at
    the entry) selects all five, the standing fire unchanged."""
    _patched(monkeypatch, tmp_path)
    seen: dict[str, Any] = {}

    def stub(run: str, cells: tuple[str, ...]) -> tuple[dict[str, Any], ...]:
        seen["cells"] = cells
        return ()

    monkeypatch.setattr(arms_module, "arms", stub)
    (tmp_path / "arm-summary.json").write_text("{}", encoding="utf-8")
    assert arms_module.main([]) == 0
    assert seen["cells"] == CELLS
