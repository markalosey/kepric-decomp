"""The referee's fixtures — synthetic receipts, the pure scorer pinned.

Purpose:
    Pin referees' contract at the offline lane: the primary from
    synthetic receipts (the share of the cell's graded units the
    gate counts within max_p, Wilson-bounded at z=1.96, the
    counted distribution beside it), the three-class taxonomy's
    receipt mapping (death → transport, empty content on a live
    return → model, the refusal on non-empty content →
    shape-violation), the purity hits and the fork sums, rework
    per ask, the row-grain agreement at the landed denominator,
    the improves form's four verdicts (improvement / not-strict /
    disjoint-worsening / None-on-missing), the contrasts at the
    family grain over matched rows, the skips' named-absent note,
    the last-run-wins read (the later run's verdicts win, the
    earlier run's rows not counted; the within-run rework terminal
    preserved; the run-counts note),
    the plan pair's cost beside the signals (never inside
    improves), and the re-derive lane (the canonical read, the
    summary recomputed and printed, dist/arm-summary.json landed
    standalone; the absent canonical refusing three-line).

Refuses when:
    A pin fails — the assertion names the surface and the
    expectation.

Re-run:
    pytest tests/test_referees.py — deterministic, offline, no
    network, no serve; the synthetic receipts the fixtures.

Touches:
    tests/test_referees.py alone; reads the referees module
    (read-only); the tmp fixtures at tmp_path (never the dist
    home).

Provenance:
    jikko (execute), packet build/b5-b7, effort
    qwen-grammar-eval, 2026-12-21 — the dispatch's ruled fixture
    set, authored with the module in one patch (green on
    landing, never RED); the test_harness.py counter-fixture
    precedent's shape. Packet cure-c, 2026-12-22 — the
    last-run-wins fixtures.
"""

import json
from typing import Any

import kepric_decomp.harness.referees as referees_module
from kepric_decomp.harness.referees import improves, main, referees
from kepric_decomp.harness.scores import wilson


def _unit(
    counted: int,
    offloaded: int = 0,
    exit_code: int = 0,
    lane: str = "task",
) -> dict[str, Any]:
    """One graded unit's verdict — the gate's mapping shape,
    counted_items the primary's input, the purity class's
    discriminator carried (exit 1 with offloaded forks)."""
    return {
        "expected": "at most 2 work items per dispatch",
        "found": f"{counted} work items counted",
        "next_action": "proceed",
        "exit_code": exit_code,
        "ok": exit_code == 0,
        "lane": lane,
        "strategy": None,
        "advisory": {
            "imperative_initial": 0,
            "choice_verbs": 0,
            "decision_nouns": 0,
            "offloaded_forks": offloaded,
            "resolved_forks": 0,
            "counted_items": counted,
        },
    }


def _receipt(
    arm: str,
    label: str,
    ordinal: int = 0,
    family: str = "band",
    run: str = "test-run",
    attempt: int = 1,
    content: str | None = "the stream",
    death: str | None = None,
    finish: str = "stop",
    dispatches: list[dict[str, Any]] | None = None,
    verdicts: list[dict[str, Any]] | None = None,
    refusal: str | None = None,
    usage: dict[str, Any] | None = None,
    row_counted: int = 0,
) -> dict[str, Any]:
    """One synthetic arm receipt — the ten fields whole, the
    measured shape composed from the counters' inputs."""
    return {
        "run": run,
        "ordinal": ordinal,
        "family": family,
        "label": label,
        "arm": arm,
        "attempt": attempt,
        "request": [],
        "raw": "",
        "measured": {
            "content": content,
            "finish": finish,
            "death": death,
            "thinking": False,
            "grammar_hash": None,
            "usage": usage,
            "dispatches": dispatches or [],
            "verdicts": verdicts or [],
            "refusal": refusal,
        },
        "verdict": {
            "advisory": {"counted_items": row_counted},
            "lane": "task",
        },
    }


def _rate(k: int, n: int) -> dict[str, Any]:
    """One rate's fixture form — the module's own shape (the Wilson
    bound at z=1.96, the None fields at the empty denominator)."""
    if n <= 0:
        return {"k": k, "n": n, "rate": None, "low": None, "high": None}
    low, high = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n, "low": low, "high": high}


