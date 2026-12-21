"""Crosses the two fires on disk at the (family, label, ordinal, lane) pairing key.

Purpose:
    Crosses the two fires on disk at the (family, label, ordinal, lane)
    pairing key — the canonical dist/harness-receipts.jsonl against the
    per-run archives at dist/harness-receipts/ — each pair present in both
    fires read pick against pick, parsed items against parsed items,
    finish/death class against finish/death class, and counts against
    counts, the distribution of those cross-run differences the noise
    band at the receipt grain; per signal (per-row any-empty, per-ask
    empty rate, rework, skips, the picks distribution, agreement)
    computed per fire, the run-to-run delta the band's signal term;
    P10's result fixing the interpretation (byte-determinism vs
    sampling noise as a band term) and fire 1's pre-cure join grain
    named honestly (label-grain, positional, or the arms' own
    consecutive post-cure batteries as the band's source), the band
    landed at dist/harness-band.json with every trace carried.

Refuses when:
    The receipts home is absent (the canonical file or the archive
    directory) or holds no OTHER fire (the canonical's own-run
    archive is the same fire's bytes, never a second fire) — the
    three-line Expected/Found/Next-action form, loud, never a silent
    empty band.

Re-run:
    Deterministic: the same receipts produce the same band — no clock,
    no randomness, no environment read; the band regenerated per
    crossing (the harness-summary precedent), the receipts never
    touched.

Touches:
    src/kepric_decomp/harness/crosses.py alone; reads the canonical
    and the per-run archives, writes the band at
    dist/harness-band.json.

Provenance:
    jikko (execute), packet build/b8, effort qwen-grammar-eval,
    2026-12-20 — the naming ruled (amendment 56); the mechanism
    analysis §5 the settled design; the signal shapes and the trace
    lines scores.py's precedent; P10's interpretation NOT computed
    here (the verdict stage's read — the band carries the diffs and
    deltas, honestly).
"""

import json
import pathlib
from typing import Any

from kepric_decomp.harness.scores import agreement_of, empty_class, skips_of

DIST = pathlib.Path(__file__).parent.parent.parent.parent / "dist"
ARCHIVE = DIST / "harness-receipts"
CANONICAL = DIST / "harness-receipts.jsonl"
BAND = DIST / "harness-band.json"

ORDINAL_GRAIN = "ordinal-grain"
LABEL_GRAIN = "label-grain (pre-cure fire)"


def _refuse(expected: str, found: str, next_action: str) -> FileNotFoundError:
    """The loud refusal — the three-line Expected/Found/Next-action
    form, the message always the envelope, never a traceback."""
    return FileNotFoundError(
        "REFUSED — Expected: "
        + expected
        + "\nFound: "
        + found
        + "\nNext-action: "
        + next_action
    )


def _read(path: pathlib.Path) -> list[dict[str, Any]]:
    """One fire's receipts — the JSON lines read whole, the missing
    home refused loudly."""
    if not path.is_file():
        raise _refuse(
            f"the receipts file at {path.name} (the canonical home)",
            f"{path} absent",
            "fire the battery first "
            "(python -m kepric_decomp.harness.fires) — the band "
            "crosses fires on disk, it never creates them",
        )
    receipts: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as home:
        for line in home:
            if line.strip():
                receipts.append(json.loads(line))
    return receipts


def _has_ordinal(receipts: list[dict[str, Any]]) -> bool:
    """The fire's cure state — every receipt carries the ordinal or
    the fire is pre-cure (the label-grain join, named, never
    silent)."""
    return bool(receipts) and all(
        receipt.get("ordinal") is not None for receipt in receipts
    )


def _key_of(receipt: dict[str, Any], ordinal: bool) -> tuple[str, ...]:
    """The pairing key — (family, label, ordinal, lane) post-cure, the
    degraded (family, label, lane) at the pre-cure fire."""
    key: tuple[str, ...] = (
        str(receipt["family"]),
        str(receipt["label"]),
    )
    if ordinal:
        key = key + (str(receipt["ordinal"]),)
    return key + (str(receipt["lane"]),)


def _row_key_of(receipt: dict[str, Any], ordinal: bool) -> str:
    """The row key — the per-key any-empty grain (the row, all
    lanes)."""
    if ordinal:
        return f"{receipt['label']}#{receipt['ordinal']}"
    return str(receipt["label"])


