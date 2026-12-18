"""Fires the labeled battery whole vs decomposed at the pinned serve.

Purpose:
    The pairing executor (the census's map): per must-fire row
    the strategy ask (pinned, the probe's chosen thinking form),
    the whole execution (unpinned, thinking on, the text as one
    turn), and the decomposed execution (the model's own parsed
    items as separate unpinned turns — one ask per item, the
    strategy-as-prescription the honest unit); the healthy rows
    fire the strategy ask alone (the silence — no pair). The
    rework loop at the fixed bound (three attempts, never a
    fourth blind; the trigger scores.attempt_failed — the named
    predicate); the receipts one JSON line per fired ask, the
    nine fields (run, lane, family, label, attempt, request,
    raw, measured, verdict), regenerated per fire at the
    canonical home and PRESERVED per run at the archive
    (regeneration never history destruction); the probe re-fired
    first at every battery (the mutable serve — the form
    re-earned, never assumed); the summary at the close (stdout
    — the grade's read).
    the live tally and the snapshot banner (the humans' progress — the fire watchable without a second reader; the collaborator's ask, 2026-12-18).

Refuses when:
    The environment's absence (serve_ask's own refusal — the
    two vars named); the corpus's absence (loads' own loud
    refusals). Nothing else: a dead ask is a measured receipt,
    never a crash.

Re-run:
    A run-time instrument — the run id the receipt's own
    identity (the UTC timestamp), the corpus bytes and the
    serve's word the truth; the receipts regenerated per fire,
    the archive preserved per run.

Touches:
    src/kepric_decomp/harness/fires.py alone at the composition;
    reads strategy-ask.md and the corpus through loads, fires
    the serve through serve_ask, writes the receipts at dist/.

Provenance:
    jikko (execute), packet harness/fires, effort
    kepric-decomp-strategies, 2026-12-18 — the one-item law's
    ninth sized ask (amendment 64); the composition the
    convenor's (Q-harness-ruling's fire form; the brief's unit
    (e); the census's pairing map).
    The walk's cures (moho's blind walk, packet
    harness/walk, 2026-12-18): the receipts' home anchored
    (the fourth parent — the tree root's dist/, S1); the
    single probe threaded (main's print and the battery's
    asks share one probe — S2).
"""

import json
import pathlib
import time
from datetime import datetime, timezone
from typing import Any, cast

from kepric_decomp.harness.loads import Row, healthy, loads
from kepric_decomp.harness.probe import ProbeResult, probe
from kepric_decomp.harness.scores import (
    MEMBERS,
    REWORK_BOUND,
    attempt_failed,
    score,
)
from kepric_decomp.harness.serves import Measured, serve_ask

ASK_PATH = pathlib.Path(__file__).parent / "strategy-ask.md"
DIST = pathlib.Path(__file__).parent.parent.parent.parent / "dist"
ARCHIVE = DIST / "harness-receipts"
CANONICAL = DIST / "harness-receipts.jsonl"
RUNS = DIST / "harness-runs.log"
SUMMARY = DIST / "harness-summary.json"


def _tally_of(
    rows: tuple[Row, ...], healthy_rows: tuple[Row, ...]
) -> dict[str, Any]:
    """Carries the fire's live accumulator — the family totals
    counted before the first ask, the counters zeroed; the
    banner's source (the humans' progress: the fire watchable
    without a second reader)."""
    totals: dict[str, int] = {}
    for row in rows:
        totals[row.family] = totals.get(row.family, 0) + 1
    totals["healthy"] = len(healthy_rows)
    return {
        "asks": 0,
        "deaths": 0,
        "rework": 0,
        "empty_items": 0,
        "picks": dict.fromkeys(MEMBERS, 0),
        "strategy_asks": 0,
        "items_parsed": 0,
        "rows_started": {
            family: 0
            for family in ("band", "bundle", "stall", "healthy")
        },
        "family_totals": totals,
        "started": time.monotonic(),
    }


def _banner(tally: dict[str, Any]) -> str:
    """Renders the snapshot line — the accumulating statistics:
    asks, wall time, pace, the deaths/rework/empty-items
    counters, the families' rows-progress, the picks
    distribution forming live, and the honest ETA (the
    remaining ask estimate from the parsed-item average —
    labeled ~, never a promise)."""
    elapsed = (time.monotonic() - tally["started"]) / 60
    pace = tally["asks"] / elapsed if elapsed > 0 else 0.0
    rows = sum(tally["family_totals"].values())
    avg_items = (
        tally["items_parsed"] / tally["strategy_asks"]
        if tally["strategy_asks"]
        else 0.0
    )
    estimate = rows * (2 + avg_items)
    remaining = max(estimate - tally["asks"], 0)
    eta = remaining / pace / 60 if pace > 0 else None
    families = " ".join(
        f"{family}:{tally['rows_started'][family]}"
        f"/{tally['family_totals'].get(family, 0)}"
        for family in ("band", "bundle", "stall", "healthy")
    )
    picks = tally["picks"]
    return (
        f"=== [{tally['asks']} asks | {elapsed:.0f} min | "
        f"{pace:.1f}/min] deaths {tally['deaths']} "
        f"rework {tally['rework']} empty-items "
        f"{tally['empty_items']} | rows {families} | "
        f"picks: c{picks['class-split']} "
        f"d{picks['per-decision-split']} "
        f"i{picks['per-item-split']} "
        f"s{picks['staging-discipline']}"
        + (f" | ETA ~{eta:.1f}h" if eta is not None else "")
    )