def _side(
    within: tuple[int, int],
    purity: tuple[int, int] = (0, 0),
    shape: tuple[int, int] = (0, 0),
) -> dict[str, Any]:
    """One contrast side's signal dict — the improves form's input,
    the primary over the units and the guard rails at their grains."""
    return {
        "primary": _rate(*within),
        "purity_rate": _rate(*purity),
        "transport_rate": _rate(0, 0),
        "model_rate": _rate(0, 0),
        "shape_violation_rate": _rate(*shape),
        "rework_rate": _rate(0, 0),
    }


def test_the_primary_from_synthetic_receipts() -> None:
    """The primary pin — the share of the cell's graded units
    counted within max_p (advisory.counted_items ≤ 2),
    Wilson-bounded, the counted distribution beside it."""
    receipts = (
        _receipt("B", "r1", verdicts=[_unit(0), _unit(1), _unit(5)]),
        _receipt("B", "r2", verdicts=[_unit(2)]),
    )
    summary = referees(receipts)
    cell = summary["cells"]["B"]
    assert cell["asks"] == 2
    assert cell["units"] == 4
    assert cell["primary"]["k"] == 3
    assert cell["primary"]["n"] == 4
    assert cell["primary"]["rate"] == 0.75
    assert cell["primary"]["low"] < 0.75 < cell["primary"]["high"]
    assert cell["counted_distribution"] == {"0": 1, "1": 1, "2": 1, "5": 1}


def test_the_taxonomy_three_classes() -> None:
    """The taxonomy pin — the receipt mapping: death → transport,
    empty content on a live return → model, the refusal on
    non-empty content → shape-violation; the clean ask in no
    class."""
    receipts = (
        _receipt("B", "r1", content=None, death="transport", finish="error"),
        _receipt("B", "r2", content=""),
        _receipt("B", "r3", content="garbage", refusal="REFUSED — the parse"),
        _receipt("B", "r4", content="clean work", verdicts=[_unit(0)]),
    )
    taxonomy = referees(receipts)["cells"]["B"]["taxonomy"]
    assert taxonomy["transport"]["k"] == 1
    assert taxonomy["transport"]["n"] == 4
    assert taxonomy["transport"]["rate"] == 0.25
    assert taxonomy["model"]["k"] == 1
    assert taxonomy["model"]["rate"] == 0.25
    assert taxonomy["shape_violation"]["k"] == 1
    assert taxonomy["shape_violation"]["rate"] == 0.25


def test_the_purity_hits_and_fork_sums() -> None:
    """The purity pin — the task-lane purity refusals counted (exit
    1 with offloaded_forks ≥ 1), the ceiling's own exit 1 (no
    offloaded fork) never a purity hit; the fork sums beside."""
    receipts = (
        _receipt(
            "C",
            "r1",
            verdicts=[
                _unit(0, offloaded=1, exit_code=1),
                _unit(5, exit_code=1),
                _unit(2),
            ],
        ),
        _receipt(
            "C",
            "r2",
            verdicts=[_unit(3, offloaded=2, exit_code=1)],
        ),
    )
    purity = referees(receipts)["cells"]["C"]["purity"]
    assert purity["hits"] == 2
    assert purity["offloaded_forks"] == 3
    assert purity["resolved_forks"] == 0


def test_rework_per_ask() -> None:
    """The rework pin — the excess attempts beyond the first summed
    over the asks, the rate over the asks."""
    receipts = (
        _receipt("B", "r1", attempt=1, verdicts=[_unit(0)]),
        _receipt("B", "r1", attempt=2, verdicts=[_unit(0)]),
        _receipt("B", "r2", attempt=3, content=None, death="transport"),
    )
    rework = referees(receipts)["cells"]["B"]["rework_per_ask"]
    assert rework["k"] == 3
    assert rework["n"] == 3
    assert rework["rate"] == 1.0


def test_the_row_grain_agreement() -> None:
    """The agreement pin — the parsed dispatch count vs the row
    verdict's counted_items, agree iff equal, at the landed
    denominator; the unpinned control's unit (verb None) exits the
    denominator."""
    parsed: list[dict[str, Any]] = [
        {"verb": "GET", "satellites": []},
        {"verb": "CHECK", "satellites": []},
    ]
    unit: list[dict[str, Any]] = [{"verb": None, "satellites": []}]
    receipts = (
        _receipt(
            "B", "r1", dispatches=parsed, verdicts=[_unit(0), _unit(0)],
            row_counted=2,
        ),
        _receipt(
            "B", "r2", dispatches=parsed, verdicts=[_unit(0), _unit(0)],
            row_counted=3,
        ),
        _receipt(
            "A", "r1", dispatches=unit, verdicts=[_unit(1)], row_counted=2,
        ),
        _receipt(
            "B", "r3", dispatches=[], verdicts=[], refusal="REFUSED",
            content="garbage", row_counted=1,
        ),
    )
    summary = referees(receipts)
    assert summary["cells"]["B"]["row_agreement"] == {
        "agree": 1,
        "disagree": 1,
        "denominator": 2,
    }
    assert summary["cells"]["A"]["row_agreement"] == {
        "agree": 0,
        "disagree": 0,
        "denominator": 0,
    }


