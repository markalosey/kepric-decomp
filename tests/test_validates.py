"""The registry validation fixtures — offline, tmp files beside the
born-empty read.

Purpose:
    Pin validates' contract at both reads: the born-empty registry
    (validates() serves nothing, main exits 0 with the zero read)
    and the multi-entry tmp fixture (ratified + staged + retired —
    the ratified alone served); the five refusal classes (an
    unknown field, a duplicate verb, a missing field, a bad
    status, a wrong top-level shape) each the three-line
    Expected/Found/Next-action form; main's printed read (the
    count by status, each verb + its evidence pointer, the
    refusal printed never traced).

Refuses when:
    Nothing — a fixture file; the module's own refusals are the
    pinned content (each raised, each asserted three-line).

Re-run:
    pytest tests/test_validates.py — deterministic, offline, no
    live asks (the build touches no serve); every multi-entry and
    refusal fixture a tmp file, NEVER the real data file (the
    born-empty read alone touches the tree's real registry,
    read-only).

Touches:
    tests/test_validates.py alone; reads the tree's real data
    file at the born-empty read alone (read-only), writes
    nothing.

Provenance:
    jikko (execute), packet build/b1, effort qwen-grammar-eval,
    2026-12-20 — the dispatch's ruled fixture set, authored with
    the module in one patch (green on landing, never RED); the
    test_golden_battery.py precedent's shape.
"""

import json
import pathlib

import pytest

from kepric_decomp.harness import validates as validates_module
from kepric_decomp.harness.validates import (
    REGISTRY_PATH,
    STATUSES,
    Entry,
    main,
    validates,
)

RATIFIED: dict[str, object] = {
    "verb": "inspect",
    "satellites": ["subject"],
    "payload_class": "single-path",
    "status": "ratified",
    "evidence": "/store/evidence/arm-b/inspect.md",
}

STAGED: dict[str, object] = {
    "verb": "weigh",
    "satellites": ["subject", "criterion"],
    "payload_class": "text-list",
    "status": "staged",
    "evidence": "/store/evidence/arm-c/weigh.md",
}

RETIRED: dict[str, object] = {
    "verb": "archive",
    "satellites": [],
    "payload_class": "free-text",
    "status": "retired",
    "evidence": "/store/evidence/arm-d/archive.md",
}


def _registry_at(tmp_path: pathlib.Path, body: object) -> pathlib.Path:
    """One tmp registry file — the body written, the path returned
    (NEVER the real data file)."""
    path = tmp_path / "verb-registry.json"
    path.write_text(json.dumps(body), encoding="utf-8")
    return path


# --- the live registry: the tree's real data file, the read alone ---


def test_real_registry_serves_the_ratified_and_main_reads(
    capsys: pytest.CaptureFixture[str],
) -> None:
    body = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    expected = tuple(
        Entry(
            verb=row["verb"],
            satellites=list(row["satellites"]),
            payload_class=row["payload_class"],
            status=row["status"],
            evidence=row["evidence"],
        )
        for row in body["entries"]
        if row["status"] == "ratified"
    )
    assert validates() == expected
    assert main() == 0
    counts = {status: 0 for status in STATUSES}
    for row in body["entries"]:
        counts[row["status"]] += 1
    assert capsys.readouterr().out.splitlines()[0] == (
        f"registry: {len(body['entries'])} entries — "
        + ", ".join(f"{status} {counts[status]}" for status in STATUSES)
    )


# --- the multi-entry fixture: the ratified alone served ---


def test_multi_entry_fixture_serves_the_ratified_alone(
    tmp_path: pathlib.Path,
) -> None:
    path = _registry_at(tmp_path, {"entries": [RATIFIED, STAGED, RETIRED]})
    served = validates(path)
    assert served == (
        Entry(
            verb="inspect",
            satellites=["subject"],
            payload_class="single-path",
            status="ratified",
            evidence="/store/evidence/arm-b/inspect.md",
        ),
    )


