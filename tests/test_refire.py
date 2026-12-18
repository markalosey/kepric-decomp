"""The refire as a test — the corpus re-fire at the release gate.

Purpose:
    Fire the engine over the union's dispatch corpus — every live
    store's dispatch events, the task texts on the task lane and
    the prompt texts on the prompt lane, both presets — and grade
    the ruled bar's four legs mechanically: the labeled band's
    purity fires appear (the 10-28 offloaded forms verbatim); the
    tripwires stay silent (the healthy mixed styles pass); every
    green-to-red flip carries one of the two ruled causes (the
    purity law or the policy ceiling — a third cause is the old
    grammar drifting, caught at the pinned surface); and the plain
    run never fires the purity refusal (the fork arm is cue-gated)
    while the prompt lane never refuses. The corpus lives at the
    family's trees (absolute paths); the suite runs at the family
    machine, failing loud with the teaching line when the corpus
    is absent — never a silent skip (the walk precedent). The
    receipt is retained at dist/refire-receipt.txt, the tally
    named per band, the strategies advisory named at the union
    (never a gate); the per-text 0.1.x byte-identity is carried at
    the pinned surface (the golden battery's 56 pins and the
    gallery's 30 rows) — named as this suite's bound.

Refuses when:
    A grade leg fails — the assertion names the fires verbatim;
    the corpus absent — the loud teaching line. A store's ledger
    unreadable is named in the receipt, never a crash.

Re-run:
    make refire (uv run pytest -m refire); deterministic — the
    same corpus bytes and the same engine produce the same tally;
    the timing line is a measurement, labeled as such.

Touches:
    tests/test_refire.py alone; the receipt written to
    dist/refire-receipt.txt (the build-product home, untracked —
    the walk-log precedent). The corpus trees are read, never
    written.

Provenance:
    shinko (convenor), the release-fixes act, 2026-12-11 — the
    instrument composed in the family's form per the
    instrument-placement law (amendment 111): a marked suite and a
    make target in the linted tree; FR-MEM-0031's cure; the grade
    bar per the release recommendations (packet
    release-recommendations, ask 1).
    shinko (convenor), the renderer ruling's refire extension,
    2026-12-17 — the strategies advisory at the union
    (Q-renderer-design): the counter at the tally, the labeled
    band's keyed bytes, the receipt's two lines; the four-leg
    bar unchanged (the strategy is advisory, never gating).
"""

import json
import pathlib
import time
from typing import Any

import pytest

from kepric_decomp import DecompConfig, run_decomp

pytestmark = pytest.mark.refire

HIKARI = pathlib.Path("/Users/marklosey/projects/kepric/hikari")
WORKTREE = HIKARI / ".worktrees/tool-ambiguity-reduction/.plans/ideation"
MAIN = HIKARI / ".plans/ideation"
LOCALS = (
    pathlib.Path(
        "/Users/marklosey/projects/kepric/kepric-decomp/.plans/ideation"
    ),
    pathlib.Path("/Users/marklosey/projects/kepric/kepric-input"),
)
TREE = pathlib.Path(__file__).resolve().parent.parent
RECEIPT_PATH = TREE / "dist" / "refire-receipt.txt"

LABELED = frozenset(
    {
        "2026-10-27-r1-r3-completions",
        "2026-10-28-explicit-pin",
        "2026-10-28-r3-register-revision",
        "2026-10-28-baseline-repair",
        "2026-10-28-cure-arc-retro",
        "2026-10-01-vitals-extraction",
        "kepric-input",
    }
)
TRIPWIRES = frozenset(
    {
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
    }
)


def _live_hearts() -> list[tuple[str, pathlib.Path]]:
    """The union's live hearts — the worktree band first, the
    main-only stores after (the stale twins name-deduped), the
    local side last."""
    by_name: dict[str, pathlib.Path] = {}
    roots: tuple[pathlib.Path, ...] = (WORKTREE, MAIN, *LOCALS)
    for root in roots:
        for ledger in sorted(root.rglob("packets.jsonl")):
            heart = ledger.parent
            name = (
                heart.parent.name
                if heart.name == ".junro"
                else heart.name
            )
            if name in by_name:
                continue
            by_name[name] = heart
    return sorted(by_name.items())


