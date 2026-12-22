"""Referees the fired arm receipts at the matched-row grain — the pure scorer's successor.

Purpose:
    The B7 referee (the fires.py+scores.py split one route over: the
    live instrument and the offline computation) — a PURE computation
    over the receipts, deterministic, never a re-fire: the per-cell
    signals recomputed from the receipts — the primary (the share of
    the cell's graded units the gate counts within max_p —
    advisory.counted_items at or below the cued preset's own ceiling
    — Wilson-bounded at z=1.96 via scores.wilson, the counted
    distribution beside it), the purity hits (the task-lane purity
    refusals plus the offloaded_forks/resolved_forks sums), the
    three-class taxonomy (transport / model / shape-violation rates
    per the receipt mapping: death → transport, empty content on a
    live return → model, the parse's refusal on non-empty content →
    shape-violation), rework per ask, and the row-grain agreement
    (the cell's parsed dispatch count vs the gate's row-verdict
    counted_items, agree iff equal, at the landed denominator — the
    rows whose terminal receipt parsed ≥ 1 dispatch; the unpinned
    control's free-form unit is not a parsed dispatch and exits the
    denominator); improves(cell, control) at the family grain over
    matched rows (strict primary improvement AND no disjoint
    guard-rail worsening — the Wilson-disjoint form; missing data on
    either cell → None, never a verdict); the contrasts B/A, C/A,
    D/A, C+plan/C — the matched rows read LAST-RUN-WINS: per
    (family, label, ordinal, arm) key the latest run's terminal
    receipts the contrast's input (the run field's ISO string
    compared lexically; within a run the max-attempt terminal the
    current rule), re-fired cells supersede their earlier runs; the
    skip counter's structural blindness NAMED
    wherever skips would ride (the arm battery threads no row items —
    never a silent zero); and the plan pair's priced cost
    (usage.completion_tokens per cell — the totals, the means, the
    matched-row delta C+plan-minus-C) carried BESIDE the signals,
    never inside improves; the summary's notes name the last-run-wins
    rule and the per-cell run counts (which runs contributed); the
    entry's re-derive lane reads the canonical receipts and lands the
    summary standalone at dist/arm-summary.json.

Refuses when:
    The canonical receipts home is absent at the entry's re-derive
    lane — the three-line Expected/Found/Next-action form printed,
    exit 1 (the exit code the refusal's price), never a traceback.
    Nothing else: a pure scorer; the receipts' shapes governed at
    the fire's composition (arms.py) and read here whole.

Re-run:
    Deterministic: the same receipts produce the same summary — no
    clock, no randomness, no environment read, no serve, never a
    re-fire.

Touches:
    src/kepric_decomp/harness/referees.py alone; referees() reads
    nothing and writes nothing (a pure function over the receipts
    given); the entry reads dist/arm-receipts.jsonl and writes
    dist/arm-summary.json.

Provenance:
    jikko (execute), packet build/b5-b7, effort qwen-grammar-eval,
    2026-12-21 — the B7 referee per amendment 66's naming and the
    fire-design ruling (scores.py's successor — wilson imported per
    the crosses.py precedent; the summary's key layout the build's,
    judged at the assess gates). The unpinned control's unit grain —
    the A cell's free-form stream graded whole as its single unit
    (the mechanism analysis's law: whatever the arm's grammar admits
    is just text to measure()) — the build's composition, judged at
    check-join. Packet cure-c, 2026-12-22 — the last-run-wins read
    (the run dimension across fires; the notes carry the rule and
    the per-cell run counts).
"""

import json
import pathlib
from typing import Any, cast

from kepric_decomp import DecompConfig
from kepric_decomp.harness.scores import wilson

DIST = pathlib.Path(__file__).parent.parent.parent.parent / "dist"
CANONICAL = DIST / "arm-receipts.jsonl"
SUMMARY = DIST / "arm-summary.json"

