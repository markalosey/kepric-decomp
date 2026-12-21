"""Validates the verb registry's entries at load — the registry lane's
read-only gate.

Purpose:
    Validates the verb registry's entries at load — the data file at
    src/kepric_decomp/harness/verb-registry.json, born empty, the arm
    sets entering only as staged proposal candidates through the
    route's governed ratification lane, the ruling party ratifying
    and the build never self-ratifying — each entry carrying its
    verb, its satellites (the valency), its payload class, and its
    ratification's evidence pointer, unknown fields refusing and
    duplicate verb names refusing (find-before-create), the corpus's
    verbs cited by absolute path never copied, the ratified entries
    alone served as the rendered grammar's sole input.

Refuses when:
    The data file's every breach, each the three-line
    Expected/Found/Next-action form, never a silent null: the
    file's absence; bytes that are not JSON; a top level other than
    exactly {"entries": [...]}; an entry that is not an object; an
    unknown field (the closed schema); a missing field of the five;
    a field of the wrong type; a status outside staged | ratified |
    retired; a duplicate verb name (find-before-create).

Re-run:
    Deterministic given the data file's bytes — the same registry
    validates to the same served entries in file order; the module
    writes nothing (read-only by construction — the mutation is the
    route's ratification lane, the data file the single mutation
    surface).

Touches:
    src/kepric_decomp/harness/validates.py alone; reads the data
    file at REGISTRY_PATH (or the path given), writes nothing.

Provenance:
    jikko (execute), packet build/b1, effort qwen-grammar-eval,
    2026-12-20 — the build increment b1-registry (the gate
    check-registry-schema's lane); the composition the convenor's
    (the registry born empty — the build stages nothing, the arm
    sets enter through the governed lane alone).
"""

import json
import pathlib
from dataclasses import dataclass
from typing import Any, cast

REGISTRY_PATH = pathlib.Path(__file__).parent / "verb-registry.json"

ENTRY_FIELDS = ("verb", "satellites", "payload_class", "status", "evidence")
STATUSES = ("staged", "ratified", "retired")


@dataclass(frozen=True)
class Entry:
    """Entry carries one registry row — the verb, its satellites (the
    valency), its payload class, its status (one of staged | ratified |
    retired), and its ratification's evidence pointer."""

    verb: str
    satellites: list[str]
    payload_class: str
    status: str
    evidence: str


def _refusal(expected: str, found: str, next_action: str) -> ValueError:
    """Purpose:
        One refusal's envelope built — Expected, Found, Next-action,
        the three lines (the doctrine shape, never a silent null);
        the caller raises it.
    Refuses when:
        Nothing — the builder; the raise at the caller is the
        refusal.
    Re-run:
        Deterministic — the same three inputs build the same message
        bytes.
    Touches:
        Nothing — a pure builder.
    Provenance:
        jikko (execute), packet build/b1, effort qwen-grammar-eval,
        2026-12-20 — the loads.py refusal precedent's shape, one
        builder for the schema's refusal classes.
    """
    return ValueError(
        f"REFUSED — Expected: {expected}\n"
        f"Found: {found}\n"
        f"Next-action: {next_action}"
    )


