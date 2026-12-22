"""Arms the battery's rows under the ablation's five cells and fires them at the serve.

Purpose:
    The arm fire (B7's fire half — the fires.py+scores.py split
    one route over: the live instrument and the offline
    computation): the five cells A (the unpinned control), B, C,
    C+plan, D fired ARM-MAJOR at the battery's rows (the 95-row
    as-is battery per the band-size ruling: loads' must-fire rows
    plus the healthy map's — the rows in loads' order within each
    block; P7's compile tax paid at the four grammar switches per
    battery, never per ask; C and C+plan back-to-back; A first;
    the single-slot serial law held), each ask the chat-raw lane
    (the top-level grammar field via serve_ask's grammar
    parameter, thinking-off per the fork ruling, temperature 0
    seed 0 the client's own law, the system turn arm-ask.md the
    constant, the user turn the row's text), the pre-flight at
    the fire's start (each pinned cell's grammar rendered and
    structurally checked, the hash printed per cell — a
    malformed render refusing loudly with NOTHING fired), the
    rework loop at REWORK_BOUND on the transport / model-empty /
    length classes alone (a shape violation receipted ONCE,
    never retried — the parse's refusal the terminal datum), the
    fire-time join (each parsed dispatch's satellite texts
    joined with newlines, graded by run_decomp at
    DecompConfig.cued() at the row's source lane — the verdicts
    index-aligned on the receipt, the single evidence artifact),
    and the unpinned control's own unit grain (the free-form
    stream graded whole as its single unit — no envelope parse
    forced on the control; the mechanism analysis's law: whatever
    the arm's grammar admits is just text to measure()); every
    ask receipted as one row at dist/arm-receipts/{run}.jsonl
    (appended live; the archive preserved per run), the
    canonical dist/arm-receipts.jsonl accumulated across fires
    (the existing rows plus this fire's, written whole at the
    close), the
    runs log dist/arm-runs.log (the live tally + banner — the
    fires.py precedent), and the summary computed at the close
    (referees called on the receipts; dist/arm-summary.json
    written).
    The cell selector (cure-b2): the optional cell names parsed
    at the entry (no argument all five — the standing form; an
    unknown name the three-line refusal, exit 1, nothing fired),
    arms' cells parameter the same subset — the selected cells
    fire in the roster's order, never the caller's.

Refuses when:
    The unknown cell name (the selector's three-line refusal,
    the legal set named); the pre-flight's malformed render
    (nothing fired — the whole fire refused, never a partial
    battery); the corpus's absence (loads' own loud refusals);
    the environment's absence at the default serve (serve_ask's
    own refusal, the two vars named); the both-pins composition
    error (serve_ask's pinned XOR grammar law). Nothing else: a
    dead ask is a measured receipt, never a crash.

Re-run:
    A run-time instrument — the run id the receipt's own identity
    (the UTC timestamp), the corpus bytes and the serve's word
    the truth; the canonical accumulated across fires, the
    archive preserved per run.

Touches:
    src/kepric_decomp/harness/arms.py alone at the composition;
    reads arm-ask.md and the corpus through loads, fires the
    serve through the callable given (the default serve_ask),
    writes the receipts at dist/ (the archive appended live, the
    canonical accumulated across fires, the summary regenerated
    per fire, the runs log appended).

Provenance:
    jikko (execute), packet build/b5-b7, effort
    qwen-grammar-eval, 2026-12-21 — the B7 fire per amendment
    66's naming and the fire-design ruling (the five cells, the
    arm-major ordering, the rework policy, the ten-field row,
    the fire-time join); NO LIVE ASKS at the build — the fire is
    the collaborator's hand, never this build's.
    The cell selector (jikko, packet cure-b2, effort
    qwen-grammar-eval, 2026-12-22): main's argv lane and arms'
    cells parameter — the roster's order always, never argv's.
    The accumulated canonical (jikko, packet cure-b3, effort
    qwen-grammar-eval, 2026-12-22): the close's canonical write
    the existing rows plus this fire's, whole — the summary
    still this fire's alone.
"""