def _signals(
    receipts: list[dict[str, Any]], ordinal: bool
) -> dict[str, Any]:
    """One fire's signals at the join grain — the receipt rows'
    fields read: per-key any-empty (a key whose asks include any
    empty/death), the per-ask empty rate (empty-or-death asks /
    asks), rework (the excess attempts beyond the first, scores.py's
    counter), skips (the label-substring counter over the row items
    seen — its structural blindness named: the unpinned lanes carry
    no items, an empty denominator carried as None), the picks
    distribution (the strategy lane's pick values, the histogram),
    and agreement (the agree/disagree at the landed denominator, the
    comparison map's shape)."""
    asks = len(receipts)
    empty_asks = sum(
        1 for receipt in receipts if empty_class(receipt) is not None
    )
    rework = sum(
        max(0, int(receipt["attempt"]) - 1) for receipt in receipts
    )
    skips = 0
    items_seen = 0
    for receipt in receipts:
        row_items = tuple(receipt["measured"].get("row_items") or ())
        skips += skips_of(
            str(receipt["measured"]["content"] or ""), row_items
        )
        items_seen += len(row_items)
    rows: dict[str, bool] = {}
    picks: dict[str, int] = {}
    agreement = {"agree": 0, "disagree": 0, "denominator": 0}
    for receipt in receipts:
        key = _row_key_of(receipt, ordinal)
        rows[key] = rows.get(key, False) or (
            empty_class(receipt) is not None
        )
        if receipt["lane"] == "strategy":
            pick = receipt["measured"]["pick"]
            if isinstance(pick, str):
                picks[pick] = picks.get(pick, 0) + 1
        verdict = agreement_of(receipt)
        if verdict is not None:
            agreement["denominator"] += 1
            agreement[verdict] += 1
    any_empty = sum(1 for hit in rows.values() if hit)
    return {
        "asks": asks,
        "per_key_any_empty": {
            "keys": len(rows),
            "any_empty": any_empty,
        },
        "per_ask_empty": {"k": empty_asks, "n": asks},
        "rework": rework,
        "skips": {"k": skips, "n": items_seen},
        "picks": picks,
        "agreement": agreement,
    }


def _delta(a: dict[str, Any], b: dict[str, Any], name: str) -> dict[str, Any]:
    """One rate signal's run-to-run term — the two fires' values and
    their delta (b minus a), None carried honestly at the empty
    denominators."""
    rate_a = a["k"] / a["n"] if a["n"] else None
    rate_b = b["k"] / b["n"] if b["n"] else None
    delta = (
        rate_b - rate_a
        if rate_a is not None and rate_b is not None
        else None
    )
    return {"signal": name, "a": rate_a, "b": rate_b, "delta": delta}


def _pair_diff(
    key: tuple[str, ...],
    group_a: list[dict[str, Any]],
    group_b: list[dict[str, Any]],
) -> dict[str, Any] | None:
    """One matched pair's cross-run read — pick against pick, the
    parsed items as sequences, the finish/death classes, the counts;
    None when the pair is identical (the diff collected, never the
    sameness)."""
    picks_a = [r["measured"]["pick"] for r in group_a]
    picks_b = [r["measured"]["pick"] for r in group_b]
    items_a = [list(r["measured"]["items"]) for r in group_a]
    items_b = [list(r["measured"]["items"]) for r in group_b]
    classes_a = [
        (str(r["measured"]["finish"]), empty_class(r)) for r in group_a
    ]
    classes_b = [
        (str(r["measured"]["finish"]), empty_class(r)) for r in group_b
    ]
    diff: dict[str, Any] = {
        "key": "#".join(key),
        "pick_equal": picks_a == picks_b,
        "items_equal": items_a == items_b,
        "items_counts": [
            sum(len(one) for one in items_a),
            sum(len(one) for one in items_b),
        ],
        "classes_equal": classes_a == classes_b,
        "counts": [len(group_a), len(group_b)],
    }
    identical = (
        diff["pick_equal"]
        and diff["items_equal"]
        and diff["classes_equal"]
        and diff["counts"][0] == diff["counts"][1]
    )
    return None if identical else diff


