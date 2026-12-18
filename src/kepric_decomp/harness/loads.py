"""Loads the battery's rows at the corpus home, the raw-file lane.

Purpose:
    Compose the harness's corpus at load time, never the projection
    (FR-MEM-0044: the null-era store's texts live in the raw file):
    the band's dispatch texts at the nine named stores (task and
    prompt fields, file order); the bundle family's ten and the
    stall family's twenty-nine ledger records (the two ledgers read
    direct, the handles joined within their ledger-of-record — the
    collision map); the healthy map's nineteen specimen rows (the
    first dispatch text per store, the append-stable rule). Every
    row carries the gate's live verdict — computed at load, never
    a frozen table.

Refuses when:
    A named store's heart is absent at every corpus root (the walk
    precedent: loud, never a silent skip); a roster handle is absent
    at its ledger-of-record (the fixed roster's miss is a
    corpus/ledger mismatch, named); a ledger record lacks its four
    verbatim fields (the KeyError is the loud form).

Re-run:
    Deterministic given the corpus bytes: the same stores and
    ledgers produce the same rows in the same order — the band's
    texts grow with the corpus (append-only), the rosters fixed.

Touches:
    src/kepric_decomp/harness/loads.py alone; reads the family's
    trees (the stores' packets.jsonl, the two friction ledgers),
    writes nothing.

Provenance:
    jikko (execute), packet harness/loads, effort
    kepric-decomp-strategies, 2026-12-18 — the one-item law's fifth
    sized ask (amendment 64); the composition the convenor's (the
    census's rosters; the stall 29 recovered from the mine's 33
    minus its own four label-named non-members — 0173 the
    counter-datum, 0607 the control, 0608/0609 the corruption
    pair, the roster-read's reconciliation; Q-harness-ruling's
    shape).
    The schema cure (2026-12-18, FR-MEM-0049): the two ledgers'
    true schema honored — the surface-bearing list-join (the
    triage state-records skipped) and the mine's sub-entry
    suffix convention (0179a/0179b the records under FR-MEM-0179).
"""

import json
import pathlib
from dataclasses import dataclass

from kepric_decomp import DecompConfig, run_decomp

HIKARI = pathlib.Path("/Users/marklosey/projects/kepric/hikari")
ROOTS = (
    HIKARI / ".worktrees/tool-ambiguity-reduction/.plans/ideation",
    HIKARI / ".plans/ideation",
    pathlib.Path(
        "/Users/marklosey/projects/kepric/kepric-decomp/.plans/ideation"
    ),
)
KEPRIC_INPUT = pathlib.Path(
    "/Users/marklosey/projects/kepric/kepric-input/.junro/packets.jsonl"
)
LOCAL_LEDGER = pathlib.Path(
    "/Users/marklosey/projects/kepric/kepric-decomp"
    "/.plans/state/friction-ledger.jsonl"
)
HIKARI_LEDGER = pathlib.Path(
    "/Users/marklosey/projects/kepric/hikari"
    "/.plans/state/friction-ledger.jsonl"
)

BAND_STORES = (
    "2026-10-27-r1-r3-completions",
    "2026-10-28-explicit-pin",
    "2026-10-28-r3-register-revision",
    "2026-10-28-baseline-repair",
    "2026-10-28-cure-arc-retro",
    "2026-10-01-vitals-extraction",
    "kepric-input",
    "noesis-presentation-prep/junro-visual-replay",
    "2026-11-30-friction-triage",
)

HEALTHY_STORES = (
    "2026-12-07-l1-persistence",
    "2026-12-08-l2-users-authorization",
    "2026-12-07-l3-state-management",
    "2026-12-08-l4-operational-runtime",
    "2026-12-06-l5-artifact-spec",
    "2026-12-08-l6-versioning-export",
    "2026-12-06-l7-fused-vocabulary",
    "2026-12-07-l8-ui-delivery",
    "2026-12-07-l9-conversational-loop",
    "2026-12-08-l10-security-authorship",
    "2026-12-09-l11-integration-connectors",
    "2026-12-09-l12-hosting-tenancy",
    "2026-11-12-macro-expansion",
    "2026-11-28-ouncemcp-evaluation",
    "2026-12-03-junro-upgrades",
    "2026-11-11-binding-unification",
    "2026-12-10-brave-web-engine",
    "2026-10-26-api-mcp-surface-cure",
    "2026-11-21-universal-report-op",
)