def _parse_of(content: str | None) -> dict[str, Any]:
    """The pinned lane's parse — the grammar-guaranteed JSON read
    (the pin makes the parse safe; the guard the receipt's own
    honesty), the pick / items / reason carried, the empties
    None."""
    if not content:
        return {"pick": None, "items": (), "reason": None}
    try:
        parsed = json.loads(content)
    except ValueError:
        return {"pick": None, "items": (), "reason": None}
    if not isinstance(parsed, dict):
        return {"pick": None, "items": (), "reason": None}
    record = cast(dict[str, Any], parsed)
    items: list[Any] | None = record.get("items")
    return {
        "pick": record.get("strategy"),
        "items": (
            tuple(items)
            if isinstance(items, list)
            and all(isinstance(item, str) for item in items)
            else ()
        ),
        "reason": record.get("reason"),
    }


def _measured_of(
    served: Measured, pinned: bool, thinking: bool, row_items: tuple[str, ...] = (),
) -> dict[str, Any]:
    """The receipt's measured field — the content, the finish,
    the death, the ask's thinking mode (the request-side datum,
    never derived from raw), and the pinned lane's parse (pick /
    items / reason); the unpinned lanes carry the empty parse."""
    parse = _parse_of(served.content) if pinned else {
        "pick": None,
        "items": (),
        "reason": None,
    }
    return {
        "content": served.content,
        "finish": served.finish,
        "death": served.death,
        "thinking": thinking,
        "row_items": row_items,
        **parse,
    }


def _receipt(
    run: str,
    ordinal: int,
    row: Row,
    lane: str,
    attempt: int,
    messages: tuple[tuple[str, str], ...],
    served: Measured,
    pinned: bool,
    thinking: bool,
    row_items: tuple[str, ...] = (),
) -> dict[str, Any]:
    """One receipt — the nine fields whole (run, lane, family,
    label, attempt, request, raw, measured, verdict)."""
    return {
        "run": run,
        "ordinal": ordinal,
        "lane": lane,
        "family": row.family,
        "label": row.label,
        "attempt": attempt,
        "request": [
            {"role": role, "content": content}
            for role, content in messages
        ],
        "raw": served.raw,
        "measured": _measured_of(served, pinned, thinking, row_items=row_items),
        "verdict": row.verdict,
    }


def _ask(
    run: str,
    ordinal: int,
    row: Row,
    lane: str,
    messages: tuple[tuple[str, str], ...],
    pinned: bool,
    thinking: bool,
    tally: dict[str, Any],
    row_items: tuple[str, ...] = (),
) -> list[dict[str, Any]]:
    """One ask with its rework loop — at most REWORK_BOUND
    attempts (never a fourth blind), the trigger the named
    predicate, every attempt receipted (the terminal state
    recorded at the bound, never padded); each attempt's
    progress line printed and its receipt APPENDED at the
    canonical home and the run log (the fire's liveness —
    tail-able from the first ask, the receipts' final write
    idempotent over the same bytes); the tally updated per attempt — the banner's source."""
    receipts: list[dict[str, Any]] = []
    for attempt in range(1, REWORK_BOUND + 1):
        started = time.monotonic()
        served = serve_ask(
            messages, pinned=pinned, enable_thinking=thinking
        )
        elapsed = time.monotonic() - started
        receipt = _receipt(
            run,
            ordinal,
            row,
            lane,
            attempt,
            messages,
            served,
            pinned,
            thinking,
            row_items=row_items,
        )
        receipts.append(receipt)
        tally["asks"] += 1
        if served.death is not None:
            tally["deaths"] += 1
        if attempt > 1:
            tally["rework"] += 1
        if lane == "strategy":
            tally["strategy_asks"] += 1
            pick = receipt["measured"]["pick"]
            if isinstance(pick, str) and pick in MEMBERS:
                tally["picks"][pick] += 1
            if receipt["measured"]["items"]:
                tally["items_parsed"] += len(
                    receipt["measured"]["items"]
                )
            elif receipt["measured"]["content"]:
                tally["empty_items"] += 1
            if attempt == 1:
                family = row.family
                started = tally["rows_started"].get(family, 0)
                tally["rows_started"][family] = started + 1
                if started == 0:
                    opener = (
                        f"=== {family} family: "
                        f"{tally['family_totals'].get(family, 0)}"
                        " rows"
                    )
                    print(opener, flush=True)
                    with RUNS.open("a", encoding="utf-8") as log:
                        log.write(opener + "\n")
        line = (
            f"[{tally['asks']}] {lane} {row.family} {row.label} "
            f"attempt={attempt} {elapsed:.1f}s"
        )
        print(line, flush=True)
        CANONICAL.parent.mkdir(parents=True, exist_ok=True)
        with CANONICAL.open("a", encoding="utf-8") as log:
            log.write(
                json.dumps(receipt, sort_keys=True) + "\n"
            )
        with RUNS.open("a", encoding="utf-8") as log:
            log.write(line + "\n")
        if tally["asks"] % 25 == 0:
            snapshot = _banner(tally)
            print(snapshot, flush=True)
            with RUNS.open("a", encoding="utf-8") as log:
                log.write(snapshot + "\n")
        if not attempt_failed(receipt):
            break
    return receipts