def _entry_of(index: int, record: object, seen: set[str]) -> Entry:
    """Purpose:
        One registry row validated — the record an object, the five
        fields present, no unknown field, every field typed (the
        verb / payload_class / status / evidence str, the
        satellites a list of str), the status one of the three, the
        verb unseen (find-before-create) — the Entry built in file
        order.
    Refuses when:
        Every breach of the row's schema — a non-object record, an
        unknown field, a missing field, a wrong type, a bad status,
        a duplicate verb — each the three-line form naming the
        entry's index.
    Re-run:
        Deterministic given the record's bytes and the seen set's
        state — the same row validates to the same Entry; the seen
        set grown by the verb (the find-before-create state).
    Touches:
        The record and the seen set (the verb added); never a write.
    Provenance:
        jikko (execute), packet build/b1, effort
        qwen-grammar-eval, 2026-12-20 — the loads.py _x_of
        precedent's shape, one row's schema check.
    """
    if not isinstance(record, dict):
        raise _refusal(
            f"entry {index} an object carrying the five fields "
            f"{ENTRY_FIELDS}",
            f"{type(record).__name__}",
            "every registry row is an object — the ratification lane "
            "writes whole entries",
        )
    record = cast(dict[str, Any], record)
    unknown = set(record) - set(ENTRY_FIELDS)
    if unknown:
        raise _refusal(
            f"entry {index} carrying exactly the five fields "
            f"{ENTRY_FIELDS}",
            f"the unknown field(s) {sorted(unknown)}",
            "the schema is closed — a new field is a ruling, never "
            "a convenience (reconcile the write at the ratification "
            "lane)",
        )
    missing = set(ENTRY_FIELDS) - set(record)
    if missing:
        raise _refusal(
            f"entry {index} carrying the five fields {ENTRY_FIELDS} "
            "present",
            f"missing {sorted(missing)}",
            "the ratification lane writes whole entries — complete "
            "the row before the load",
        )
    verb = record["verb"]
    if not isinstance(verb, str):
        raise _refusal(
            f"entry {index}'s verb a str",
            f"{json.dumps(verb)}",
            "the registry's verbs are names — the ratification "
            "lane's words",
        )
    satellites: list[Any] | None = record.get("satellites")
    if not isinstance(satellites, list) or not all(
        isinstance(satellite, str) for satellite in satellites
    ):
        raise _refusal(
            f"entry {index}'s satellites a list of str (the valency)",
            f"{json.dumps(satellites)}",
            "the valency is the verb's satellite names — strings "
            "alone",
        )
    payload_class = record["payload_class"]
    if not isinstance(payload_class, str):
        raise _refusal(
            f"entry {index}'s payload_class a str",
            f"{json.dumps(payload_class)}",
            "the payload class names the verb's payload shape — "
            "the ratification lane's words",
        )
    status = record["status"]
    if not isinstance(status, str) or status not in STATUSES:
        raise _refusal(
            f"entry {index}'s status one of {' | '.join(STATUSES)}",
            f"{json.dumps(status)}",
            "the three-state lifecycle is fixed — the ratification "
            "lane's words",
        )
    evidence = record["evidence"]
    if not isinstance(evidence, str):
        raise _refusal(
            f"entry {index}'s evidence a str",
            f"{json.dumps(evidence)}",
            "the evidence pointer cites the ratification's record — "
            "a string",
        )
    if verb in seen:
        raise _refusal(
            f"the verb {verb!r} once (find-before-create)",
            f"{verb!r} again at entry {index}",
            "find-before-create — amend or retire the existing "
            "entry through the ratification lane, never a second "
            "create",
        )
    seen.add(verb)
    return Entry(
        verb=verb,
        satellites=list(satellites),
        payload_class=payload_class,
        status=status,
        evidence=evidence,
    )


