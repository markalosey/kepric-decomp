"""The noise-band instrument's fixtures — crosses() at tmp homes only.

Purpose:
    The offline battery over crosses(): two synthetic post-cure fires
    (ordinal-keyed pairs; a pick diff, an items diff, a death-class
    diff collected; the signal deltas computed; fire-A-only and
    fire-B-only keys counted honestly), the pre-cure degradation (one
    fire without ordinals — the label-grain join, the grain named in
    the output), the band JSON's shape, and the missing-home refusal —
    the real homes NEVER touched (tmp receipt files only, no live
    asks, no live crossing).

Refuses when:
    Nothing — the fixtures carry their own receipt factories; the
    instrument's own refusals are the tested subject.

Re-run:
    Deterministic — the same synthetic fires produce the same bands
    every time; pytest's tmp_path isolates every home.

Touches:
    tests/test_crosses.py alone; reads and writes only under
    pytest's tmp_path — the real dist/ homes never touched.

Provenance:
    jikko (execute), packet build/b8, effort qwen-grammar-eval,
    2026-12-20 — the receipt shape fires.py's ten-field form, the
    signal expectations scores.py's precedent.
"""

import json
import pathlib

from kepric_decomp.harness.crosses import crosses


def _receipt(
    run: str,
    family: str,
    label: str,
    ordinal: int | None,
    lane: str,
    attempt: int = 1,
    pick: str | None = None,
    items: tuple[str, ...] = (),
    content: str = "some return text",
    death: str | None = None,
    finish: str = "stop",
    row_items: tuple[str, ...] = (),
    strategy: str | None = None,
) -> dict[str, object]:
    """One synthetic receipt — fires.py's ten-field shape."""
    return {
        "run": run,
        "ordinal": ordinal,
        "lane": lane,
        "family": family,
        "label": label,
        "attempt": attempt,
        "request": [{"role": "user", "content": "ask"}],
        "raw": "raw",
        "measured": {
            "content": content,
            "finish": finish,
            "death": death,
            "thinking": True,
            "row_items": list(row_items),
            "pick": pick,
            "items": list(items),
            "reason": "reason",
        },
        "verdict": {
            "exit_code": 0,
            "lane": "task",
            "strategy": strategy,
        },
    }


def _write_fire(
    path: pathlib.Path, receipts: list[dict[str, object]]
) -> None:
    """One fire's home — the JSON lines, one per receipt."""
    path.parent.mkdir(parents=True, exist_ok=True)
    body = "".join(
        json.dumps(receipt, sort_keys=True) + "\n"
        for receipt in receipts
    )
    path.write_text(body, encoding="utf-8")


def _homes(
    tmp_path: pathlib.Path,
) -> tuple[pathlib.Path, pathlib.Path, pathlib.Path]:
    """The tmp homes — the canonical, the archive, the band."""
    return (
        tmp_path / "harness-receipts.jsonl",
        tmp_path / "harness-receipts",
        tmp_path / "harness-band.json",
    )


def _fire_a() -> list[dict[str, object]]:
    """Fire A, post-cure — the pick diff at store-one, the items diff
    and the death-class diff at store-two, one fire-A-only key, one
    rework stack at the store-two whole lane."""
    return [
        _receipt(
            "run-a", "band", "store-one", 0, "strategy",
            pick="per-item-split", items=("i1", "i2"),
            strategy="per-item-split",
        ),
        _receipt(
            "run-a", "band", "store-one", 0, "whole",
            row_items=("store one's step",),
        ),
        _receipt(
            "run-a", "band", "store-two", 1, "strategy",
            pick="staging-discipline", items=("i1",),
        ),
        _receipt(
            "run-a", "band", "store-two", 1, "whole",
            attempt=1, death="transport", finish="error", content="",
        ),
        _receipt("run-a", "band", "store-two", 1, "whole", attempt=2),
        _receipt(
            "run-a", "stall", "fr-0001", 2, "strategy",
            pick="class-split", items=("a",), strategy="class-split",
        ),
        _receipt(
            "run-a", "stall", "fr-0002", 3, "strategy",
            pick="per-decision-split", items=("x",),
        ),
    ]


