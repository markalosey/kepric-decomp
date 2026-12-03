"""Measure the work items a dispatch text bundles — the grammar.

Purpose:
    Measure the list dialects a text carries, counting ITEMS never
    prose shards: numbered lines and PATCH N — / TASK-N / LEG N —
    headers counted cuelessly; inline (1)(2)(3) markers and
    apply-all-N declarations counted only under the dispatch cues.
    No synthetic floors — the apply-all declaration floors the
    count at its named N (a measured declaration, never a padded
    statement); prose with no list dialect grounds to the empty
    inventory (semicolon clauses are prose, never shards).

Refuses when:
    Nothing — a pure measurer; the empty inventory is a measurement,
    never an error.

Re-run:
    Deterministic: the same text and config produce the same
    inventory every time — no clock, no randomness, no environment
    read.

Touches:
    src/kepric_decomp/measure.py alone.

Provenance:
    jikko (execute), packet engine/build, 2026-12-02 — the dialect
    set per Q-release-grammar's ruling (the contract whole, no
    synthetic floors), the header dialects the census's measured
    misses included.
    jikko (execute), packet public/walk-fix, 2026-12-02 — the
    citation arm omitted when the declaration names no items
    (amendment 76's sitting 1: the dangling-colon edge the blind
    walk caught at ASK 4f, dist/walk-log.txt).
"""

import re
from dataclasses import dataclass

from .configure import DecompConfig

_NUMBERED = re.compile(r"^\s*\d+[.)]\s+(.+?)\s*$", re.MULTILINE)
_HEADERS = re.compile(
    r"^(?:PATCH \d+|TASK-\d+[a-z]?|LEG \d+)\s*[—–-]\s*(.*)$",
    re.MULTILINE,
)
_INLINE = re.compile(r"\((\d+)\)\s*(.+?)\s*(?=\(\d+\)|$)", re.MULTILINE)
_APPLY_ALL = re.compile(r"apply all (\w+) items", re.IGNORECASE)
_STARTING_WITH = re.compile(r"starting with (.+)", re.IGNORECASE)

_WORD_NUMBERS = {
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "eleven": 11,
    "twelve": 12,
    "thirteen": 13,
    "fourteen": 14,
    "fifteen": 15,
    "sixteen": 16,
    "seventeen": 17,
    "eighteen": 18,
    "nineteen": 19,
    "twenty": 20,
}


@dataclass(frozen=True)
class Inventory:
    """Inventory carries a measurement — the count and its dialects."""

    count: int
    dialects: tuple[tuple[str, tuple[str, ...]], ...]

    def render(self) -> str:
        """Render the inventory as the found line — the count, the
        dialects that produced it, the true items cited verbatim and
        "; "-joined; the citation arm omitted when no items are
        named (a declaration that names none cites nothing — no
        dangling colon); the empty inventory names no dialects."""
        if not self.dialects:
            return "0 work items counted (no list dialects counted)"
        names = " and ".join(name for name, _ in self.dialects)
        items = "; ".join(
            item for _, parts in self.dialects for item in parts
        )
        if not items:
            return f"{self.count} work items counted from {names}"
        return f"{self.count} work items counted from {names}: {items}"


def _convert_word(token: str) -> int:
    """Convert a word or digit token to its count, zero when unknown."""
    lowered = token.lower()
    if lowered in _WORD_NUMBERS:
        return _WORD_NUMBERS[lowered]
    if lowered.isdigit():
        return int(lowered)
    return 0


def _collect_named_items(text: str) -> tuple[str, ...]:
    """Collect the named items that follow the declaration's lead-in,
    comma-separated, the connectives and terminal punctuation
    stripped — the declaration's own names, never padded shards."""
    match = _STARTING_WITH.search(text)
    if match is None:
        return ()
    named: list[str] = []
    for part in match.group(1).split(","):
        item = part.strip()
        if item.startswith("and "):
            item = item[4:]
        item = item.rstrip(".").strip()
        if item:
            named.append(item)
    return tuple(named)


def measure(text: str, config: DecompConfig) -> Inventory:
    """Measure the text's work items — the dialects recognized as
    lists, the cue-gated pair counted only under the dispatch cues,
    the apply-all declaration flooring the count at its named N."""
    dialects: list[tuple[str, tuple[str, ...]]] = []
    total = 0

    numbered = tuple(match.group(1) for match in _NUMBERED.finditer(text))
    if numbered:
        dialects.append(("numbered lines", numbered))
        total += len(numbered)

    headers = tuple(
        (match.group(1).strip() or match.group(0).strip())
        for match in _HEADERS.finditer(text)
    )
    if headers:
        dialects.append(("patch/task/leg headers", headers))
        total += len(headers)

    floor = 0
    if config.dispatch_cues:
        inline = tuple(match.group(2) for match in _INLINE.finditer(text))
        if inline:
            dialects.append(("inline markers", inline))
            total += len(inline)
        for match in _APPLY_ALL.finditer(text):
            floor = max(floor, _convert_word(match.group(1)))

    if floor > 0:
        named: tuple[str, ...] = (
            _collect_named_items(text) if not dialects else ()
        )
        dialects.append(("the apply-all declaration", named))
    if floor > total:
        total = floor
    return Inventory(count=total, dialects=tuple(dialects))