BUNDLE_ROSTER = (
    ("FR-MEM-0047", "hikari"),
    ("FR-MEM-0049", "hikari"),
    ("FR-MEM-0051", "hikari"),
    ("FR-MEM-0066", "hikari"),
    ("FR-MEM-0269", "hikari"),
    ("FR-MEM-0498", "hikari"),
    ("FR-MEM-0014", "local"),
    ("FR-MEM-0022", "local"),
    ("FR-MEM-0016", "hikari"),
    ("FR-MEM-0112", "hikari"),
)

STALL_ROSTER = (
    ("FR-MEM-0107", "hikari"),
    ("FR-MEM-0131", "hikari"),
    ("FR-MEM-0150", "hikari"),
    ("FR-MEM-0160", "hikari"),
    ("FR-MEM-0172", "hikari"),
    ("FR-MEM-0179a", "hikari"),
    ("FR-MEM-0179b", "hikari"),
    ("FR-MEM-0180", "hikari"),
    ("FR-MEM-0181", "hikari"),
    ("FR-MEM-0182", "hikari"),
    ("FR-MEM-0187b", "hikari"),
    ("FR-MEM-0195b", "hikari"),
    ("FR-MEM-0210", "hikari"),
    ("FR-MEM-0238", "hikari"),
    ("FR-MEM-0407a", "hikari"),
    ("FR-MEM-0408", "hikari"),
    ("FR-MEM-0524", "hikari"),
    ("FR-MEM-0531a", "hikari"),
    ("FR-MEM-0543b", "hikari"),
    ("FR-MEM-0573", "hikari"),
    ("FR-MEM-0576", "hikari"),
    ("FR-MEM-0587", "hikari"),
    ("FR-MEM-0589", "hikari"),
    ("FR-MEM-0596", "hikari"),
    ("FR-MEM-0059", "hikari"),
    ("FR-MEM-0061", "hikari"),
    ("FR-MEM-0063a", "hikari"),
    ("FR-MEM-0069", "hikari"),
    ("FR-MEM-0075", "hikari"),
)


@dataclass(frozen=True)
class Row:
    """Row carries one battery member — the text, its family, its
    label (the store or the handle), the ledger-of-record at the
    bundle and stall rows, and the gate's live verdict (computed at
    load, never a frozen table)."""

    text: str
    family: str
    label: str
    ledger: str | None
    verdict: dict[str, object]


def _verdict_of(text: str, lane: str) -> dict[str, object]:
    """The gate's live verdict at the cued preset — the strategy
    field, the exit code, the next action (the comparison map's
    inputs, computed per row, never frozen)."""
    return dict(run_decomp(text, DecompConfig.cued(), lane=lane))


def _dispatch_texts(heart: pathlib.Path) -> tuple[tuple[str, str], ...]:
    """One heart's dispatch texts, (lane, text) pairs in file order —
    the raw-file lane, the task field before the prompt field."""
    pairs: list[tuple[str, str]] = []
    for line in heart.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        event = json.loads(line)
        if event.get("op") != "dispatch":
            continue
        for field in ("task", "prompt"):
            text = event.get(field)
            if isinstance(text, str) and text.strip():
                pairs.append((field, text))
    return tuple(pairs)


def _heart_of(store: str) -> pathlib.Path:
    """One store's heart — the root-search lane; kepric-input's root
    heart the named exception."""
    if store == "kepric-input":
        return KEPRIC_INPUT
    for root in ROOTS:
        heart = root / store / ".junro" / "packets.jsonl"
        if heart.is_file():
            return heart
    raise FileNotFoundError(
        "REFUSED — Expected: the store "
        f"{store!r} at the corpus roots\n"
        "Found: absent at every root\n"
        "Next-action: the corpus lives at the family's trees — run "
        "at the family machine (the walk precedent: loud, never a "
        "silent skip)"
    )