import json
import pathlib
import sys
import time
from datetime import datetime, timezone
from typing import Any, Callable, cast

from kepric_decomp import DecompConfig, run_decomp
from kepric_decomp.harness.loads import Row, healthy, loads
from kepric_decomp.harness.parses import Dispatch, parses, refuses
from kepric_decomp.harness.referees import referees
from kepric_decomp.harness.renders import grammar_hash, renders
from kepric_decomp.harness.scores import REWORK_BOUND
from kepric_decomp.harness.serves import Measured, serve_ask

ASK_PATH = pathlib.Path(__file__).parent / "arm-ask.md"
DIST = pathlib.Path(__file__).parent.parent.parent.parent / "dist"
ARCHIVE = DIST / "arm-receipts"
CANONICAL = DIST / "arm-receipts.jsonl"
RUNS = DIST / "arm-runs.log"
SUMMARY = DIST / "arm-summary.json"

CELLS = ("A", "B", "C", "C+plan", "D")
_RENDER_OF: dict[str, tuple[str | None, bool]] = {
    "A": (None, False),
    "B": ("B", False),
    "C": ("C", False),
    "C+plan": ("C", True),
    "D": ("D", False),
}
Serve = Callable[..., Measured]


def _select(names: list[str] | tuple[str, ...] | None) -> tuple[str, ...]:
    """Purpose:
        Selects the fire's cells — the names parsed against the
        roster (None or empty the standing form: all five), an
        unknown name refusing loudly (the three-line form, the
        legal set named), the selection always the ROSTER's
        order, never the names' (argv reversed still roster
        order; duplicates collapse).
    Refuses when:
        A name outside the roster — refuses(expected, found,
        next_action), the legal set named in the Expected line.
    Re-run:
        Deterministic — the same names select the same cells.
    Touches:
        Nothing — a pure derivation over the roster.
    Provenance:
        jikko (execute), packet cure-b2, effort
        qwen-grammar-eval, 2026-12-22 — the cell selector (the
        roster-order law: the selected cells fire in the
        roster's order, never argv's).
    """
    if not names:
        return CELLS
    unknown = [name for name in names if name not in CELLS]
    if unknown:
        raise refuses(
            f"cell names from the roster ({', '.join(CELLS)})",
            " ".join(unknown),
            "name the cells to fire, or none for all five",
        )
    return tuple(cell for cell in CELLS if cell in set(names))


def _preflight() -> dict[str, str]:
    """Purpose:
        The fire's pre-flight — each PINNED cell's grammar
        rendered and structurally checked (renders fires the
        check itself) BEFORE the first ask, the hash printed per
        cell and receipted at the runs log; a malformed render
        refusing loudly with NOTHING fired (the whole fire
        refused, never a partial battery); the unpinned control
        (A) carries no grammar and prints no line.
    Refuses when:
        Any pinned cell's render refuses — the registry's or the
        structural check's own refusals, propagated whole (the
        three-line form, nothing fired).
    Re-run:
        Deterministic given the registry's bytes — the same
        registry renders the same hashes.
    Touches:
        stdout alone at the read; the registry data file read
        through renders; the runs log appended (the watch).
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the fire-design ruling's
        pre-flight (P4's law: the client-side compile-check
        before the first ask, a malformed render never reaching
        the serve).
    """
    grammars: dict[str, str] = {}
    for cell in CELLS:
        arm, plan = _RENDER_OF[cell]
        if arm is None:
            continue
        grammar = renders(arm, plan=plan)
        grammars[cell] = grammar
        line = f"pre-flight {cell}: {grammar_hash(grammar)}"
        print(line, flush=True)
        with RUNS.open("a", encoding="utf-8") as log:
            log.write(line + "\n")
    return grammars


def _text_of(dispatch: Dispatch) -> str:
    """Purpose: one parsed dispatch's join text — its satellite
    texts joined with newlines (the model's authored content,
    where the bundling lives), the gate's input at the dispatch
    grain.
    Refuses when: nothing — a pure derivation.
    Re-run: deterministic given the dispatch.
    Touches: nothing — a pure derivation.
    Provenance: packet build/b5-b7, 2026-12-21 — the fire-time
    join's text form (the fire-design ruling)."""
    return "\n".join(text for _, text in dispatch.satellites)