MAX_P = DecompConfig.cued().max_p
CONTRASTS = (
    ("B", "A"),
    ("C", "A"),
    ("D", "A"),
    ("C+plan", "C"),
)
PLAN_PAIR = ("C", "C+plan")
SKIPS_NOTE = (
    "the skip counter's structural blindness named: the arm battery "
    "threads no row items — the receipts carry the cell's dispatches, "
    "never the strategy lane's parsed items, so the skip signal is "
    "ABSENT at this battery (a named absence, never a silent zero)"
)
LAST_RUN_WINS_NOTE = (
    "last-run-wins per (family, label, ordinal, arm) — re-fired cells "
    "supersede their earlier runs"
)

def _rate_of(k: int, n: int) -> dict[str, Any]:
    """Purpose:
        One rate with its Wilson bound — the summary's unit (the
        scores.py _rate shape: k, n, the rate, the low and high at
        z=1.96); the empty denominator carried as the None fields
        (the missing datum named, never a silent zero, never a
        verdict).
    Refuses when:
        Nothing — a pure derivation over the two counts (the
        callers' discipline keeps k inside n's grain).
    Re-run:
        Deterministic — the same counts derive the same rate.
    Touches:
        Nothing — a pure builder.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — scores.py's _rate shape
        rebuilt at the referee's side (wilson imported, the
        crosses.py precedent).
    """
    if n <= 0:
        return {"k": k, "n": n, "rate": None, "low": None, "high": None}
    low, high = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n, "low": low, "high": high}