def _fire_b() -> list[dict[str, object]]:
    """Fire B, post-cure — store-one's pick flips (and the gate
    disagrees), store-two's items change, fr-0001 stays identical,
    fr-0002 is missing, fr-0003 is fire-B-only."""
    return [
        _receipt(
            "run-b", "band", "store-one", 0, "strategy",
            pick="class-split", items=("i1", "i2"),
            strategy="per-item-split",
        ),
        _receipt(
            "run-b", "band", "store-one", 0, "whole",
            content="store one's step addressed in full",
            row_items=("store one's step",),
        ),
        _receipt(
            "run-b", "band", "store-two", 1, "strategy",
            pick="staging-discipline", items=("other", "second"),
        ),
        _receipt("run-b", "band", "store-two", 1, "whole"),
        _receipt(
            "run-b", "stall", "fr-0001", 2, "strategy",
            pick="class-split", items=("a",), strategy="class-split",
        ),
        _receipt(
            "run-b", "stall", "fr-0003", 4, "strategy",
            pick="per-item-split", items=("y",),
        ),
    ]


def test_post_cure_crossing(tmp_path: pathlib.Path) -> None:
    """Two post-cure fires — the ordinal-grain join, the three diff
    classes collected, the signal deltas computed, the only-keys
    counted honestly."""
    canonical, archive, band = _homes(tmp_path)
    _write_fire(archive / "run-a.jsonl", _fire_a())
    _write_fire(canonical, _fire_b())
    bands = crosses(canonical, archive, band)
    assert len(bands) == 1
    landed = bands[0]
    assert landed["runs"] == ["run-a", "run-b"]
    assert landed["join_grain"] == "ordinal-grain"
    pairs = landed["pairs"]
    assert pairs["matched"] == 5
    assert pairs["fire_a_only"] == ["stall#fr-0002#3#strategy"]
    assert pairs["fire_b_only"] == ["stall#fr-0003#4#strategy"]
    diffs = {d["key"]: d for d in landed["per_pair_diffs"]}
    assert len(diffs) == 3
    pick_diff = diffs["band#store-one#0#strategy"]
    assert pick_diff["pick_equal"] is False
    assert pick_diff["items_equal"] is True
    items_diff = diffs["band#store-two#1#strategy"]
    assert items_diff["items_equal"] is False
    assert items_diff["items_counts"] == [1, 2]
    death_diff = diffs["band#store-two#1#whole"]
    assert death_diff["classes_equal"] is False
    assert death_diff["counts"] == [2, 1]
    deltas = landed["signal_deltas"]
    assert deltas["per_ask_empty_rate"]["a"] == 1 / 7
    assert deltas["per_ask_empty_rate"]["b"] == 0.0
    assert deltas["per_ask_empty_rate"]["delta"] == -1 / 7
    assert deltas["per_key_any_empty_rate"]["a"] == 1 / 4
    assert deltas["per_key_any_empty_rate"]["delta"] == -1 / 4
    assert deltas["rework"] == {"a": 1, "b": 0, "delta": -1}
    assert deltas["skips"]["a"] == 1.0
    assert deltas["skips"]["b"] == 0.0
    assert deltas["skips"]["delta"] == -1.0
    assert deltas["picks"]["a"] == {
        "per-item-split": 1,
        "staging-discipline": 1,
        "class-split": 1,
        "per-decision-split": 1,
    }
    assert deltas["picks"]["b"] == {
        "class-split": 2,
        "staging-discipline": 1,
        "per-item-split": 1,
    }
    assert deltas["agreement"]["a"] == {
        "agree": 2, "disagree": 0, "denominator": 2,
    }
    assert deltas["agreement"]["b"] == {
        "agree": 1, "disagree": 1, "denominator": 2,
    }
    assert landed["traces"] == [
        {"op": "count", "args": {"of": "matched pairs"}, "result": 5},
        {"op": "count", "args": {"of": "fire_a_only keys"}, "result": 1},
        {"op": "count", "args": {"of": "fire_b_only keys"}, "result": 1},
        {"op": "count", "args": {"of": "per_pair_diffs"}, "result": 3},
    ]