def _verdict_of(text: str, lane: str) -> dict[str, object]:
    """Purpose: one graded unit's gate verdict — run_decomp at
    the cued preset at the row's source lane (the loads.py
    precedent, zero mutation), the verdict mapping landed on the
    receipt (the single evidence artifact).
    Refuses when: nothing — the gate's own refusals ride its
    verdict; the fire's parse refuses separately.
    Re-run: deterministic given the text and the lane.
    Touches: nothing — a pure computation.
    Provenance: packet build/b5-b7, 2026-12-21 — the gate called
    per dispatch at the row's source lane."""
    return dict(run_decomp(text, DecompConfig.cued(), lane=lane))


def _dispatches_of(parsed: tuple[Dispatch, ...]) -> list[dict[str, Any]]:
    """Purpose: the parse's product serialized — each dispatch's
    verb and its satellites' (name, text) pairs (JSON arrays; the
    verdicts index-aligned with this list on the receipt).
    Refuses when: nothing — a pure serialization.
    Re-run: deterministic given the parse's product.
    Touches: nothing — a pure serialization.
    Provenance: packet build/b5-b7, 2026-12-21 — the parse's
    product carried on the receipt (the ten-field row's measured
    shape)."""
    return [
        {
            "verb": one.verb,
            "satellites": [[name, text] for name, text in one.satellites],
        }
        for one in parsed
    ]


def _unit_of() -> list[dict[str, Any]]:
    """Purpose: the unpinned control's unit — the free-form
    stream carried as the cell's SINGLE graded unit (the
    mechanism analysis's law: whatever the arm's grammar admits
    is just text to measure(); A's grammar admits free-form, so
    the stream whole is the payload, graded once at the row's
    source lane): one dispatch-shaped record (verb None, no
    satellites — no envelope structure claimed; the payload
    rides measured.content whole) keeping the verdicts
    index-aligned on the receipt.
    Refuses when: nothing — a pure builder.
    Re-run: deterministic — the same marker bytes.
    Touches: nothing — a pure builder.
    Provenance: packet build/b5-b7, 2026-12-21 — the A cell's
    unit grain, the build's composition judged at
    check-join."""
    return [{"verb": None, "satellites": []}]


def _usage_of(served: Measured) -> dict[str, Any] | None:
    """Purpose: the serve's usage object — the raw envelope's own
    word (usage whole, never a projection); None on death (the
    death's raw is the error text, never an envelope) or an
    unreadable envelope.
    Refuses when: nothing — a pure read.
    Re-run: deterministic given the served raw.
    Touches: nothing — a pure read.
    Provenance: packet build/b5-b7, 2026-12-21 — the plan pair's
    cost carrier (measured.usage the serve's object whole)."""
    if served.death is not None:
        return None
    try:
        envelope: Any = json.loads(served.raw)
    except ValueError:
        return None
    if not isinstance(envelope, dict):
        return None
    usage = cast(dict[str, Any], envelope).get("usage")
    if isinstance(usage, dict):
        return cast(dict[str, Any], usage)
    return None


def _tally_of(rows: tuple[Row, ...]) -> dict[str, Any]:
    """Purpose:
        The fire's live accumulator — the ask/death/rework/shape
        counters zeroed, the per-cell row progress zeroed, the
        family totals counted before the first ask (the banner's
        source: the fire watchable without a second reader).
    Refuses when:
        Nothing — a pure builder.
    Re-run:
        Deterministic given the rows — the same battery builds the
        same tally's zero state.
    Touches:
        Nothing — a pure builder.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the fires.py tally
        precedent, the arm fire's own counters.
    """
    totals: dict[str, int] = {}
    for row in rows:
        totals[row.family] = totals.get(row.family, 0) + 1
    return {
        "asks": 0,
        "deaths": 0,
        "rework": 0,
        "shape_violations": 0,
        "rows": len(rows),
        "cells_done": dict.fromkeys(CELLS, 0),
        "family_totals": totals,
        "started": time.monotonic(),
    }


