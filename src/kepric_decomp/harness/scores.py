"""Scores the fired receipts against the stall family's signals.

Purpose:
    The four counters (token/step economy NEVER a metric — the
    golden-goose doctrine): empty-return (the sub-classes split —
    model-empty and transport-death side by side per lane, serve
    health never confused with strategy effect), rework (attempts
    beyond the first, the bound fixed at three — a per-ask
    instrument constant, never loop-coupled), step-skips (the
    label-level byte-substring check — the two-sided blindness
    named in every summary quoting its delta: paraphrased-but-done
    counts a false skip, labeled-but-skipped counts addressed),
    and verdict agreement (the comparison map: the landed-members
    denominator byte-exact; the staging bridge a NAMED function
    of the gate's verdict — a task-lane refusal whose strategy
    field is null, the staged prescription's own surface; the
    null rows exiting the denominator into the forced-pick
    distribution, the silence and blind-spot bands). The per-row
    grain lane rides beside the per-ask lane (the compounding
    risk measured at the joint); the Wilson bounds at z=1.96
    beside every rate; the improvement predicate named (per-row
    any-empty strictly improves AND no signal worsens beyond its
    bound's overlap — the intervals' disjoint form). The
    vacuous-return class named (0187b/0131's
    confabulated-complete — the counters' blind spot, the raw
    returns shindan's lane, never the counter's judgment).

Refuses when:
    Nothing — a pure scorer; the receipts' shapes governed at
    the fires lane's composition and the schema pin.

Re-run:
    Deterministic: the same receipts produce the same summary —
    no clock, no randomness, no environment read.

Touches:
    src/kepric_decomp/harness/scores.py alone; reads nothing,
    writes nothing — a pure function over the receipts.

Provenance:
    jikko (execute), packet harness/scores, effort
    kepric-decomp-strategies, 2026-12-18 — the one-item law's
    eighth sized ask (amendment 64); the composition the
    convenor's (Q-harness-ruling's counters and pins; hyoka's
    two blocking findings closed at the composition: the counter
    definitions and the per-row lane — their unit tests at the
    pins item).
"""

from typing import Any

Z = 1.96
REWORK_BOUND = 3
MEMBERS = (
    "class-split",
    "per-decision-split",
    "per-item-split",
    "staging-discipline",
)
VACUOUS_NOTE = (
    "the vacuous-return class (0187b/0131 confabulated-complete) "
    "is the counters' named blind spot: a non-empty return "
    "claiming work not done counts as a pass here — the raw "
    "returns are shindan's lane, the counter never a judgment "
    "machine"
)


def wilson(k: int, n: int) -> tuple[float, float]:
    """The 95% Wilson bound (z=1.96, named) — a rate never
    quoted without its interval; n=0 returns the empty pair."""
    if n <= 0:
        return (0.0, 0.0)
    p = k / n
    z2 = Z * Z
    denominator = 1.0 + z2 / n
    center = (p + z2 / (2 * n)) / denominator
    spread = (
        Z
        * (
            p * (1 - p) / n
            + z2 / (4 * n * n)
        )
        ** 0.5
    ) / denominator
    return (center - spread, center + spread)


def _rate(k: int, n: int) -> dict[str, Any]:
    """One rate with its bound — the summary's unit."""
    if k < 0 or k > n:
        raise ValueError(
            "REFUSED — Expected: 0 <= k <= n at every rate "
            "(the numerator inside its denominator's grain)\n"
            f"Found: k={k}, n={n}\n"
            "Next-action: a numerator outside its denominator "
            "is a grain mismatch, never a rate — check the "
            "counter's unit against the denominator it rides "
            "(FR-MEM-0050's law: the rate refuses, wilson "
            "never sees an impossible p)"
        )
    if n <= 0:
        return {"k": 0, "n": 0, "rate": None, "low": None, "high": None}
    low, high = wilson(k, n)
    return {
        "k": k,
        "n": n,
        "rate": k / n,
        "low": low,
        "high": high,
    }


def empty_class(receipt: dict[str, Any]) -> str | None:
    """The empty-return counter's sub-class — the measured dict
    read: "transport" (the serve died — http, connection,
    timeout, envelope; serve health, never strategy effect),
    "model" (the content empty or the pin's items empty — the
    model's own empty), or None (work present)."""
    measured = receipt["measured"]
    if measured["death"] is not None:
        return "transport"
    if not measured["content"]:
        return "model"
    if receipt["lane"] == "strategy" and not measured["items"]:
        return "model"
    return None