def _units_of(receipts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Purpose:
        The receipts' graded units — every verdict the fire's join
        landed (the grammar arms' per-dispatch verdicts, the
        unpinned control's single whole-stream unit), the primary
        and purity signals' denominator.
    Refuses when:
        Nothing — a pure read; the receipts' own shapes govern.
    Re-run:
        Deterministic given the receipts.
    Touches:
        Nothing — a pure read.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the fire-time join's
        product read whole (the verdicts index-aligned with the
        dispatches at the fire).
    """
    units: list[dict[str, Any]] = []
    for receipt in receipts:
        units.extend(receipt["measured"].get("verdicts") or [])
    return units


def _advisory_of(verdict: dict[str, Any]) -> dict[str, Any]:
    """Purpose: one unit's advisory — the gate's own report read as
    a dict, the empty dict at its absence (strict pyright's Unknown
    tamed at one helper, never a suppression).
    Refuses when: nothing — a pure read.
    Re-run: deterministic given the verdict.
    Touches: nothing — a pure read.
    Provenance: packet build/b5-b7, 2026-12-21 — the advisory read
    (the zero-ignore law: the Unknown tamed, never suppressed)."""
    advisory = verdict.get("advisory")
    if isinstance(advisory, dict):
        return cast(dict[str, Any], advisory)
    return {}


def _within(verdict: dict[str, Any]) -> bool:
    """Purpose: one unit's primary read — the gate's counted_items
    at or below the cued preset's own ceiling (max_p, the gate's
    word, never a hardcoded twin).
    Refuses when: nothing — a pure read.
    Re-run: deterministic given the verdict.
    Touches: nothing — a pure read.
    Provenance: packet build/b5-b7, 2026-12-21 — the primary's
    ruled form (advisory.counted_items ≤ max_p).
    """
    advisory = _advisory_of(verdict)
    return int(advisory.get("counted_items", 0)) <= MAX_P


def _purity_hit(verdict: dict[str, Any]) -> bool:
    """Purpose: one unit's purity read — a task-lane refusal whose
    advisory carries an offloaded fork (the purity law precedes the
    ceiling in the judge: exit 1 with offloaded_forks ≥ 1 is the
    purity class, discriminated from the ceiling's own exit 1).
    Refuses when: nothing — a pure read.
    Re-run: deterministic given the verdict.
    Touches: nothing — a pure read.
    Provenance: packet build/b5-b7, 2026-12-21 — the purity
    signals per the synthesis §5 (the purity refusal + the fork
    counts).
    """
    advisory = _advisory_of(verdict)
    return bool(
        verdict.get("exit_code") == 1
        and verdict.get("lane") == "task"
        and int(advisory.get("offloaded_forks", 0)) >= 1
    )


def _class_of(receipt: dict[str, Any]) -> str | None:
    """Purpose: one ask's taxonomy class — the receipt mapping:
    death → transport (serve health, never arm effect); empty
    content on a live return → model (the model's own empty); the
    parse's refusal on non-empty content → shape-violation (the
    third class, receipted once at the fire); None when work
    landed.
    Refuses when: nothing — a pure read.
    Re-run: deterministic given the receipt.
    Touches: nothing — a pure read.
    Provenance: packet build/b5-b7, 2026-12-21 — the three-class
    taxonomy's receipt mapping (the dispatch's ruled mapping).
    """
    measured = receipt["measured"]
    if measured["death"] is not None:
        return "transport"
    if not measured["content"]:
        return "model"
    if measured.get("refusal") is not None:
        return "shape_violation"
    return None


def _row_key(receipt: dict[str, Any]) -> tuple[str, str, str, str]:
    """Purpose: the receipt's row key — (family, label, ordinal, arm),
    the receipts' identity five-tuple minus the run (the run the
    across-fire dimension, never the key itself); the cured
    label#ordinal grain inherited, never the label alone — the family
    joined so two families' same (label, ordinal) never collide.
    Refuses when: nothing — a pure read.
    Re-run: deterministic given the receipt.
    Touches: nothing — a pure read.
    Provenance: packet cure-c, 2026-12-22 — the last-run-wins read's
    key extension (the receipts' five identity fields; the run the
    across-fire dimension, kept out of the key).
    """
    return (
        str(receipt["family"]),
        str(receipt["label"]),
        str(receipt["ordinal"]),
        str(receipt["arm"]),
    )


def _join_key(receipt: dict[str, Any]) -> tuple[str, str, str]:
    """Purpose: the join key of a matched row — the row key minus the
    arm (family, label, ordinal), the grain two arms share: a cell's
    row and its control's row are the SAME row, never two (the arm
    dropped at the join, kept at the grouping).
    Refuses when: nothing — a pure read.
    Re-run: deterministic given the receipt.
    Touches: nothing — a pure read.
    Provenance: packet cure-c, 2026-12-22 — the key extension's join
    face (the matched-row join at the arm-free grain).
    """
    return (
        str(receipt["family"]),
        str(receipt["label"]),
        str(receipt["ordinal"]),
    )


def _terminal_of(receipts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Purpose: the row-terminal receipts, LAST-RUN-WINS — within each
    (row key, run) the max-attempt terminal (the rework chain's final
    state, the current rule unchanged), then across the runs of each
    (family, label, ordinal, arm) key the LATEST run's terminal alone
    (the run field's ISO string compared lexically, the later
    timestamp wins — re-fired cells supersede their earlier runs; the
    across-run selection applied after the within-run terminal).
    Refuses when: nothing — a pure grouping.
    Re-run: deterministic given the receipts.
    Touches: nothing — a pure grouping.
    Provenance: jikko (execute), packet cure-c, effort
    qwen-grammar-eval, 2026-12-22 — the last-run-wins read (the run
    dimension across fires: the within-run terminal first, the latest
    run after).
    """
    within: dict[tuple[tuple[str, str, str, str], str], dict[str, Any]] = {}
    for receipt in receipts:
        key = (_row_key(receipt), str(receipt["run"]))
        held = within.get(key)
        if held is None or int(receipt["attempt"]) > int(held["attempt"]):
            within[key] = receipt
    latest: dict[tuple[str, str, str, str], str] = {}
    for row_key, run in within:
        held = latest.get(row_key)
        if held is None or run > held:
            latest[row_key] = run
    return [within[(row_key, latest[row_key])] for row_key in latest]


