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
    Under the cues, the unresolved choice counts: an either-or
    cluster with its partner in the same sentence, one decision
    item per cluster, the five measured exclusions honored; the
    resolution rule demotes forks resolved in text and the render
    names the offload phrases as the unresolved witnesses.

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
    shinko (convenor), the signal-arc release, 2026-12-11 — the
    choice dialects per the four rulings of 2026-12-11: the
    unresolved-choice cluster (either opens, one item per cluster,
    the five measured exclusions), the two state lexicons, the
    resolution rule, and the render's singular + offload note.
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
_EITHER = re.compile(r"\beither\b", re.IGNORECASE)
_OR_PARTNER = re.compile(r"\bor\b", re.IGNORECASE)
_CHOICE_STOP = re.compile(r"[.;:(!?\n]")
_SENTENCE_END = re.compile(r"[.!?](?:\s|$)|\n")

_OFFLOAD_PHRASES = (
    "your design choice",
    "the choice is yours",
)

_RESOLUTION_MARKERS = (
    ("banked with defaults", "banked with defaults"),
    ("DEFAULT:", "DEFAULT"),
    ("your call, both lawful", "your call, both lawful"),
    ("NO decisions are yours", "NO decisions are yours"),
    ("you decide nothing", "you decide nothing"),
    ("never decided at your seat", "never decided at your seat"),
    ("whichever", "whichever"),
)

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
    """Inventory carries a measurement — the count, its dialects,
    the cueless counted core, and the choice state the resolution
    rule determined."""

    count: int
    dialects: tuple[tuple[str, tuple[str, ...]], ...]
    offload: tuple[str, ...] = ()
    resolved: str | None = None
    offloaded_forks: int = 0
    resolved_forks: int = 0
    counted_items: int = 0

    def render(self) -> str:
        """Render the inventory as the found line — the count, the
        dialects that produced it, the true items cited verbatim and
        "; "-joined; the singular at one; the demoted choice named
        as resolved in text; the offload phrases named as the
        unresolved state's witnesses; the empty inventory names no
        dialects."""
        if not self.dialects:
            if self.resolved is not None:
                return (
                    "0 work items counted (the choice resolved in "
                    f"text: {self.resolved})"
                )
            return "0 work items counted (no list dialects counted)"
        unit = "work item" if self.count == 1 else "work items"
        names = " and ".join(name for name, _ in self.dialects)
        items = "; ".join(
            item for _, parts in self.dialects for item in parts
        )
        if not items:
            base = f"{self.count} {unit} counted from {names}"
        else:
            base = f"{self.count} {unit} counted from {names}: {items}"
        for phrase in self.offload:
            base += (
                f'; the offload phrase "{phrase}" names the state '
                "unresolved"
            )
        if self.resolved is not None:
            base += f"; the choice resolved in text: {self.resolved}"
        return base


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


def _valid_or(text: str, start: int, end: int) -> bool:
    """True when the or token is a live fork token — never the
    hyphenated binaries (fetch-or-file) and never the slash-adjacent
    token lists (the census's measured exclusion classes)."""
    head = text[:start].rstrip()
    tail = text[end:].lstrip()
    before = text[start - 1] if start else ""
    after = text[end] if end < len(text) else ""
    if head.endswith("/") or tail.startswith("/"):
        return False
    return before != "-" and after != "-"


def _has_partner(cluster: str) -> bool:
    """True when the cluster carries a live or-partner."""
    return any(
        _valid_or(cluster, match.start(), match.end())
        for match in _OR_PARTNER.finditer(cluster)
    )


def _sentence_of(text: str, start: int) -> str:
    """The sentence from the anchor to its terminal — the state
    determination's scope."""
    stop = _SENTENCE_END.search(text, start + 1)
    return text[start : stop.start() if stop is not None else len(text)]


def _sentence_start(text: str, position: int) -> int:
    """The sentence's first character at or before position."""
    index = position
    while index > 0 and text[index - 1] not in ".!?\n":
        index -= 1
    return index


def _state_of(sentence: str) -> tuple[str, str]:
    """Determine the fork's state within its sentence — the offload
    phrase marks unresolved, the resolution marker marks resolved,
    no marker prices the fork (never a fire)."""
    for phrase in _OFFLOAD_PHRASES:
        if phrase in sentence:
            return phrase, ""
    for marker, name in _RESOLUTION_MARKERS:
        if marker in sentence:
            return "", name
    return "", ""