def _banner(tally: dict[str, Any]) -> str:
    """Purpose:
        The snapshot line — the accumulating statistics: asks,
        wall time, pace, the deaths/rework/shape-violation
        counters, and the per-cell row progress over the
        battery's whole (the fires.py precedent's banner, the
        humans' progress).
    Refuses when:
        Nothing — a pure render over the tally.
    Re-run:
        Deterministic given the tally — the same counters render
        the same line (the wall time the run's own).
    Touches:
        Nothing — a pure render.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the fires.py banner
        precedent at the arm fire's cells.
    """
    elapsed = (time.monotonic() - tally["started"]) / 60
    pace = tally["asks"] / elapsed if elapsed > 0 else 0.0
    cells = " ".join(
        f"{cell}:{tally['cells_done'][cell]}" for cell in CELLS
    )
    return (
        f"=== [{tally['asks']} asks | {elapsed:.0f} min | "
        f"{pace:.1f}/min] deaths {tally['deaths']} rework "
        f"{tally['rework']} shape-violations "
        f"{tally['shape_violations']} | cells {cells} "
        f"of {tally['rows']} rows each"
    )


def _ask(
    serve: Serve,
    run: str,
    ordinal: int,
    row: Row,
    cell: str,
    messages: tuple[tuple[str, str], ...],
    grammar: str | None,
    digest: str | None,
    tally: dict[str, Any],
) -> list[dict[str, Any]]:
    """Purpose:
        One ask with its rework loop — at most REWORK_BOUND
        attempts on the transport / model-empty / length classes
        alone (never a fourth blind; the terminal state recorded
        at the bound, never padded); a live return handled per
        the cell: the pinned cells parsed loudly (the arm's
        parse, plan=True on C+plan — a shape violation receipted
        ONCE, never retried, the parse's refusal the terminal
        datum), the unpinned control graded whole as its single
        unit; each parsed dispatch joined and graded by the gate
        at the row's source lane (the verdicts index-aligned on
        the receipt); every attempt receipted and APPENDED live
        at the archive home, the progress line printed and
        logged, the banner every 25 asks (the fire's liveness).
    Refuses when:
        Nothing here — the serve's deaths are measured data; the
        parse's refusals are the receipted third class; the
        composition errors refuse at the serve (the client's
        pinned XOR law).
    Re-run:
        A run-time instrument — the serve's word the truth; every
        attempt receipted.
    Touches:
        The serve through the callable given; the archive home
        and the runs log appended; stdout alone at the read.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the fire-design ruling's
        rework policy (the transport/model-empty/length classes
        alone; the shape violation receipted once, never
        retried) and fire-time join (the receipt the single
        evidence artifact).
    """
    arm, plan = _RENDER_OF[cell]
    lane = str(row.verdict["lane"])
    receipts: list[dict[str, Any]] = []
    for attempt in range(1, REWORK_BOUND + 1):
        started = time.monotonic()
        served = serve(
            messages, pinned=False, enable_thinking=False, grammar=grammar
        )
        elapsed = time.monotonic() - started
        refusal: str | None = None
        dispatches: list[dict[str, Any]] = []
        verdicts: list[dict[str, object]] = []
        retriable = (
            served.death is not None
            or not served.content
            or served.finish == "length"
        )
        if not retriable:
            if arm is None:
                dispatches = _unit_of()
                verdicts = [_verdict_of(served.content or "", lane)]
            else:
                try:
                    parsed = parses(arm, served.content or "", plan=plan)
                except ValueError as refused:
                    refusal = str(refused)
                else:
                    dispatches = _dispatches_of(parsed)
                    verdicts = [
                        _verdict_of(_text_of(one), lane) for one in parsed
                    ]
        receipt = {
            "run": run,
            "ordinal": ordinal,
            "family": row.family,
            "label": row.label,
            "arm": cell,
            "attempt": attempt,
            "request": [
                {"role": role, "content": content}
                for role, content in messages
            ],
            "raw": served.raw,
            "measured": {
                "content": served.content,
                "finish": served.finish,
                "death": served.death,
                "thinking": False,
                "grammar_hash": digest,
                "usage": _usage_of(served),
                "dispatches": dispatches,
                "verdicts": verdicts,
                "refusal": refusal,
            },
            "verdict": row.verdict,
        }
        receipts.append(receipt)
        tally["asks"] += 1
        if served.death is not None:
            tally["deaths"] += 1
        if refusal is not None:
            tally["shape_violations"] += 1
        if attempt > 1:
            tally["rework"] += 1
        line = (
            f"[{tally['asks']}] {cell} {row.family} {row.label} "
            f"attempt={attempt} {elapsed:.1f}s"
        )
        print(line, flush=True)
        with (ARCHIVE / f"{run}.jsonl").open("a", encoding="utf-8") as home:
            home.write(json.dumps(receipt, sort_keys=True) + "\n")
        with RUNS.open("a", encoding="utf-8") as log:
            log.write(line + "\n")
        if tally["asks"] % 25 == 0:
            banner = _banner(tally)
            print(banner, flush=True)
            with RUNS.open("a", encoding="utf-8") as log:
                log.write(banner + "\n")
        if not retriable:
            break
    return receipts