def attempt_failed(receipt: dict[str, Any]) -> bool:
    """The re-fire trigger, named: an attempt fails when the
    serve died, the content is empty, the pin's items are empty
    (the strategy lane), or the finish reason is "length" (the
    truncation lane — 0182's distinction honored, a capped return
    never a phantom pass)."""
    measured = receipt["measured"]
    if measured["death"] is not None:
        return True
    if not measured["content"]:
        return True
    if receipt["lane"] == "strategy" and not measured["items"]:
        return True
    return measured["finish"] == "length"


def skips_of(text: str, items: tuple[str, ...]) -> int:
    """The step-skip counter — the label-level byte-substring
    check (deterministic, the form pinned): an item counts as
    skipped when its label (the item's first non-empty line,
    lowered) is absent from the return's lowered text; an empty
    label counts as skipped (uncheckable is unaddressed). The
    two-sided blindness NAMED: paraphrased-but-done counts a
    false skip; labeled-but-skipped counts addressed."""
    if not text:
        return len(items)
    lowered = text.lower()
    skipped = 0
    for item in items:
        stripped = item.strip()
        label = (
            stripped.splitlines()[0].lower()
            if stripped
            else ""
        )
        if not label or label not in lowered:
            skipped += 1
    return skipped


def staging_bridge(verdict: dict[str, Any]) -> bool:
    """The staging bridge — a NAMED, tested function of the
    gate's verdict, never mere refusal-hood: the staged
    prescription's own surface is a task-lane refusal (exit 1)
    whose strategy field is null (the refusal rode the cued-only
    arms — the gate's own staging blind spot, Q-renderer-design
    held: staging rides the refusal path, never the field)."""
    return bool(
        verdict.get("exit_code") == 1
        and verdict.get("lane") == "task"
        and verdict.get("strategy") is None
    )


def agreement_of(receipt: dict[str, Any]) -> str | None:
    """The comparison map's scorer — "agree" / "disagree" at the
    landed denominator, None at the null rows (the forced-pick
    distribution's data, never blanket agreement or
    disagreement). The landed members byte-exact (pick ==
    member); the model's staging pick bridges at the named rule
    — and at a null gate without the bridge it EXITS to the
    distribution (the blind-spot band's size-key datum), never
    a disagreement."""
    if receipt["lane"] != "strategy":
        return None
    pick = receipt["measured"]["pick"]
    if not isinstance(pick, str) or pick not in MEMBERS:
        return None
    gate = receipt["verdict"].get("strategy")
    if isinstance(gate, str):
        return "agree" if pick == gate else "disagree"
    if pick == "staging-discipline":
        return (
            "agree"
            if staging_bridge(receipt["verdict"])
            else None
        )
    return None


def _lane_score(receipts: list[dict[str, Any]]) -> dict[str, Any]:
    """One lane's aggregate — the four signals with the
    per-row lane beside the per-ask lane (the compounding risk
    measured at the joint: a row counts any-empty when ANY of
    its asks returned empty — the stall hit even when rework
    recovered)."""
    asks = len(receipts)
    model_empties = sum(
        1
        for receipt in receipts
        if empty_class(receipt) == "model"
    )
    transport_deaths = sum(
        1
        for receipt in receipts
        if empty_class(receipt) == "transport"
    )
    rework = sum(
        max(0, int(receipt["attempt"]) - 1)
        for receipt in receipts
    )
    skips = sum(
        skips_of(
            str(receipt["measured"]["content"] or ""),
            tuple(receipt["measured"].get("row_items") or ()),
        )
        for receipt in receipts
    )
    items_seen = sum(
        len(receipt["measured"].get("row_items") or ())
        for receipt in receipts
    )
    rows: dict[str, bool] = {}
    for receipt in receipts:
        key = f"{receipt['label']}#{receipt['ordinal']}"
        rows[key] = rows.get(key, False) or (
            empty_class(receipt) is not None
        )
    any_empty = sum(1 for hit in rows.values() if hit)
    return {
        "asks": asks,
        "model_empties": model_empties,
        "transport_deaths": transport_deaths,
        "empty_rate": _rate(model_empties + transport_deaths, asks),
        "rework": rework,
        "rework_per_ask": _rate(rework, asks),
        "skips": skips,
        "skips_per_item": _rate(skips, items_seen),
        "per_row": {
            "rows": len(rows),
            "any_empty": any_empty,
            "rate": _rate(any_empty, len(rows)),
        },
    }