def _find_forks(
    text: str, claimed: tuple[tuple[int, int], ...]
) -> tuple[tuple[bool, str, str, str], ...]:
    """Find the forks — the either-anchored clusters (choice items
    when unresolved, one item per cluster) and the bare-or joins
    (witnesses for the state determination, never items); the
    claimed spans excluded; each fork carries (is_item, cluster,
    offload_phrase, resolution_name)."""
    forks: list[tuple[bool, str, str, str]] = []
    for anchor in _EITHER.finditer(text):
        start = anchor.start()
        if any(a <= start < b for a, b in claimed):
            continue
        stop = _CHOICE_STOP.search(text, start + 1)
        end = stop.start() if stop is not None else len(text)
        cluster = text[start:end].rstrip(".;:!?").strip()
        if not _has_partner(cluster):
            continue
        sentence = _sentence_of(text, start)
        offload, resolution = _state_of(sentence)
        forks.append((not resolution, cluster, offload, resolution))
    for match in _OR_PARTNER.finditer(text):
        start = match.start()
        if any(a <= start < b for a, b in claimed):
            continue
        if not _valid_or(text, match.start(), match.end()):
            continue
        sent_start = _sentence_start(text, start)
        sentence = _sentence_of(text, sent_start)
        if _EITHER.search(sentence):
            continue
        offload, resolution = _state_of(sentence)
        forks.append((False, sentence.strip(), offload, resolution))
    return tuple(forks)


def measure(text: str, config: DecompConfig) -> Inventory:
    """Measure the text's work items — the dialects recognized as
    lists, the cue-gated pair counted only under the dispatch cues,
    the apply-all declaration flooring the count at its named N,
    the cueless numbered/header core carried as the counted_items
    int; the unresolved choices counted under the cues, the
    resolution rule demoting the resolved forks and naming the
    offloads."""
    dialects: list[tuple[str, tuple[str, ...]]] = []
    total = 0
    claimed: list[tuple[int, int]] = []

    numbered_matches = tuple(_NUMBERED.finditer(text))
    claimed.extend(match.span() for match in numbered_matches)
    numbered = tuple(match.group(1) for match in numbered_matches)
    if numbered:
        dialects.append(("numbered lines", numbered))
        total += len(numbered)

    header_matches = tuple(_HEADERS.finditer(text))
    claimed.extend(match.span() for match in header_matches)
    headers = tuple(
        (match.group(1).strip() or match.group(0).strip())
        for match in header_matches
    )
    if headers:
        dialects.append(("patch/task/leg headers", headers))
        total += len(headers)

    counted_items = len(numbered) + len(headers)
    floor = 0
    forks = _find_forks(text, tuple(claimed))
    offloaded_forks = sum(1 for fork in forks if fork[2])
    resolved_forks = sum(1 for fork in forks if fork[3])
    offload: tuple[str, ...] = ()
    if config.dispatch_cues:
        offload = tuple(fork[2] for fork in forks if fork[2])
        inline_matches = tuple(_INLINE.finditer(text))
        claimed.extend(match.span() for match in inline_matches)
        inline = tuple(match.group(2) for match in inline_matches)
        if inline:
            dialects.append(("inline markers", inline))
            total += len(inline)
        for match in _APPLY_ALL.finditer(text):
            floor = max(floor, _convert_word(match.group(1)))
        choices = tuple(fork[1] for fork in forks if fork[0])
        if choices:
            dialects.append(("the unresolved choice", choices))
            total += len(choices)

    if floor > 0:
        named: tuple[str, ...] = (
            _collect_named_items(text) if not dialects else ()
        )
        dialects.append(("the apply-all declaration", named))
    if floor > total:
        total = floor
    resolutions = [fork[3] for fork in forks if fork[3]]
    resolved = resolutions[0] if resolutions else None
    return Inventory(
        count=total,
        dialects=tuple(dialects),
        offload=offload,
        resolved=resolved,
        offloaded_forks=offloaded_forks,
        resolved_forks=resolved_forks,
        counted_items=counted_items,
    )
