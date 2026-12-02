"""Check the store — the store-aware sizing, the record never written.

Purpose:
    Check a dispatch task against the effort record: check_effort(
    store, task, config, **overrides) accepts the store in one of
    three forms (the effort directory carrying .junro/, the .junro/
    directory itself, the junro.json file), reads the record to
    carry the route's increments as proposals (compose/<id>, in
    structure order), and returns the density verdict plus the
    proposals. The check never writes the store — read-only by
    construction.

Refuses when:
    The store is in any other form — exit 1 doctrine-shaped, the
    wrong form named in path-free literals. An accepted form whose
    record cannot be read refuses exit 2 — the operational fail-open
    lane (the sizer breaking never blocks the packet plane).

Re-run:
    Deterministic and byte-neutral: the same store, task, and config
    produce the same verdict and leave the store's bytes untouched.

Touches:
    src/kepric_decomp/check.py alone; the verdict imported from
    judge, the config from configure.

Provenance:
    jikko (execute), packet engine/build, 2026-12-02 — the three
    accept branches per the engine contract; the check-never-writer
    law byte-proven at the battery.
"""

import json
import pathlib
from typing import Any

from .configure import DecompConfig
from .judge import resolve, run_decomp

_EXPECTED_STORE_FORMS = (
    "a store in one of the three accepted forms: the effort directory, "
    "its .junro/ directory, or the junro.json file"
)
_NEXT_ACTION_STORE_FORMS = (
    "pass the effort directory, its .junro/ directory, or the junro.json "
    "file as the store"
)
_EXPECTED_READABLE = "a readable effort record (junro.json)"
_FOUND_UNREADABLE = "the effort record could not be read"
_NEXT_ACTION_REPAIR = (
    "repair the effort record or pass a store in one of the three "
    "accepted forms"
)


def _build_refusal(
    resolved: DecompConfig,
    expected: str,
    found: str,
    next_action: str,
    exit_code: int,
) -> dict[str, object]:
    """Build the refusal verdict — doctrine-shaped, the resolved
    lane carried, ok False."""
    return {
        "expected": expected,
        "found": found,
        "next_action": next_action,
        "exit_code": exit_code,
        "ok": False,
        "lane": resolved.lane,
    }


def _collect_proposals(record: dict[str, Any]) -> list[str]:
    """Collect the route's increments as compose/<id> pointers, in
    structure order — a malformed member stops the collection at
    what was read, never a crash."""
    proposals: list[str] = []
    try:
        for stage in record.get("structure", []):
            for increment in stage.get("increments", []):
                increment_id = increment.get("id")
                if isinstance(increment_id, str) and increment_id:
                    proposals.append("compose/" + increment_id)
    except (AttributeError, TypeError):
        return proposals
    return proposals


def check_effort(
    store: str | pathlib.Path,
    task: str,
    config: DecompConfig | None = None,
    **overrides: object,
) -> dict[str, object]:
    """Check the task at the store — the density verdict plus the
    route's proposals; the store's three accept forms resolved,
    every other form refused doctrine-shaped, the record never
    written."""
    resolved = resolve(config, overrides)
    path = pathlib.Path(store)

    heart: pathlib.Path
    if not path.exists():
        return _build_refusal(
            resolved,
            _EXPECTED_STORE_FORMS,
            "a path that does not exist",
            _NEXT_ACTION_STORE_FORMS,
            1,
        )
    if path.is_file():
        if path.name == "junro.json":
            heart = path.parent
        else:
            return _build_refusal(
                resolved,
                _EXPECTED_STORE_FORMS,
                "a file that is not junro.json",
                _NEXT_ACTION_STORE_FORMS,
                1,
            )
    elif path.is_dir():
        if path.name == ".junro":
            heart = path
        elif (path / ".junro").is_dir():
            heart = path / ".junro"
        else:
            return _build_refusal(
                resolved,
                _EXPECTED_STORE_FORMS,
                "a directory with no .junro/ effort record",
                _NEXT_ACTION_STORE_FORMS,
                1,
            )
    else:
        return _build_refusal(
            resolved,
            _EXPECTED_STORE_FORMS,
            "a path that is neither a file nor a directory",
            _NEXT_ACTION_STORE_FORMS,
            1,
        )

    try:
        record: Any = json.loads((heart / "junro.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return _build_refusal(
            resolved,
            _EXPECTED_READABLE,
            _FOUND_UNREADABLE,
            _NEXT_ACTION_REPAIR,
            2,
        )
    if not hasattr(record, "get"):
        return _build_refusal(
            resolved,
            _EXPECTED_READABLE,
            _FOUND_UNREADABLE,
            _NEXT_ACTION_REPAIR,
            2,
        )
    verdict = run_decomp(task, resolved)
    verdict["proposals"] = _collect_proposals(record)
    return verdict