def _write(receipts: tuple[dict[str, Any], ...], run: str) -> None:
    """Purpose:
        The receipts' canonical home accumulated across fires —
        the archive preserved per run (appended live through the
        fire, never overwritten by a later fire), the canonical
        rewritten whole at the close as the existing rows (a
        prior canonical's, read if present) plus this fire's
        (the accumulation the canonical's only change — the
        summary still computed from this fire's receipts alone).
    Refuses when:
        Nothing — a pure read+write at the path given (the
        parent created at the fire's start).
    Re-run:
        Deterministic given the existing canonical and the
        receipts — the same bytes.
    Touches:
        dist/arm-receipts.jsonl read (the existing rows) and
        written whole.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the dispatch's receipts
        discipline (the archive appended live, the canonical
        accumulated across fires).
        The accumulated close (jikko, packet cure-b3, effort
        qwen-grammar-eval, 2026-12-22): the existing rows plus
        this fire's, written whole — superseding the
        regenerated-per-fire law.
    """
    prior = ""
    if CANONICAL.exists():
        prior = CANONICAL.read_text(encoding="utf-8")
    if prior and not prior.endswith("\n"):
        prior += "\n"
    body = prior + "".join(
        json.dumps(receipt, sort_keys=True) + "\n" for receipt in receipts
    )
    CANONICAL.write_text(body, encoding="utf-8")