def _band_of(name: str) -> str:
    """The store's band — labeled, tripwire, or baseline."""
    if name in LABELED:
        return "labeled"
    if name in TRIPWIRES:
        return "tripwire"
    return "baseline"


def _cause_of(expected: object) -> str:
    """The flip's ruled cause — PURITY, COUNT, or OTHER (a third
    cause is the old grammar drifting: the FAIL class)."""
    text = str(expected)
    if "purity law" in text:
        return "PURITY"
    if "policy ceiling" in text:
        return "COUNT"
    return "OTHER"


def _strategy_of(verdict: dict[str, object]) -> str:
    """The verdict's strategy byte — the ruled member or 'null'
    (the advisory's own form, never a gate)."""
    strategy = verdict["strategy"]
    return strategy if isinstance(strategy, str) else "null"


@pytest.fixture(scope="module")
def fires() -> dict[str, Any]:
    """Walk the corpus once — both presets, both lanes — and
    return the tally; the receipt written beside the walk log."""
    if not HIKARI.is_dir():
        pytest.fail(
            "the corpus lives at the family's trees — run make "
            "refire at the family machine (the walk precedent: "
            "loud, never a silent skip)",
            pytrace=False,
        )
    plain = DecompConfig.plain()
    cued = DecompConfig.cued()
    started = time.monotonic()
    tally: dict[str, Any] = {
        "stores": 0,
        "unreadable": [],
        "task_texts": 0,
        "prompt_texts": 0,
        "prompt_refusals": 0,
        "plain_purity": 0,
        "labeled_purity": 0,
        "labeled_detected": 0,
        "labeled_task_refused": 0,
        "strategies": {
            "class-split": 0,
            "per-decision-split": 0,
            "per-item-split": 0,
            "null": 0,
        },
        "labeled_strategies": {
            "class-split": 0,
            "per-decision-split": 0,
        },
        "tripwire": [],
        "flips": [],
        "causes": set(),
        "bands": {"labeled": 0, "tripwire": 0, "baseline": 0},
    }
    for name, heart in _live_hearts():
        try:
            rows = [
                json.loads(line)
                for line in (
                    (heart / "packets.jsonl")
                    .read_text(encoding="utf-8")
                    .splitlines()
                )
                if line.strip()
            ]
        except (OSError, ValueError):
            tally["unreadable"].append(name)
            continue
        tally["stores"] += 1
        band = _band_of(name)
        for row in rows:
            if row.get("op") != "dispatch":
                continue
            packet = str(row.get("packet", ""))
            for field in ("task", "prompt"):
                text = row.get(field)
                if not isinstance(text, str) or not text.strip():
                    continue
                if field == "prompt":
                    tally["prompt_texts"] += 1
                    for config in (plain, cued):
                        verdict = run_decomp(
                            text, config, lane="prompt"
                        )
                        if verdict["exit_code"] != 0:
                            tally["prompt_refusals"] += 1
                        tally["strategies"][_strategy_of(verdict)] += 1
                        if band == "labeled":
                            advisory = verdict["advisory"]
                            if (
                                isinstance(advisory, dict)
                                and advisory["offloaded_forks"] >= 1
                            ):
                                tally["labeled_detected"] += 1
                                strategy = _strategy_of(verdict)
                                tally["labeled_strategies"][
                                    strategy
                                ] += 1
                    continue
                tally["task_texts"] += 1
                tally["bands"][band] += 1
                plain_verdict = run_decomp(text, plain, lane="task")
                plain_code = plain_verdict["exit_code"]
                if (
                    plain_code == 1
                    and _cause_of(plain_verdict["expected"]) == "PURITY"
                ):
                    tally["plain_purity"] += 1
                cued_verdict = run_decomp(text, cued, lane="task")
                tally["strategies"][_strategy_of(plain_verdict)] += 1
                tally["strategies"][_strategy_of(cued_verdict)] += 1
                cued_code = cued_verdict["exit_code"]
                if cued_code != 1:
                    continue
                cause = _cause_of(cued_verdict["expected"])
                line_out = f"{name} / {packet}: {cued_verdict['found']}"
                if cause == "PURITY" and band == "labeled":
                    tally["labeled_purity"] += 1
                    tally["labeled_task_refused"] += 1
                    continue
                if band == "tripwire":
                    tally["tripwire"].append(f"{cause} {line_out}")
                    continue
                if plain_code == 0:
                    tally["flips"].append(f"{cause} {line_out}")
                    tally["causes"].add(cause)
    elapsed = time.monotonic() - started
    tally["timing"] = elapsed
    lines = [
        "THE REFIRE RECEIPT (make refire)",
        f"stores: {tally['stores']} live; unreadable: "
        f"{tally['unreadable']}",
        (
            f"task texts: {tally['task_texts']} "
            f"(labeled {tally['bands']['labeled']}, "
            f"tripwire {tally['bands']['tripwire']}, "
            f"baseline {tally['bands']['baseline']})"
        ),
        (
            f"prompt texts: {tally['prompt_texts']}; "
            f"refusals: {tally['prompt_refusals']} (must be 0)"
        ),
        f"plain purity fires: {tally['plain_purity']} (must be 0)",
        (
            f"labeled purity fires: {tally['labeled_purity']} "
            f"(the corpus truth: no task-lane form in the band); "
            f"detections: {tally['labeled_detected']} "
            f"(the prompt field, the render's note)"
        ),
        (
            f"tripwire fires ({len(tally['tripwire'])} — must be 0):"
        ),
    ]
    lines.extend(f"  {entry}" for entry in tally["tripwire"])
    lines.append(f"baseline flips ({len(tally['flips'])}):")
    lines.extend(f"  {entry}" for entry in tally["flips"])
    lines.append(f"causes seen: {sorted(tally['causes'])}")
    lines.append(
        "strategies (the union's advisory, never a gate): "
        + json.dumps(tally["strategies"], sort_keys=True)
    )
    lines.append(
        "labeled strategies (the band's keying): "
        + json.dumps(tally["labeled_strategies"], sort_keys=True)
    )
    lines.append(
        f"timing: {elapsed:.2f}s (a measurement, labeled as such)"
    )
    RECEIPT_PATH.parent.mkdir(exist_ok=True)
    RECEIPT_PATH.write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )
    return tally