def _dispatches_of(receipt: dict[str, Any]) -> list[dict[str, Any]]:
    """Purpose: one receipt's dispatches — the fire's parse product
    (or the unpinned control's unit record) read as a list of
    dicts, the empty list at its absence.
    Refuses when: nothing — a pure read.
    Re-run: deterministic given the receipt.
    Touches: nothing — a pure read.
    Provenance: packet build/b5-b7, 2026-12-21 — the dispatches
    read (strict pyright's Unknown tamed at one helper)."""
    dispatches = receipt["measured"].get("dispatches")
    if isinstance(dispatches, list):
        return cast(list[dict[str, Any]], dispatches)
    return []


def _signals_of(receipts: list[dict[str, Any]]) -> dict[str, Any]:
    """Purpose:
        One cell's signals, whole-cell — the asks' and units'
        fields recomputed from the receipts: the primary (the share
        of the cell's graded units the gate counts within max_p,
        Wilson-bounded, the counted distribution beside it), the
        purity hits (the task-lane purity refusals plus the fork
        sums), the three-class taxonomy (each class's rate over the
        asks), rework per ask, and the row-grain agreement (the
        parsed dispatch count vs the row verdict's counted_items at
        the landed denominator — the rows whose last-run terminal
        receipt parsed ≥ 1 dispatch).
    Refuses when:
        Nothing — a pure computation; the empty battery carried as
        the None rates (the missing datum, never a verdict).
    Re-run:
        Deterministic given the receipts.
    Touches:
        Nothing — a pure computation.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the fire-design ruling's
        per-cell signal set (the primary, the purity, the taxonomy,
        rework, the agreement). Packet cure-c, 2026-12-22 — the row
        grain's last-run-wins law (the terminal's new read).
    """
    units = _units_of(receipts)
    asks = len(receipts)
    counted: dict[str, int] = {}
    for verdict in units:
        advisory = _advisory_of(verdict)
        key = str(int(advisory.get("counted_items", 0)))
        counted[key] = counted.get(key, 0) + 1
    within = sum(1 for verdict in units if _within(verdict))
    purity = sum(1 for verdict in units if _purity_hit(verdict))
    offloaded = sum(
        int(_advisory_of(verdict).get("offloaded_forks", 0))
        for verdict in units
    )
    resolved = sum(
        int(_advisory_of(verdict).get("resolved_forks", 0))
        for verdict in units
    )
    classes = [_class_of(receipt) for receipt in receipts]
    rework = sum(max(0, int(receipt["attempt"]) - 1) for receipt in receipts)
    agree = 0
    disagree = 0
    for receipt in _terminal_of(receipts):
        parsed = sum(
            1
            for one in _dispatches_of(receipt)
            if one.get("verb") is not None
        )
        if parsed < 1:
            continue
        advisory = _advisory_of(receipt["verdict"])
        if parsed == int(advisory.get("counted_items", 0)):
            agree += 1
        else:
            disagree += 1
    return {
        "asks": asks,
        "units": len(units),
        "primary": _rate_of(within, len(units)),
        "counted_distribution": counted,
        "purity": {
            "hits": purity,
            "offloaded_forks": offloaded,
            "resolved_forks": resolved,
        },
        "taxonomy": {
            "transport": _rate_of(classes.count("transport"), asks),
            "model": _rate_of(classes.count("model"), asks),
            "shape_violation": _rate_of(
                classes.count("shape_violation"), asks
            ),
        },
        "rework_per_ask": _rate_of(rework, asks),
        "row_agreement": {
            "agree": agree,
            "disagree": disagree,
            "denominator": agree + disagree,
        },
    }


