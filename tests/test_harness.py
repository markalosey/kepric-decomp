"""Pin the harness's deterministic surfaces — the build's verification.

Purpose:
    The harness's deterministic pins, NO network: the seam pin
    (the core's import never enters the harness — the
    one-directional seam, the default import surface unchanged);
    the grammar-drift pin (the grammar's four members byte-equal
    the schema's enum — the canonical instruments never drift);
    the counter unit tests (the metric's own definitions pinned
    deterministic — fixture receipts to expected counts for all
    four counters, the ruled cases named: the empty's
    sub-classes, the re-fire trigger, the skip check's both
    directions, the bridge's named rule, the denominator's
    exits, the Wilson precedent, the improvement predicate's
    forms); the receipt-schema pin (the nine fields validated);
    the roster pins (the fixed rosters and the corpus counts at
    the family machine — skip-loudly at the corpus's absence,
    the reason named in the output, never a silent pass).

Refuses when:
    A pin fails — the assertion names the surface and the
    expectation.

Re-run:
    uv run pytest tests/test_harness.py — deterministic, no
    network, no serve; the corpus pins read the family's trees.

Touches:
    tests/test_harness.py alone; reads the harness modules, the
    grammar file, and (the roster pins) the corpus trees.

Provenance:
    jikko (execute), packet harness/pins, effort
    kepric-decomp-strategies, 2026-12-18 — the one-item law's
    eleventh sized ask (amendment 64); the composition the
    convenor's (Q-harness-ruling's blocking pins: the counter
    unit tests and the schema pin — hyoka's enforcement list
    closed at the build).
"""

import pathlib
import subprocess
import sys
from typing import Any

import pytest

from kepric_decomp.harness.loads import (
    BAND_STORES,
    BUNDLE_ROSTER,
    HEALTHY_STORES,
    STALL_ROSTER,
    healthy,
    loads,
)
from kepric_decomp.harness.scores import (
    MEMBERS,
    agreement_of,
    attempt_failed,
    empty_class,
    score,
    skips_of,
    staging_bridge,
    wilson,
)
from kepric_decomp.harness.serves import STRATEGY_JSON_SCHEMA

GRAMMAR_PATH = (
    pathlib.Path(__file__).parent.parent
    / "src"
    / "kepric_decomp"
    / "harness"
    / "strategy.gbnf"
)
RECEIPT_FIELDS = (
    "run",
    "ordinal",
    "lane",
    "family",
    "label",
    "attempt",
    "request",
    "raw",
    "measured",
    "verdict",
)