def test_improves_the_forms() -> None:
    """The improves pin — the strict improvement holds; the equal
    primary fails; the disjoint guard-rail worsening fails; the
    missing data on either side never a verdict."""
    assert improves(_side((4, 4)), _side((0, 4))) is True
    assert improves(_side((2, 4)), _side((2, 4))) is False
    assert improves(_side((1, 4)), _side((3, 4))) is False
    disjoint = improves(
        _side((4, 4), purity=(8, 8)),
        _side((0, 4), purity=(0, 8)),
    )
    assert disjoint is False
    assert improves(_side((0, 0)), _side((2, 4))) is None
    assert improves(_side((2, 4)), _side((0, 0))) is None


def test_the_contrasts_at_the_family_grain() -> None:
    """The contrasts pin — B/A, C/A, D/A, C+plan/C each at the
    family grain over matched rows; the family unmatched on a
    side never a verdict."""
    a = _receipt("A", "r1", verdicts=[_unit(5)])
    b = _receipt("B", "r1", verdicts=[_unit(0), _unit(1)])
    c = _receipt("C", "r1", verdicts=[_unit(5)])
    d = _receipt("D", "r1", verdicts=[_unit(0)])
    plan = _receipt("C+plan", "r1", verdicts=[_unit(0), _unit(1)])
    lonely = _receipt("C", "r9", family="bundle", verdicts=[_unit(0)])
    summary = referees((a, b, c, d, plan, lonely))
    assert set(summary["contrasts"]) == {"B/A", "C/A", "D/A", "C+plan/C"}
    assert summary["contrasts"]["B/A"] == {"band": True, "bundle": None}
    assert summary["contrasts"]["C+plan/C"] == {"band": True, "bundle": None}


def test_last_run_wins_two_runs_of_one_cell() -> None:
    """The last-run-wins pin — two runs of the same cell in one
    receipts set: the later run's verdicts win (the contrast's
    input), the earlier run's rows not counted."""
    early = (
        _receipt(
            "A", "r1", run="2026-12-21T10:00:00", verdicts=[_unit(0)]
        ),
        _receipt(
            "B",
            "r1",
            run="2026-12-21T10:00:00",
            verdicts=[_unit(5)],
            dispatches=[{"verb": "GET", "satellites": []}],
            row_counted=1,
        ),
    )
    late = (
        _receipt(
            "A", "r1", run="2026-12-22T11:00:00", verdicts=[_unit(5)]
        ),
        _receipt(
            "B",
            "r1",
            run="2026-12-22T11:00:00",
            verdicts=[_unit(0)],
            dispatches=[{"verb": "GET", "satellites": []}],
            row_counted=2,
        ),
    )
    summary = referees(early + late)
    assert summary["contrasts"]["B/A"]["band"] is True
    assert summary["cells"]["B"]["row_agreement"] == {
        "agree": 0,
        "disagree": 1,
        "denominator": 1,
    }


def test_the_within_run_rework_terminal_preserved() -> None:
    """The within-run terminal pin — the later run carries a
    multi-attempt chain: its max-attempt terminal the row (the
    current rule, unchanged), the earlier run superseded whole
    (the run comparison over the attempt — the later run wins)."""
    chain_first = _receipt(
        "B",
        "r1",
        run="2026-12-22T11:00:00",
        attempt=1,
        verdicts=[_unit(5)],
        dispatches=[{"verb": "GET", "satellites": []}],
        row_counted=2,
    )
    chain_terminal = _receipt(
        "B",
        "r1",
        run="2026-12-22T11:00:00",
        attempt=2,
        verdicts=[_unit(0)],
        dispatches=[
            {"verb": "GET", "satellites": []},
            {"verb": "CHECK", "satellites": []},
        ],
        row_counted=2,
    )
    superseded = _receipt(
        "B",
        "r1",
        run="2026-12-21T10:00:00",
        attempt=3,
        verdicts=[_unit(5)],
        dispatches=[{"verb": "GET", "satellites": []}],
        row_counted=9,
    )
    summary = referees((superseded, chain_first, chain_terminal))
    assert summary["cells"]["B"]["row_agreement"] == {
        "agree": 1,
        "disagree": 0,
        "denominator": 1,
    }