def test_pre_cure_degradation(tmp_path: pathlib.Path) -> None:
    """One fire without ordinals — the join degrades to the label
    grain AND the grain is named in the band (never silent)."""
    canonical, archive, band = _homes(tmp_path)
    pre_cure = [
        _receipt(
            "run-a", "band", "store-one", None, "strategy",
            pick="per-item-split", items=("i1",),
        ),
        _receipt("run-a", "band", "store-one", None, "whole"),
    ]
    _write_fire(archive / "run-a.jsonl", pre_cure)
    _write_fire(canonical, _fire_b()[:1])
    bands = crosses(canonical, archive, band)
    landed = bands[0]
    assert landed["join_grain"] == "label-grain (pre-cure fire)"
    assert landed["pairs"]["matched"] == 1
    assert landed["per_pair_diffs"][0]["key"] == "band#store-one#strategy"


def test_band_shape(tmp_path: pathlib.Path) -> None:
    """The band JSON's shape — the ruled keys whole, landed on disk."""
    canonical, archive, band = _homes(tmp_path)
    _write_fire(archive / "run-a.jsonl", _fire_a())
    _write_fire(canonical, _fire_b())
    crosses(canonical, archive, band)
    landed = json.loads(band.read_text(encoding="utf-8"))
    assert set(landed) == {
        "runs",
        "join_grain",
        "pairs",
        "signal_deltas",
        "per_pair_diffs",
        "traces",
    }
    assert set(landed["pairs"]) == {
        "matched",
        "fire_a_only",
        "fire_b_only",
    }
    assert set(landed["signal_deltas"]) == {
        "per_ask_empty_rate",
        "per_key_any_empty_rate",
        "rework",
        "skips",
        "picks",
        "agreement",
    }


def test_identical_fires_zero_diffs(tmp_path: pathlib.Path) -> None:
    """The same fire on both sides — every pair identical, the diff
    collection empty, the deltas zero (the run id the fires' own
    identity, never a diff axis)."""
    canonical, archive, band = _homes(tmp_path)
    fire_a = _fire_a()
    fire_b = [dict(receipt, run="run-b") for receipt in fire_a]
    _write_fire(archive / "run-a.jsonl", fire_a)
    _write_fire(canonical, fire_b)
    bands = crosses(canonical, archive, band)
    landed = bands[0]
    assert landed["pairs"]["matched"] == 6
    assert landed["per_pair_diffs"] == []
    assert landed["signal_deltas"]["rework"]["delta"] == 0
    assert landed["signal_deltas"]["skips"]["delta"] == 0.0
    assert (
        landed["signal_deltas"]["per_ask_empty_rate"]["delta"] == 0.0
    )


def test_the_own_run_archive_is_declined(tmp_path: pathlib.Path) -> None:
    """The canonical's own-run archive — the same fire's bytes,
    never a second fire: declined beside another fire, and the
    only-archive home refused loudly."""
    canonical, archive, band = _homes(tmp_path)
    own = _fire_a()
    other = [
        _receipt(
            "run-c", "band", "store-one", 0, "strategy",
            pick="class-split", items=("i1", "i2"),
            strategy="class-split",
        )
    ]
    _write_fire(canonical, own)
    _write_fire(archive / "run-a.jsonl", own)
    _write_fire(archive / "run-c.jsonl", other)
    bands = crosses(canonical, archive, band)
    assert len(bands) == 1
    assert bands[0]["runs"] == ["run-c", "run-a"]
    (archive / "run-c.jsonl").unlink()
    try:
        crosses(canonical, archive, band)
    except FileNotFoundError as refused:
        assert "OTHER fire" in str(refused)
    else:
        raise AssertionError("the own-run-only home must refuse")


def test_missing_home_refusal(tmp_path: pathlib.Path) -> None:
    """A missing receipts home refuses loudly — the three-line
    Expected/Found/Next-action form, never a silent empty band."""
    canonical, archive, band = _homes(tmp_path)
    archive.mkdir()
    try:
        crosses(canonical, archive, band)
    except FileNotFoundError as refused:
        message = str(refused)
        assert message.startswith("REFUSED — Expected:")
        assert "Found:" in message
        assert "Next-action:" in message
        assert str(canonical) in message
    else:
        raise AssertionError("the missing canonical must refuse")
    try:
        crosses(canonical, tmp_path / "absent", band)
    except FileNotFoundError as refused:
        assert "archive directory" in str(refused)
    else:
        raise AssertionError("the missing archive must refuse")