def _worsens(beyond: dict[str, Any], whole: dict[str, Any]) -> bool:
    """One guard-rail signal's worsening test — the bound's
    overlap form: the decomposed interval's low above the whole
    interval's high (disjoint and worse); missing data never
    worsens."""
    if beyond["n"] <= 0 or whole["n"] <= 0:
        return False
    assert beyond["low"] is not None
    assert whole["high"] is not None
    return bool(beyond["low"] > whole["high"])


def improves(family: dict[str, Any]) -> bool | None:
    """The improvement predicate, NAMED (the two-battery rule's
    word, never judgment dressed as rule): a strategy improves
    at a battery iff its per-row any-empty rate strictly
    improves (decomposed below whole) AND no other signal
    worsens beyond its bound's overlap (the intervals' disjoint
    form at empty per-ask, rework per-ask, skips per-ask); no
    data on either arm returns None — never a verdict."""
    whole = family["whole"]
    decomposed = family["decomposed"]
    whole_rate = whole["per_row"]["rate"]["rate"]
    decomposed_rate = decomposed["per_row"]["rate"]["rate"]
    if whole_rate is None or decomposed_rate is None:
        return None
    if not decomposed_rate < whole_rate:
        return False
    for signal in (
        "empty_rate",
        "rework_per_ask",
        "skips_per_item",
    ):
        if _worsens(decomposed[signal], whole[signal]):
            return False
    return True


def score(receipts: tuple[dict[str, Any], ...]) -> dict[str, Any]:
    """The battery's summary — the families' whole/decomposed
    lanes with their improvement verdicts, the agreement
    tallies at the landed denominator, the two null bands'
    forced-pick distributions, and the vacuous blind spot
    named in every summary (the counters' own limit)."""
    families: dict[str, dict[str, list[dict[str, Any]]]] = {}
    for family in ("band", "bundle", "stall"):
        families[family] = {"whole": [], "decomposed": []}
    silence: dict[str, int] = dict.fromkeys(MEMBERS, 0)
    blind_spot: dict[str, int] = dict.fromkeys(MEMBERS, 0)
    agreement: dict[str, dict[str, int]] = {
        family: {"agree": 0, "disagree": 0, "denominator": 0}
        for family in ("band", "bundle", "stall", "healthy")
    }
    strategy_lanes: dict[str, dict[str, int]] = {
        family: {
            "asks": 0,
            "deaths": 0,
            "content_empties": 0,
            "empty_items": 0,
        }
        for family in ("band", "bundle", "stall", "healthy")
    }
    for receipt in receipts:
        family = str(receipt["family"])
        lane = str(receipt["lane"])
        if lane in ("whole", "decomposed"):
            families[family][lane].append(receipt)
            continue
        strategy_lanes[family]["asks"] += 1
        if receipt["measured"]["death"] is not None:
            strategy_lanes[family]["deaths"] += 1
        elif not receipt["measured"]["content"]:
            strategy_lanes[family]["content_empties"] += 1
        elif not receipt["measured"]["items"]:
            strategy_lanes[family]["empty_items"] += 1
        pick = receipt["measured"]["pick"]
        verdict = agreement_of(receipt)
        if verdict is None:
            if isinstance(pick, str) and pick in MEMBERS:
                if family == "healthy":
                    silence[pick] += 1
                else:
                    blind_spot[pick] += 1
            continue
        agreement[family]["denominator"] += 1
        agreement[family][verdict] += 1
    family_scores: dict[str, Any] = {}
    for family, lanes in families.items():
        whole = _lane_score(lanes["whole"])
        decomposed = _lane_score(lanes["decomposed"])
        family_scores[family] = {
            "whole": whole,
            "decomposed": decomposed,
            "improves": improves(
                {"whole": whole, "decomposed": decomposed}
            ),
        }
    return {
        "families": family_scores,
        "agreement": agreement,
        "silence_band": silence,
        "blind_spot_band": blind_spot,
        "strategy_lanes": strategy_lanes,
        "vacuous_note": VACUOUS_NOTE,
    }