def test_the_run_counts_note() -> None:
    """The run-counts pin — the summary's notes name the
    last-run-wins rule and the per-cell run counts (which runs
    contributed)."""
    receipts = (
        _receipt(
            "B", "r1", run="2026-12-21T10:00:00", verdicts=[_unit(0)]
        ),
        _receipt(
            "B", "r2", run="2026-12-22T11:00:00", verdicts=[_unit(0)]
        ),
        _receipt(
            "B", "r2", run="2026-12-22T11:00:00", attempt=2,
            verdicts=[_unit(0)]
        ),
        _receipt(
            "A", "r1", run="2026-12-22T11:00:00", verdicts=[_unit(5)]
        ),
    )
    summary = referees(receipts)
    assert summary["last_run_wins_note"] == (
        "last-run-wins per (family, label, ordinal, arm) — re-fired cells "
        "supersede their earlier runs"
    )
    assert summary["run_counts"] == {
        "A": {"2026-12-22T11:00:00": 1},
        "B": {"2026-12-21T10:00:00": 1, "2026-12-22T11:00:00": 2},
    }


def test_the_skips_named_absent_note() -> None:
    """The skips pin — the structural blindness NAMED (the arm
    battery threads no row items), never a silent zero."""
    note = referees(())["skips_note"]
    assert "ABSENT" in note
    assert "no row items" in note


def test_the_plan_cost_beside_the_signals() -> None:
    """The plan cost pin — the totals/means per cell and the
    matched-row delta C+plan-minus-C; carried beside the signals,
    never inside improves (a usage-only change never flips a
    contrast)."""
    receipts = (
        _receipt("C", "r1", usage={"completion_tokens": 100}),
        _receipt("C", "r2", usage={"completion_tokens": 200}),
        _receipt("C+plan", "r1", usage={"completion_tokens": 150}),
        _receipt("C+plan", "r2", usage={"completion_tokens": 250}),
    )
    cost = referees(receipts)["plan_cost"]
    assert cost["C"] == {"total": 300, "mean": 150.0, "receipts": 2}
    assert cost["C+plan"] == {"total": 400, "mean": 200.0, "receipts": 2}
    delta = cost["matched_row_delta"]
    assert delta["rows"] == 2
    assert delta["C_mean"] == 150.0
    assert delta["C+plan_mean"] == 200.0
    assert delta["delta"] == 50.0
    cheap = (
        _receipt("A", "r1", verdicts=[_unit(5)], usage={"completion_tokens": 1}),
        _receipt("B", "r1", verdicts=[_unit(0)], usage={"completion_tokens": 2}),
    )
    dear = (
        _receipt(
            "A", "r1", verdicts=[_unit(5)], usage={"completion_tokens": 9000}
        ),
        _receipt(
            "B", "r1", verdicts=[_unit(0)], usage={"completion_tokens": 9000}
        ),
    )
    assert referees(cheap)["contrasts"] == referees(dear)["contrasts"]


def test_the_rederive_lane(
    tmp_path: Any,
    monkeypatch: Any,
    capsys: Any,
) -> None:
    """The re-derive pin — the canonical read, the summary
    recomputed and printed, dist/arm-summary.json landed
    standalone; the absent canonical refusing three-line."""
    receipts = (_receipt("A", "r1", verdicts=[_unit(0)]),)
    home = tmp_path / "arm-receipts.jsonl"
    home.write_text(
        "".join(json.dumps(r, sort_keys=True) + "\n" for r in receipts),
        encoding="utf-8",
    )
    summary_home = tmp_path / "arm-summary.json"
    monkeypatch.setattr(referees_module, "CANONICAL", home)
    monkeypatch.setattr(referees_module, "SUMMARY", summary_home)
    assert main() == 0
    landed = json.loads(summary_home.read_text(encoding="utf-8"))
    assert landed == referees(receipts)
    assert json.loads(capsys.readouterr().out) == landed
    monkeypatch.setattr(referees_module, "CANONICAL", tmp_path / "absent.jsonl")
    assert main() == 1
    refusal = capsys.readouterr().out
    assert refusal.startswith("REFUSED — Expected: the arm receipts at ")
    assert "Found: absent" in refusal