def _contrast_signals(receipts: list[dict[str, Any]]) -> dict[str, Any]:
    """Purpose:
        One side's contrast signals — computed over the (matched)
        row-terminal receipts at the family grain: the primary over
        the units, the guard rails (purity over the units, the
        taxonomy classes and rework over the rows) — the improves
        form's inputs.
    Refuses when:
        Nothing — a pure computation; the empty side carried as the
        None rates (missing data, never a verdict).
    Re-run:
        Deterministic given the receipts.
    Touches:
        Nothing — a pure computation.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the improves form's
        family-grain inputs (the synthesis §5's guard rails:
        purity, the taxonomy, rework — the skips the named-absent
        rail).
    """
    terminal = _terminal_of(receipts)
    units = _units_of(terminal)
    classes = [_class_of(receipt) for receipt in terminal]
    rows = len(terminal)
    within = sum(1 for verdict in units if _within(verdict))
    purity = sum(1 for verdict in units if _purity_hit(verdict))
    rework = sum(max(0, int(receipt["attempt"]) - 1) for receipt in terminal)
    return {
        "primary": _rate_of(within, len(units)),
        "purity_rate": _rate_of(purity, len(units)),
        "transport_rate": _rate_of(classes.count("transport"), rows),
        "model_rate": _rate_of(classes.count("model"), rows),
        "shape_violation_rate": _rate_of(
            classes.count("shape_violation"), rows
        ),
        "rework_rate": _rate_of(rework, rows),
    }


def improves(cell: dict[str, Any], control: dict[str, Any]) -> bool | None:
    """Purpose:
        The improvement predicate's arm form, NAMED — a cell
        improves over its control at a family iff the primary
        strictly improves (the cell's share of units counted within
        max_p strictly above the control's) AND no guard-rail
        signal worsens beyond its bound's overlap (the cell's
        interval low above the control's high — the Wilson-disjoint
        form, so a worsening claim survives sampling noise by
        construction); missing data on either side (an empty
        primary denominator) → None, never a verdict.
    Refuses when:
        Nothing — a pure predicate over the two signal dicts.
    Re-run:
        Deterministic — the same signals derive the same verdict.
    Touches:
        Nothing — a pure predicate.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the scores.py improves form
        generalized to the arm grain (the fire-design ruling's
        strict-primary + disjoint-guard-rail form; None-on-missing
        the b7-referee gate's law).
    """
    if cell["primary"]["n"] <= 0 or control["primary"]["n"] <= 0:
        return None
    if not cell["primary"]["rate"] > control["primary"]["rate"]:
        return False
    for signal in (
        "purity_rate",
        "transport_rate",
        "model_rate",
        "shape_violation_rate",
        "rework_rate",
    ):
        if cell[signal]["n"] <= 0 or control[signal]["n"] <= 0:
            continue
        if cell[signal]["low"] > control[signal]["high"]:
            return False
    return True