def fires(
    probed: ProbeResult | None = None,
) -> tuple[dict[str, Any], ...]:
    """Fires the whole battery — the probe first (the chosen
    form carried at every strategy ask; the caller's probe
    honored — one probe per battery, the mutable serve's form
    never misstated, the walk's S2 cured), then per must-fire row
    the strategy ask and both execution arms, per healthy row
    the strategy ask alone; every ask receipted."""
    run = datetime.now(timezone.utc).isoformat()
    system = ASK_PATH.read_text(encoding="utf-8")
    if probed is None:
        probed = probe()
    thinking = probed.chosen == "thinking-on"
    receipts: list[dict[str, Any]] = []
    rows = loads()
    healthy_rows = healthy()
    tally = _tally_of(rows, healthy_rows)
    for ordinal, row in enumerate(rows):
        receipts.extend(
            _ask(
                run,
                ordinal,
                row,
                "strategy",
                (("system", system), ("user", row.text)),
                pinned=True,
                thinking=thinking,
                tally=tally,
            )
        )
        strategy_receipt = receipts[-1]
        items = tuple(
            strategy_receipt["measured"]["items"] or ()
        )
        receipts.extend(
            _ask(
                run,
                ordinal,
                row,
                "whole",
                (("user", row.text),),
                pinned=False,
                thinking=True,
                row_items=items,
                tally=tally,
            )
        )
        for item in items:
            receipts.extend(
                _ask(
                    run,
                    ordinal,
                    row,
                    "decomposed",
                    (("user", item),),
                    pinned=False,
                    thinking=True,
                    tally=tally,
                )
            )
    for ordinal, row in enumerate(healthy_rows):
        receipts.extend(
            _ask(
                run,
                ordinal,
                row,
                "strategy",
                (("system", system), ("user", row.text)),
                pinned=True,
                thinking=thinking,
                tally=tally,
            )
        )
    return tuple(receipts)


def _write(receipts: tuple[dict[str, Any], ...], run: str) -> None:
    """The receipts' two homes — the archive preserved per run
    (regeneration never history destruction), the canonical
    regenerated per fire (the walk-log precedent; the
    incremental stream during the fire appended the same bytes
    — the close's rewrite idempotent)."""
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    body = "".join(
        json.dumps(receipt, sort_keys=True) + "\n"
        for receipt in receipts
    )
    (ARCHIVE / f"{run}.jsonl").write_text(
        body, encoding="utf-8"
    )
    CANONICAL.write_text(body, encoding="utf-8")


def main() -> int:
    """Fires the battery and prints the summary — the grade's
    read (the probe's receipt, the families' deltas at the four
    signals, the bands' distributions, the agreement tallies);
    the corpus refusals CAUGHT at the entry (the ThreePart law:
    the message always the envelope, never a traceback —
    FR-MEM-0047's cure, the seats' zero-execution priced)."""
    try:
        probed = probe()
        receipts = tuple(fires(probed))
        run = str(receipts[0]["run"]) if receipts else ""
        _write(receipts, run)
        body = json.dumps(
            score(receipts), indent=2, sort_keys=True
        )
        SUMMARY.write_text(body, encoding="utf-8")
    except (FileNotFoundError, KeyError) as refused:
        print(f"REFUSED — {refused}")
        return 1
    except (TypeError, ValueError) as failed:
        print(
            "REFUSED — the summary's render failed; the "
            "receipts are retained whole at "
            f"{CANONICAL} and the archive — re-derive at the "
            f"scorer's cure, never a re-fire: {failed}"
        )
        return 1
    print(
        f"probe: on={probed.on_verdict} "
        f"off={probed.off_verdict} chosen={probed.chosen}"
    )
    print(body)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