def crosses(
    canonical: pathlib.Path = CANONICAL,
    archive: pathlib.Path = ARCHIVE,
    band: pathlib.Path = BAND,
) -> list[dict[str, Any]]:
    """The two fires crossed — the canonical against each OTHER
    fire's archive present (the canonical's own-run archive is the
    same fire's bytes, declined, never a second fire), each pairing
    keyed at the fires' own cure state (the grain named in every
    band, never silent), the per-pair diffs collected, the
    per-signal run-to-run deltas computed, the band landed per
    crossing (regenerated, the harness-summary precedent) with every
    trace carried; the crossings returned, oldest archive first."""
    if not archive.is_dir():
        raise _refuse(
            "the per-run receipts archive directory",
            f"{archive} absent",
            "fire the battery first — the archives preserve each "
            "fire whole",
        )
    fire_b = _read(canonical)
    run_b = str(fire_b[0]["run"])
    bands: list[dict[str, Any]] = []
    for run in sorted(p.name for p in archive.glob("*.jsonl")):
        fire_a = _read(archive / run)
        if str(fire_a[0]["run"]) == run_b:
            continue
        ordinal = _has_ordinal(fire_a) and _has_ordinal(fire_b)
        grouped_a: dict[tuple[str, ...], list[dict[str, Any]]] = {}
        grouped_b: dict[tuple[str, ...], list[dict[str, Any]]] = {}
        for receipt in fire_a:
            grouped_a.setdefault(_key_of(receipt, ordinal), []).append(
                receipt
            )
        for receipt in fire_b:
            grouped_b.setdefault(_key_of(receipt, ordinal), []).append(
                receipt
            )
        keys_a = set(grouped_a)
        keys_b = set(grouped_b)
        matched = sorted(keys_a & keys_b)
        a_only = sorted(keys_a - keys_b)
        b_only = sorted(keys_b - keys_a)
        per_pair_diffs = [
            diff
            for diff in (
                _pair_diff(key, grouped_a[key], grouped_b[key])
                for key in matched
            )
            if diff is not None
        ]
        signals_a = _signals(fire_a, ordinal)
        signals_b = _signals(fire_b, ordinal)
        signal_deltas: dict[str, Any] = {
            "per_ask_empty_rate": _delta(
                signals_a["per_ask_empty"],
                signals_b["per_ask_empty"],
                "per_ask_empty_rate",
            ),
            "per_key_any_empty_rate": _delta(
                {
                    "k": signals_a["per_key_any_empty"]["any_empty"],
                    "n": signals_a["per_key_any_empty"]["keys"],
                },
                {
                    "k": signals_b["per_key_any_empty"]["any_empty"],
                    "n": signals_b["per_key_any_empty"]["keys"],
                },
                "per_key_any_empty_rate",
            ),
            "rework": {
                "a": signals_a["rework"],
                "b": signals_b["rework"],
                "delta": signals_b["rework"] - signals_a["rework"],
            },
            "skips": _delta(
                signals_a["skips"],
                signals_b["skips"],
                "skips",
            ),
            "picks": {
                "a": signals_a["picks"],
                "b": signals_b["picks"],
            },
            "agreement": {
                "a": signals_a["agreement"],
                "b": signals_b["agreement"],
            },
        }
        landed: dict[str, Any] = {
            "runs": [run.removesuffix(".jsonl"), run_b],
            "join_grain": ORDINAL_GRAIN if ordinal else LABEL_GRAIN,
            "pairs": {
                "matched": len(matched),
                "fire_a_only": ["#".join(k) for k in a_only],
                "fire_b_only": ["#".join(k) for k in b_only],
            },
            "signal_deltas": signal_deltas,
            "per_pair_diffs": per_pair_diffs,
            "traces": [
                {
                    "op": "count",
                    "args": {"of": "matched pairs"},
                    "result": len(matched),
                },
                {
                    "op": "count",
                    "args": {"of": "fire_a_only keys"},
                    "result": len(a_only),
                },
                {
                    "op": "count",
                    "args": {"of": "fire_b_only keys"},
                    "result": len(b_only),
                },
                {
                    "op": "count",
                    "args": {"of": "per_pair_diffs"},
                    "result": len(per_pair_diffs),
                },
            ],
        }
        band.parent.mkdir(parents=True, exist_ok=True)
        band.write_text(
            json.dumps(landed, indent=2, sort_keys=True),
            encoding="utf-8",
        )
        bands.append(landed)
    if not bands:
        raise _refuse(
            "at least one OTHER fire's archive (the two fires "
            "to cross)",
            f"no other fire's archive at {archive}",
            "fire the battery again — the archives preserve each "
            "fire whole; the canonical's own archive is the same "
            "fire, never a second",
        )
    return bands


def main() -> int:
    """The entry's read — the homes crossed, each band landed and its
    read printed (the runs, the grain, the matched/paired counts, the
    signal deltas), the canonical's own-run archive named as
    declined; a missing receipts home refuses loudly (the
    three-line Expected/Found/Next-action form)."""
    try:
        bands = crosses()
    except FileNotFoundError as refused:
        print(refused)
        return 1
    own = f"{bands[0]['runs'][1]}.jsonl"
    for name in sorted(p.name for p in ARCHIVE.glob("*.jsonl")):
        if name == own:
            print(
                f"archive {name} is the canonical's own fire (the "
                "same receipts, the same run) — not crossed"
            )
    for landed in bands:
        print(f"runs: {landed['runs'][0]} vs {landed['runs'][1]}")
        print(f"join_grain: {landed['join_grain']}")
        pairs = landed["pairs"]
        print(
            "pairs: matched "
            f"{pairs['matched']} | fire_a_only {len(pairs['fire_a_only'])}"
            f" | fire_b_only {len(pairs['fire_b_only'])}"
            f" | diffs {len(landed['per_pair_diffs'])}"
        )
        deltas = landed["signal_deltas"]
        print(
            "signal_deltas: per_ask_empty_rate "
            f"a={deltas['per_ask_empty_rate']['a']}"
            f" b={deltas['per_ask_empty_rate']['b']}"
            f" delta={deltas['per_ask_empty_rate']['delta']}"
        )
        print(
            "  per_key_any_empty_rate "
            f"a={deltas['per_key_any_empty_rate']['a']}"
            f" b={deltas['per_key_any_empty_rate']['b']}"
            f" delta={deltas['per_key_any_empty_rate']['delta']}"
        )
        rework = deltas["rework"]
        print(f"  rework a={rework['a']} b={rework['b']} delta={rework['delta']}")
        print(
            "  skips "
            f"a={deltas['skips']['a']}"
            f" b={deltas['skips']['b']}"
            f" delta={deltas['skips']['delta']}"
        )
        print(f"  picks a={deltas['picks']['a']} b={deltas['picks']['b']}")
        print(
            f"  agreement a={deltas['agreement']['a']}"
            f" b={deltas['agreement']['b']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