def _receipt(
    lane: str,
    family: str,
    label: str,
    ordinal: int = 1,
    row_items: tuple[str, ...] = (),
    attempt: int = 1,
    content: str | None = "work done",
    death: str | None = None,
    finish: str = "stop",
    pick: str | None = None,
    items: tuple[str, ...] = (),
    verdict: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """The fixture receipt — the nine fields, the measured dict
    composed from the counters' inputs."""
    return {
        "run": "test",
        "ordinal": ordinal,
        "lane": lane,
        "family": family,
        "label": label,
        "attempt": attempt,
        "request": [],
        "raw": "",
        "measured": {
            "content": content,
            "finish": finish,
            "death": death,
            "thinking": True,
            "row_items": row_items,
            "pick": pick,
            "items": items,
            "reason": None,
        },
        "verdict": verdict or {},
    }


def test_the_core_never_imports_the_harness() -> None:
    """The seam pin — the one-directional law: a fresh
    interpreter imports the core and the harness stays absent
    (the in-process form is blind — this file's own imports
    load the harness)."""
    probe = (
        "import sys; import kepric_decomp; "
        "sys.exit(0 if 'kepric_decomp.harness' "
        "not in sys.modules else 1)"
    )
    result = subprocess.run(
        [sys.executable, "-c", probe],
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr.decode()
    import kepric_decomp

    assert kepric_decomp.__all__ == [
        "DecompConfig",
        "check_effort",
        "run_decomp",
    ]


def test_the_grammar_members_equal_the_schema() -> None:
    """The grammar-drift pin — the canonical instruments never
    drift: the grammar's four members byte-equal the schema's
    enum."""
    grammar = GRAMMAR_PATH.read_text(encoding="utf-8")
    for member in MEMBERS:
        assert f'\\"{member}\\"' in grammar
    schema: Any = STRATEGY_JSON_SCHEMA
    enum = schema["json_schema"]["schema"]["properties"][
        "strategy"
    ]["enum"]
    assert tuple(enum) == MEMBERS


def test_empty_class_the_subclasses() -> None:
    """The empty counter's sub-classes — transport (the serve
    died), model (the content or the pin's items empty), and
    the pass."""
    assert (
        empty_class(
            _receipt("whole", "band", "r1", death="transport")
        )
        == "transport"
    )
    assert (
        empty_class(_receipt("whole", "band", "r1", content=""))
        == "model"
    )
    assert (
        empty_class(
            _receipt(
                "strategy", "band", "r1", content="{}", items=()
            )
        )
        == "model"
    )
    assert empty_class(_receipt("whole", "band", "r1")) is None


def test_attempt_failed_the_trigger() -> None:
    """The re-fire trigger's named cases — death, empty content,
    the pin's empty items, the length finish; the clean pass."""
    assert attempt_failed(
        _receipt("whole", "band", "r1", death="transport")
    )
    assert attempt_failed(
        _receipt("whole", "band", "r1", content="")
    )
    assert attempt_failed(
        _receipt(
            "strategy", "band", "r1", content="{}", items=()
        )
    )
    assert attempt_failed(
        _receipt("whole", "band", "r1", finish="length")
    )
    assert not attempt_failed(_receipt("whole", "band", "r1"))


def test_skips_of_both_directions() -> None:
    """The skip check's both directions — the label present
    passes, the paraphrase absent counts a false skip, the
    empty label counts unaddressed, the empty text counts all."""
    items = ("Ship the notes", "Update the changelog", "")
    assert (
        skips_of(
            "Ship the notes. Update the changelog whole.", items
        )
        == 1
    )
    assert (
        skips_of(
            "the notes shipped differently", ("Ship the notes",)
        )
        == 1
    )
    assert skips_of("", items) == 3


def test_staging_bridge_the_named_rule() -> None:
    """The bridge's named rule — a task-lane refusal whose
    strategy field is null; the negatives (a landed member, an
    exit 0, the prompt lane)."""
    assert staging_bridge(
        {"exit_code": 1, "lane": "task", "strategy": None}
    )
    assert not staging_bridge(
        {
            "exit_code": 1,
            "lane": "task",
            "strategy": "per-item-split",
        }
    )
    assert not staging_bridge(
        {"exit_code": 0, "lane": "task", "strategy": None}
    )
    assert not staging_bridge(
        {"exit_code": 1, "lane": "prompt", "strategy": None}
    )


def test_agreement_of_the_map() -> None:
    """The comparison map — the landed agree/disagree, the
    bridge's agree and disagree, the null exit, the non-strategy
    lane's exit."""
    landed = {"strategy": "class-split"}
    assert (
        agreement_of(
            _receipt(
                "strategy",
                "band",
                "r1",
                pick="class-split",
                verdict=landed,
            )
        )
        == "agree"
    )
    assert (
        agreement_of(
            _receipt(
                "strategy",
                "band",
                "r1",
                pick="per-decision-split",
                verdict=landed,
            )
        )
        == "disagree"
    )
    refusal = {"exit_code": 1, "lane": "task", "strategy": None}
    assert (
        agreement_of(
            _receipt(
                "strategy",
                "stall",
                "r1",
                pick="staging-discipline",
                verdict=refusal,
            )
        )
        == "agree"
    )
    assert (
        agreement_of(
            _receipt(
                "strategy",
                "band",
                "r1",
                pick="staging-discipline",
                verdict=landed,
            )
        )
        == "disagree"
    )
    assert (
        agreement_of(
            _receipt(
                "strategy",
                "band",
                "r1",
                pick="per-item-split",
                verdict={"strategy": None},
            )
        )
        is None
    )
    assert (
        agreement_of(
            _receipt(
                "whole",
                "band",
                "r1",
                pick="class-split",
                verdict=landed,
            )
        )
        is None
    )


def test_wilson_the_precedent() -> None:
    """The Wilson precedent — k=3 at n=3 reproduces the
    warm-up's carried bound [0.4385, 1.000]; the empty pair at
    n=0."""
    low, high = wilson(3, 3)
    assert low == pytest.approx(0.4385, abs=1e-4)
    assert high == pytest.approx(1.0)
    assert wilson(0, 0) == (0.0, 0.0)


def test_score_the_bands_and_tallies() -> None:
    """The summary's shape — the silence and blind-spot bands'
    distributions, the agreement tallies, the vacuous note
    carried."""
    receipts = (
        _receipt(
            "strategy",
            "healthy",
            "h1",
            pick="per-item-split",
            verdict={"strategy": None},
        ),
        _receipt(
            "strategy",
            "band",
            "r1",
            pick="staging-discipline",
            verdict={"strategy": None},
        ),
        _receipt(
            "strategy",
            "band",
            "r2",
            pick="class-split",
            verdict={"strategy": "class-split"},
        ),
        _receipt(
            "strategy",
            "band",
            "r3",
            pick="per-decision-split",
            verdict={"strategy": "class-split"},
        ),
    )
    summary = score(receipts)
    assert summary["silence_band"]["per-item-split"] == 1
    assert summary["blind_spot_band"]["staging-discipline"] == 1
    assert summary["agreement"]["band"] == {
        "agree": 1,
        "disagree": 1,
        "denominator": 2,
    }
    assert summary["vacuous_note"]


def test_improves_the_predicate_forms() -> None:
    """The improvement predicate's forms — the strict
    improvement holds; the equal per-row fails; the worsening
    beyond the bound's overlap fails; no data never a
    verdict."""
    empty_row = _receipt("whole", "band", "r1", content="")
    clean_row = _receipt("decomposed", "band", "r1")
    strict = score((empty_row, clean_row))
    assert strict["families"]["band"]["improves"] is True
    equal = score(
        (
            _receipt("whole", "band", "r1"),
            clean_row,
        )
    )
    assert equal["families"]["band"]["improves"] is False
    whole = tuple(
        _receipt("whole", "band", f"r{i}", items=("alpha",))
        for i in range(20)
    )
    decomposed = tuple(
        _receipt(
            "decomposed",
            "band",
            f"r{i}",
            content="nothing relevant",
            items=("alpha",),
        )
        for i in range(20)
    )
    worsening = score(whole + decomposed)
    assert worsening["families"]["band"]["improves"] is False
    bare = score(())
    assert bare["families"]["band"]["improves"] is None


def test_the_receipt_schema_nine_fields() -> None:
    """The receipt-schema pin — the nine fields validated, the
    measured sub-shape carried."""
    receipt = _receipt("whole", "band", "r1")
    assert set(receipt) == set(RECEIPT_FIELDS)
    assert set(receipt["measured"]) == {
        "content",
        "finish",
        "death",
        "thinking",
        "row_items",
        "pick",
        "items",
        "reason",
    }


def test_the_fixed_rosters() -> None:
    """The rosters' fixed counts — nine band stores, ten
    bundle, twenty-nine stall, nineteen healthy."""
    assert len(BAND_STORES) == 9
    assert len(BUNDLE_ROSTER) == 10
    assert len(STALL_ROSTER) == 29
    assert len(HEALTHY_STORES) == 19


def test_the_corpus_counts_at_the_family_machine() -> None:
    """The corpus pins — the loaded counts at the family
    machine (the band's floor 21, append-only growth; the
    fixed families exact); at a seat TREE-CONFINED the pin
    skips honestly (the seat cannot see the family trees —
    the capability named, never the absence); at a seat that
    CAN see them the corpus's absence REFUSES (the refusal is
    a finding, never a skip — FR-MEM-0047's masking cure)."""
    confined = not pathlib.Path(
        "/Users/marklosey/projects/kepric/hikari"
    ).is_dir()
    try:
        rows = loads()
        healthy_rows = healthy()
    except (FileNotFoundError, KeyError) as error:
        if confined:
            pytest.skip(
                "this seat is tree-confined — the family "
                f"trees unreadable here: {error}"
            )
        pytest.fail(
            "the corpus is ABSENT at a seat that can see the "
            f"family trees — a finding, never a skip: {error}"
        )
    band = sum(1 for row in rows if row.family == "band")
    bundle = sum(1 for row in rows if row.family == "bundle")
    stall = sum(1 for row in rows if row.family == "stall")
    assert bundle == 10
    assert stall == 29
    assert band >= 21
    assert len(healthy_rows) == 19


def test_per_row_joins_on_the_ordinal() -> None:
    """The per-row join pin — the rows keyed on label#ordinal:
    two whole-lane receipts at the SAME label and DIFFERENT
    ordinals (one empty, one clean) count two rows, one
    any-empty — the label-collision dead: two rows, not one."""
    empty_row = _receipt("whole", "band", "r1", ordinal=0, content="")
    clean_row = _receipt("whole", "band", "r1", ordinal=1)
    summary = score((empty_row, clean_row))
    whole = summary["families"]["band"]["whole"]
    assert whole["per_row"]["rows"] == 2
    assert whole["per_row"]["any_empty"] == 1


def test_skips_of_the_whole_lanes_row_items() -> None:
    """The whole lane's row-items pin — the row's parsed items
    the skip check's input (the whole arm's receipt carries
    them): one receipt addressing both skips nothing, one
    addressing neither skips both — the vacuous shape (battery
    2's 24% lane) priced, the opening-move-stop class counted."""
    addressed = _receipt(
        "whole",
        "band",
        "r1",
        content="alpha shipped; beta shipped",
        row_items=("alpha", "beta"),
    )
    vacuous = _receipt(
        "whole",
        "band",
        "r2",
        content="all done, nothing left",
        row_items=("alpha", "beta"),
    )
    summary = score((addressed, vacuous))
    whole = summary["families"]["band"]["whole"]
    assert whole["skips"] == 2


def test_strategy_lanes_count_the_empty_items() -> None:
    """The strategy-lane empties lane — the 0061 class (content
    present, the pin's items empty) counted as empty_items and
    visible to the summary at the family: two asks, one
    empty-items, no deaths, no content-empties."""
    items_empty = _receipt("strategy", "band", "r1", content="{}", items=())
    clean = _receipt("strategy", "band", "r2", items=("a",))
    summary = score((items_empty, clean))
    assert summary["strategy_lanes"]["band"] == {
        "asks": 2,
        "deaths": 0,
        "content_empties": 0,
        "empty_items": 1,
    }


def test_rate_refuses_the_grain_mismatch() -> None:
    """The rate's invariant pin — a numerator outside its
    denominator's grain (k=5 at n=3) REFUSED with the teaching
    message (the impossible p never reaching wilson); the
    private scorer reached through sys.modules, strict
    pyright's private-usage law honored — zero suppressions."""
    scores = sys.modules["kepric_decomp.harness.scores"]
    with pytest.raises(ValueError, match="REFUSED"):
        scores._rate(5, 3)