def test_the_labeled_band_is_detected(
    fires: dict[str, Any],
) -> None:
    """The labeled band's forms are detected where they live (leg
    a, re-scoped by the lane discovery — the ruling of
    2026-12-11): the family's offloaded choices ride the PROMPT
    field of dispatch events (the diagnosis's placement table: 0
    of 18 labeled task texts carries an offload form; 2 of 2
    occurrences in prompts), where the ruled doctrine holds
    measure-only — and the advisory's offloaded_forks is the
    detection (the lane discovery in machine-readable form, pin
    44's form). The task-lane refusal is the battery's pinned
    jurisdiction (pins 24/29, the s1 fixture row), proven green
    there — never provable inside the corpus walk, whose labeled
    band carries no task-lane form."""
    assert fires["labeled_detected"] >= 1, (
        "the labeled band's forms must be DETECTED in the corpus — "
        "the prompt-lane found lines naming the offload is the "
        "engine's own measurement (the render's note)"
    )


def test_the_tripwires_stay_silent(fires: dict[str, Any]) -> None:
    """The healthy mixed styles pass (leg b)."""
    assert fires["tripwire"] == [], "\n".join(fires["tripwire"])


def test_flips_carry_the_ruled_causes(fires: dict[str, Any]) -> None:
    """Every green-to-red flip is purity or count (leg c)."""
    assert fires["causes"] <= {"PURITY", "COUNT"}, "\n".join(
        entry
        for entry in fires["flips"]
        if entry.split(" ", 1)[0] not in ("PURITY", "COUNT")
    )


def test_plain_never_purity_and_prompt_never_refuses(
    fires: dict[str, Any],
) -> None:
    """The cue-gating and lane invariants (leg d)."""
    assert fires["plain_purity"] == 0, (
        "the fork arm is cue-gated: the plain preset never fires "
        "the purity refusal"
    )
    assert fires["prompt_refusals"] == 0, (
        "the prompt lane measures, never refuses"
    )