def _matched_of(
    cell_receipts: list[dict[str, Any]],
    control_receipts: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Purpose:
        The matched rows' terminal receipts — the (family, label,
        ordinal) keys present in BOTH cells (the row key minus the
        arm: a cell's row and its control's the SAME row), each
        side's LAST-RUN terminal receipts at the shared keys — the
        improves form's matched-row discipline (the contrast read
        over the same rows, never a composition-confounded pair).
    Refuses when:
        Nothing — a pure pairing; a cell with no shared rows pairs
        empty (missing data → None at improves).
    Re-run:
        Deterministic given the receipts.
    Touches:
        Nothing — a pure pairing.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the matched-row join (the
        fire-design ruling's improves-at-the-family-grain-over-
        matched-rows form). Packet cure-c, 2026-12-22 — the join at
        the arm-free grain (the key extension's face).
    """
    cell_terminal = _terminal_of(cell_receipts)
    control_terminal = _terminal_of(control_receipts)
    cell_keys = {_join_key(receipt) for receipt in cell_terminal}
    control_keys = {_join_key(receipt) for receipt in control_terminal}
    shared = cell_keys & control_keys
    cell_side = [
        receipt for receipt in cell_terminal if _join_key(receipt) in shared
    ]
    control_side = [
        receipt for receipt in control_terminal if _join_key(receipt) in shared
    ]
    return cell_side, control_side


def _completion_of(receipt: dict[str, Any]) -> int | None:
    """Purpose: one receipt's completion tokens — the serve's usage
    object's own word (measured.usage.completion_tokens, the
    serve's object whole, never a projection); None when the
    serve died or carried no usage (the death's raw is the error
    text, never an envelope).
    Refuses when: nothing — a pure read.
    Re-run: deterministic given the receipt.
    Touches: nothing — a pure read.
    Provenance: packet build/b5-b7, 2026-12-21 — the plan pair's
    cost read (the drop-or-govern ruling's input, never a metric).
    """
    usage = receipt["measured"].get("usage")
    if not isinstance(usage, dict):
        return None
    tokens = cast(dict[str, Any], usage).get("completion_tokens")
    if isinstance(tokens, bool) or not isinstance(tokens, int):
        return None
    return tokens


def _plan_cost(receipts: tuple[dict[str, Any], ...]) -> dict[str, Any]:
    """Purpose:
        The plan pair's priced cost — usage.completion_tokens per
        cell (the totals, the means, the receipt counts) and the
        matched-row delta C+plan-minus-C (the pair's own rows,
        both sides' last-run terminals at the shared join keys, the
        rows where both carry usage) — carried BESIDE the signals,
        never inside improves (the drop-or-govern ruling's input,
        never a metric).
    Refuses when:
        Nothing — a pure computation; the empty pair carried as
        the None means (the missing datum, never a verdict).
    Re-run:
        Deterministic given the receipts.
    Touches:
        Nothing — a pure computation.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the fire-design ruling's
        plan-cost lane (the totals/means/the matched-row delta).
        Packet cure-c, 2026-12-22 — the matched-row maps at the
        join key (the key extension's face).
    """
    cost: dict[str, Any] = {}
    for cell in PLAN_PAIR:
        tokens = [
            value
            for value in (
                _completion_of(receipt)
                for receipt in receipts
                if str(receipt["arm"]) == cell
            )
            if value is not None
        ]
        cost[cell] = {
            "total": sum(tokens),
            "mean": (sum(tokens) / len(tokens)) if tokens else None,
            "receipts": len(tokens),
        }
    cell_side, plan_side = _matched_of(
        [r for r in receipts if str(r["arm"]) == PLAN_PAIR[0]],
        [r for r in receipts if str(r["arm"]) == PLAN_PAIR[1]],
    )
    cell_map = {
        _join_key(receipt): _completion_of(receipt) for receipt in cell_side
    }
    plan_map = {
        _join_key(receipt): _completion_of(receipt) for receipt in plan_side
    }
    cell_values: list[int] = []
    plan_values: list[int] = []
    for key in sorted(cell_map):
        cell_tokens = cell_map[key]
        plan_tokens = plan_map.get(key)
        if cell_tokens is None or plan_tokens is None:
            continue
        cell_values.append(cell_tokens)
        plan_values.append(plan_tokens)
    cell_mean = sum(cell_values) / len(cell_values) if cell_values else None
    plan_mean = sum(plan_values) / len(plan_values) if plan_values else None
    cost["matched_row_delta"] = {
        "rows": len(cell_values),
        f"{PLAN_PAIR[0]}_mean": cell_mean,
        f"{PLAN_PAIR[1]}_mean": plan_mean,
        "delta": (
            plan_mean - cell_mean
            if cell_mean is not None and plan_mean is not None
            else None
        ),
    }
    return cost


def _run_counts(receipts: list[dict[str, Any]]) -> dict[str, int]:
    """Purpose:
        The run counts over one cell's receipts — which runs
        contributed (the run field's value → its receipts' count),
        the census the last-run-wins note rides (named, never a
        silent mixture).
    Refuses when:
        Nothing — a pure census.
    Re-run:
        Deterministic given the receipts.
    Touches:
        Nothing — a pure census.
    Provenance:
        jikko (execute), packet cure-c, effort qwen-grammar-eval,
        2026-12-22 — the notes' run-counts lane (the dispatch's
        which-runs-contributed note).
    """
    counts: dict[str, int] = {}
    for receipt in receipts:
        run = str(receipt["run"])
        counts[run] = counts.get(run, 0) + 1
    return counts


def referees(receipts: tuple[dict[str, Any], ...]) -> dict[str, Any]:
    """Purpose:
        The arm battery's summary — the per-cell signals recomputed
        from the receipts (the primary with its Wilson bound and
        the counted distribution, the purity hits and fork sums,
        the three-class taxonomy, rework per ask, the row-grain
        agreement), the contrasts (B/A, C/A, D/A, C+plan/C) each at
        the family grain over LAST-RUN matched rows via improves
        (re-fired cells supersede their earlier runs), the plan
        pair's cost beside the signals, and the notes — the skips'
        named-absent rail, the last-run-wins rule, the per-cell run
        counts — a pure computation over the receipts, deterministic,
        never a re-fire.
    Refuses when:
        Nothing — a pure scorer; the receipts' shapes governed at
        the fire's composition (arms.py) and read here whole.
    Re-run:
        Deterministic — the same receipts produce the same summary.
    Touches:
        Nothing at the function — a pure computation over the
        receipts given; the entry's re-derive lane reads the
        canonical and writes the summary.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the B7 referee per
        amendment 66's naming (referees(receipts) · improves the
        arm form · main; the fire-design ruling's signal set).
        Packet cure-c, 2026-12-22 — the last-run-wins read (the
        notes carry the rule and the per-cell run counts).
    """
    by_cell: dict[str, list[dict[str, Any]]] = {}
    for receipt in receipts:
        by_cell.setdefault(str(receipt["arm"]), []).append(receipt)
    cells = {
        cell: _signals_of(cell_receipts)
        for cell, cell_receipts in by_cell.items()
    }
    families = sorted({str(receipt["family"]) for receipt in receipts})
    contrasts: dict[str, Any] = {}
    for cell, control in CONTRASTS:
        per_family: dict[str, Any] = {}
        for family in families:
            cell_side, control_side = _matched_of(
                [
                    receipt
                    for receipt in by_cell.get(cell, [])
                    if str(receipt["family"]) == family
                ],
                [
                    receipt
                    for receipt in by_cell.get(control, [])
                    if str(receipt["family"]) == family
                ],
            )
            per_family[family] = improves(
                _contrast_signals(cell_side),
                _contrast_signals(control_side),
            )
        contrasts[f"{cell}/{control}"] = per_family
    return {
        "cells": cells,
        "contrasts": contrasts,
        "plan_cost": _plan_cost(receipts),
        "skips_note": SKIPS_NOTE,
        "last_run_wins_note": LAST_RUN_WINS_NOTE,
        "run_counts": {
            cell: _run_counts(cell_receipts)
            for cell, cell_receipts in by_cell.items()
        },
    }


def main() -> int:
    """Purpose:
        The offline re-derive lane — the canonical receipts read
        (dist/arm-receipts.jsonl), the summary recomputed and
        printed, dist/arm-summary.json landed standalone (the
        verdict stage's read, never a re-fire); the canonical's
        absence refusing loudly (the three-line form).
    Refuses when:
        The canonical receipts home is absent — the three-line
        Expected/Found/Next-action form printed, exit 1 (the exit
        code the refusal's price), never a traceback.
    Re-run:
        Deterministic given the canonical's bytes — the same
        receipts print the same summary (the re-derive lane's
        proof: the fire's close and the entry land the same summary
        bytes).
    Touches:
        dist/arm-receipts.jsonl read alone; dist/arm-summary.json
        written; stdout alone at the read.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the entry idiom (the
        crosses.py main precedent): raise SystemExit(main()).
    """
    if not CANONICAL.is_file():
        print(
            "REFUSED — Expected: the arm receipts at "
            f"{CANONICAL} (the canonical home)\n"
            "Found: absent\n"
            "Next-action: fire the arm battery first "
            "(python -m kepric_decomp.harness.arms) — the referee "
            "crosses receipts on disk, it never creates them"
        )
        return 1
    receipts: list[dict[str, Any]] = []
    with CANONICAL.open(encoding="utf-8") as home:
        for line in home:
            if line.strip():
                receipts.append(json.loads(line))
    summary = referees(tuple(receipts))
    body = json.dumps(summary, indent=2, sort_keys=True)
    SUMMARY.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY.write_text(body, encoding="utf-8")
    print(body)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