def _ledger_records(
    path: pathlib.Path,
) -> dict[str, list[dict[str, object]]]:
    """One ledger's surface-bearing records per handle — the
    friction records in file order (the two ledgers' true
    schema, FR-MEM-0049's cure: hikari appends surface-less
    triage state-records after the full ones — the surface's
    presence the record test, the stubs skipped)."""
    records: dict[str, list[dict[str, object]]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        entry = json.loads(line)
        handle = entry.get("handle")
        if isinstance(handle, str) and isinstance(
            entry.get("surface"), str
        ):
            records.setdefault(handle, []).append(entry)
    return records


def _record_of(
    records: dict[str, list[dict[str, object]]],
    handle: str,
) -> dict[str, object]:
    """The roster handle's record — the suffixed forms index
    into the handle's friction records (the mine's sub-entry
    convention, the hikari-join's datum: 0179a and 0179b the
    two records under FR-MEM-0179); the unsuffixed form takes
    the first."""
    suffix = handle[-1]
    if suffix.isalpha() and suffix.islower():
        base = handle[:-1]
        index = ord(suffix) - ord("a")
    else:
        base = handle
        index = 0
    entries = records.get(base, [])
    if index >= len(entries):
        raise KeyError(
            "REFUSED — Expected: "
            f"{handle} at the ledger (the base {base}, "
            f"the sub-index {index})\n"
            "Found: absent\n"
            "Next-action: the roster is fixed (the mine's "
            "families); a miss is a corpus/ledger mismatch "
            "— reconcile before firing"
        )
    return entries[index]


def _record_text(entry: dict[str, object]) -> str:
    """The ledger record's verbatim core as the row's text — the
    surface, the attempted, the happened, and the effect when
    present (the three-field floor: hikari's FR-MEM-0180, a
    correction entry per their corrections-as-new-entries law,
    carries no effect — the record's own shape followed, never
    forced; the singular exception named at the dump-scan)."""
    text = "{}. Attempted: {} Happened: {}".format(
        entry["surface"],
        entry["attempted"],
        entry["happened"],
    )
    effect = entry.get("effect")
    if isinstance(effect, str) and effect:
        text += f" Effect: {effect}"
    return text


def loads() -> tuple[Row, ...]:
    """Loads the must-fire battery's rows — the band's dispatch texts
    at the nine stores, the bundle family's ten and the stall
    family's twenty-nine ledger records, every row carrying the
    gate's live verdict."""
    rows: list[Row] = []
    for store in BAND_STORES:
        for lane, text in _dispatch_texts(_heart_of(store)):
            rows.append(
                Row(
                    text=text,
                    family="band",
                    label=store,
                    ledger=None,
                    verdict=_verdict_of(text, lane),
                )
            )
    ledgers = {
        "local": _ledger_records(LOCAL_LEDGER),
        "hikari": _ledger_records(HIKARI_LEDGER),
    }
    for family, roster in (
        ("bundle", BUNDLE_ROSTER),
        ("stall", STALL_ROSTER),
    ):
        for handle, ledger in roster:
            entry = _record_of(ledgers[ledger], handle)
            text = _record_text(entry)
            rows.append(
                Row(
                    text=text,
                    family=family,
                    label=handle,
                    ledger=ledger,
                    verdict=_verdict_of(text, "task"),
                )
            )
    return tuple(rows)


def healthy() -> tuple[Row, ...]:
    """Carries the healthy map's specimen rows — one text per store
    (the first dispatch text in file order, the append-stable rule),
    nineteen rows, the silence band's forced-pick distribution."""
    rows: list[Row] = []
    for store in HEALTHY_STORES:
        pairs = _dispatch_texts(_heart_of(store))
        if not pairs:
            raise FileNotFoundError(
                "REFUSED — Expected: dispatch texts at "
                f"the store {store!r}\n"
                "Found: none\n"
                "Next-action: the healthy map's stores are fixed "
                "(the tripwires); an empty store is a corpus "
                "mismatch — reconcile before firing"
            )
        lane, text = pairs[0]
        rows.append(
            Row(
                text=text,
                family="healthy",
                label=store,
                ledger=None,
                verdict=_verdict_of(text, lane),
            )
        )
    return tuple(rows)