# --- the refusals: each the three-line Expected/Found/Next-action form ---


def test_unknown_field_refuses_three_line(tmp_path: pathlib.Path) -> None:
    path = _registry_at(
        tmp_path, {"entries": [dict(RATIFIED, aliases=["subject"])]}
    )
    with pytest.raises(ValueError) as refused:
        validates(path)
    lines = str(refused.value).splitlines()
    assert len(lines) == 3
    assert lines[0].startswith("REFUSED — Expected: entry 0 ")
    assert lines[1] == "Found: the unknown field(s) ['aliases']"
    assert lines[2].startswith("Next-action: ")


def test_duplicate_verb_refuses_find_before_create(
    tmp_path: pathlib.Path,
) -> None:
    path = _registry_at(
        tmp_path, {"entries": [RATIFIED, dict(RATIFIED, status="staged")]}
    )
    with pytest.raises(ValueError) as refused:
        validates(path)
    lines = str(refused.value).splitlines()
    assert len(lines) == 3
    assert lines[0] == (
        "REFUSED — Expected: the verb 'inspect' once "
        "(find-before-create)"
    )
    assert lines[1] == "Found: 'inspect' again at entry 1"
    assert lines[2].startswith("Next-action: ")


def test_missing_field_refuses_three_line(tmp_path: pathlib.Path) -> None:
    row = {
        key: value for key, value in RATIFIED.items() if key != "evidence"
    }
    path = _registry_at(tmp_path, {"entries": [row]})
    with pytest.raises(ValueError) as refused:
        validates(path)
    lines = str(refused.value).splitlines()
    assert len(lines) == 3
    assert lines[0].startswith("REFUSED — Expected: entry 0 ")
    assert lines[1] == "Found: missing ['evidence']"
    assert lines[2].startswith("Next-action: ")


def test_bad_status_refuses_three_line(tmp_path: pathlib.Path) -> None:
    path = _registry_at(
        tmp_path, {"entries": [dict(RATIFIED, status="banned")]}
    )
    with pytest.raises(ValueError) as refused:
        validates(path)
    lines = str(refused.value).splitlines()
    assert len(lines) == 3
    assert lines[0] == (
        "REFUSED — Expected: entry 0's status one of "
        "staged | ratified | retired"
    )
    assert lines[1] == 'Found: "banned"'
    assert lines[2].startswith("Next-action: ")


def test_wrong_top_level_shape_refuses_three_line(
    tmp_path: pathlib.Path,
) -> None:
    path = _registry_at(tmp_path, {"verbs": []})
    with pytest.raises(ValueError) as refused:
        validates(path)
    lines = str(refused.value).splitlines()
    assert len(lines) == 3
    assert lines[0] == (
        'REFUSED — Expected: the top level exactly {"entries": [...]}'
    )
    assert lines[1] == "Found: the keys ['verbs']"
    assert lines[2].startswith("Next-action: ")


# --- main's printed read: the count by status, each verb + its evidence ---


def test_main_prints_the_read_and_prices_the_refusal(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    path = _registry_at(tmp_path, {"entries": [RATIFIED, STAGED, RETIRED]})
    monkeypatch.setattr(validates_module, "REGISTRY_PATH", path)
    assert main() == 0
    assert capsys.readouterr().out == (
        "registry: 3 entries — staged 1, ratified 1, retired 1\n"
        "ratified: inspect — /store/evidence/arm-b/inspect.md\n"
        "staged: weigh — /store/evidence/arm-c/weigh.md\n"
        "retired: archive — /store/evidence/arm-d/archive.md\n"
    )
    monkeypatch.setattr(
        validates_module, "REGISTRY_PATH", tmp_path / "absent.json"
    )
    assert main() == 1
    refusal = capsys.readouterr().out
    lines = refusal.splitlines()
    assert len(lines) == 3
    assert lines[0].startswith(
        "REFUSED — Expected: the registry data file at "
    )
    assert lines[1] == "Found: absent"
    assert lines[2].startswith("Next-action: ")