def _checked(path: pathlib.Path) -> tuple[Entry, ...]:
    """Purpose:
        The schema check whole — the data file read, the JSON
        parsed, the top level exactly {"entries": [...]}, every
        entry validated through _entry_of (the five fields, the
        unknown fields, the types, the status, the duplicate
        verbs — find-before-create); every validated entry
        returned in file order, all statuses carried (the public
        lane serves the ratified alone).
    Refuses when:
        The file is absent (FileNotFoundError, the three-line
        form); the bytes are not JSON; the top level is not
        exactly {"entries": [...]}; an entry breaches the row
        schema (the per-entry refusals) — every refusal the
        three-line Expected/Found/Next-action form, never a
        silent null.
    Re-run:
        Deterministic given the file's bytes — the same registry
        checks to the same entries in the same order; writes
        nothing.
    Touches:
        The data file at the path given, read alone; never a
        write.
    Provenance:
        jikko (execute), packet build/b1, effort
        qwen-grammar-eval, 2026-12-20 — the schema check split
        from the public lane so main's read counts by status (the
        ratified filter the public lane's alone).
    """
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError as absent:
        raise FileNotFoundError(
            f"REFUSED — Expected: the registry data file at {path}\n"
            "Found: absent\n"
            "Next-action: the data file is the route's single "
            "mutation surface — the ratification lane writes it "
            "(this module never writes a byte)"
        ) from absent
    try:
        raw = json.loads(text)
    except ValueError as unparsed:
        raise _refusal(
            "the registry's bytes as JSON",
            f"the parse failed — {unparsed}",
            "the data file is the ratification lane's — reconcile "
            "the write before the load",
        ) from unparsed
    if not isinstance(raw, dict):
        raise _refusal(
            'the top level exactly {"entries": [...]}',
            f"{type(raw).__name__} at the top level",
            "the registry's shape is fixed — the entries list "
            "under the one key, an object at the top",
        )
    raw = cast(dict[str, Any], raw)
    keys = set(raw)
    if keys != {"entries"}:
        raise _refusal(
            'the top level exactly {"entries": [...]}',
            f"the keys {sorted(keys)}",
            "the registry's shape is fixed — the entries list "
            "under the one key, nothing else at the top level",
        )
    records: list[Any] | None = raw.get("entries")
    if not isinstance(records, list):
        raise _refusal(
            'the top level exactly {"entries": [...]}',
            f"the entries value a {type(records).__name__}, never "
            "a list",
            "the registry's shape is fixed — the entries list "
            "under the one key",
        )
    checked: list[Entry] = []
    seen: set[str] = set()
    for index, record in enumerate(records):
        checked.append(_entry_of(index, record, seen))
    return tuple(checked)


def validates(path: pathlib.Path = REGISTRY_PATH) -> tuple[Entry, ...]:
    """Purpose:
        The public lane — the data file's schema checked whole
        (every violation refusing loudly in the three-line form),
        THE RATIFIED ENTRIES ALONE served: the rendered grammar's
        sole input (staged and retired rows are valid data,
        never served).
    Refuses when:
        The data file's every breach — the schema check's own
        refusals (the absence, the malformed JSON, the wrong
        top-level shape, the unknown field, the missing field,
        the wrong type, the bad status, the duplicate verb —
        find-before-create), each the three-line
        Expected/Found/Next-action form, never a silent null.
    Re-run:
        Deterministic given the data file's bytes — the same
        registry serves the same ratified entries in file order;
        writes nothing (read-only by construction).
    Touches:
        The data file at the path given (the default
        REGISTRY_PATH), read alone; never a write.
    Provenance:
        jikko (execute), packet build/b1, effort
        qwen-grammar-eval, 2026-12-20 — the dispatch's public
        surface (the renderer's input lane — the ratified
        alone).
    """
    checked = _checked(path)
    return tuple(
        entry for entry in checked if entry.status == "ratified"
    )


def main() -> int:
    """Purpose:
        The schema check's read printed — the entry count by
        status (staged / ratified / retired), each verb with its
        evidence pointer in file order (the status labeled);
        refusals printed never traced (the three-line form, exit
        1), the read exit 0.
    Refuses when:
        Nothing here refuses — the schema check's refusals are
        caught and printed (the exit code the refusal's price),
        never a traceback.
    Re-run:
        Deterministic given the data file's bytes — the same
        registry prints the same read; writes nothing (stdout
        alone).
    Touches:
        stdout alone at the read; the data file at REGISTRY_PATH,
        read alone.
    Provenance:
        jikko (execute), packet build/b1, effort
        qwen-grammar-eval, 2026-12-20 — the entry idiom (the
        probe.py / fires.py precedent): raise
        SystemExit(main()).
    """
    try:
        checked = _checked(REGISTRY_PATH)
    except (OSError, ValueError) as refused:
        print(refused)
        return 1
    counts = {status: 0 for status in STATUSES}
    for entry in checked:
        counts[entry.status] += 1
    print(
        f"registry: {len(checked)} entries — "
        + ", ".join(f"{status} {counts[status]}" for status in STATUSES)
    )
    for entry in checked:
        print(f"{entry.status}: {entry.verb} — {entry.evidence}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