def arms(
    serve: Serve = serve_ask,
    rows: tuple[Row, ...] | None = None,
    run: str | None = None,
    cells: tuple[str, ...] | None = None,
) -> tuple[dict[str, Any], ...]:
    """Purpose:
        Fires the arm battery — the cells selected (all five at
        the default — the standing form; the cells parameter's
        subset honored, always the roster's order, never the
        caller's: A the unpinned control, B, C, C+plan, D) at
        the battery's rows (the 95-row as-is battery per the
        band-size ruling: loads' must-fire rows plus the healthy
        map's; the rows given honored at the fixtures' lane) in
        the ARM-MAJOR order (each cell's whole block — the rows
        in loads' order within each block), each ask the chat-raw
        lane (thinking-off per the fork ruling, temperature 0
        seed 0 the client's law, the system turn arm-ask.md the
        constant, the user turn the row's text), the pre-flight
        at the start (each pinned cell's grammar rendered and
        checked, the hash printed — a malformed render refusing
        loudly with nothing fired), the rework loop at the ruled
        bound, every ask receipted (appended live at the
        archive, the canonical accumulated across fires at the
        close — the existing rows plus this fire's, written
        whole), and the summary computed at the close (referees
        called on this fire's receipts; dist/arm-summary.json
        written).
    Refuses when:
        The unknown cell name (the selector's three-line
        refusal, the legal set named); the pre-flight's
        malformed render (nothing fired); the corpus's absence
        (loads' own loud refusals); the environment's absence at
        the default serve (serve_ask's own refusal). Nothing
        else: a dead ask is a measured receipt, never a crash.
    Re-run:
        A run-time instrument — the run id the receipt's own
        identity (the UTC timestamp at the default), the corpus
        bytes and the serve's word the truth; the archive
        preserved per run, the canonical accumulated across
        fires, the summary regenerated per fire.
    Touches:
        arm-ask.md and the corpus read through loads; the serve
        fired through the callable given; the receipts at
        dist/arm-receipts/ (appended live), dist/arm-receipts.jsonl
        and dist/arm-summary.json written, dist/arm-runs.log
        appended.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the B7 fire per amendment
        66's naming and the fire-design ruling; NO LIVE ASKS at
        the build — the fire is the collaborator's hand, never
        this build's.
        The cell selector (jikko, packet cure-b2, effort
        qwen-grammar-eval, 2026-12-22): main's argv lane and
        arms' cells parameter — the roster's order always.
        The accumulated canonical (jikko, packet cure-b3,
        effort qwen-grammar-eval, 2026-12-22): the close's
        canonical write the existing rows plus this fire's,
        whole — the summary still this fire's alone.
    """
    selected = _select(cells)
    if run is None:
        run = datetime.now(timezone.utc).isoformat()
    print(f"run: {run}", flush=True)
    battery = rows if rows is not None else tuple(loads()) + tuple(healthy())
    RUNS.parent.mkdir(parents=True, exist_ok=True)
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    grammars = _preflight()
    system = ASK_PATH.read_text(encoding="utf-8")
    tally = _tally_of(battery)
    receipts: list[dict[str, Any]] = []
    for cell in selected:
        grammar = grammars.get(cell)
        digest = grammar_hash(grammar) if grammar is not None else None
        opener = f"=== cell {cell}: {len(battery)} rows"
        print(opener, flush=True)
        with RUNS.open("a", encoding="utf-8") as log:
            log.write(opener + "\n")
        for ordinal, row in enumerate(battery):
            messages = (("system", system), ("user", row.text))
            receipts.extend(
                _ask(
                    serve,
                    run,
                    ordinal,
                    row,
                    cell,
                    messages,
                    grammar,
                    digest,
                    tally,
                )
            )
            tally["cells_done"][cell] += 1
    _write(tuple(receipts), run)
    summary = referees(tuple(receipts))
    body = json.dumps(summary, indent=2, sort_keys=True)
    SUMMARY.write_text(body, encoding="utf-8")
    return tuple(receipts)


def main(argv: list[str] | None = None) -> int:
    """Purpose:
        The entry's read — the optional cell names parsed from
        argv (no argument all five — the standing form; an
        unknown name the three-line refusal, exit 1, nothing
        fired), the selected cells' battery fired at the default
        serve (the env-driven ruled serve), the summary's read
        printed at the close (the grade's read: the per-cell
        signals, the contrasts, the plan pair's cost); the
        refusals CAUGHT at the entry (the ThreePart law: the
        message always the envelope, never a traceback).
    Refuses when:
        Nothing here refuses — the fire's refusals are caught
        and printed (the exit code the refusal's price), never
        a traceback.
    Re-run:
        A run-time instrument — the run id the receipt's own
        identity; the archive preserved per run.
    Touches:
        The whole fire's surfaces (arms' own Touches); stdout
        alone at the read.
    Provenance:
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the entry idiom (the
        fires.py precedent): raise SystemExit(main()).
        The argv lane (jikko, packet cure-b2, 2026-12-22): the
        cell names parsed, the roster's order, an unknown name
        the three-line refusal.
    """
    run = datetime.now(timezone.utc).isoformat()
    names = list(sys.argv[1:]) if argv is None else list(argv)
    try:
        cells = _select(names)
    except ValueError as refused:
        print(refused)
        return 1
    try:
        arms(run=run, cells=cells)
    except (OSError, RuntimeError, ValueError, KeyError, TypeError) as refused:
        print(f"REFUSED — {refused}")
        return 1
    print(SUMMARY.read_text(encoding="utf-8"))
    print(f"close: {run}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
