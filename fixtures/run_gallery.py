"""Run the gallery — the corpus's local fire, one line per fixture.

Purpose:
    Walk manifest.json row by row, fire the engine over each text at
    the row's lane and preset, and print one line per fixture — PASS
    when the fired verdict matches the row's expected count, exit
    code, would-bounce, and strategy, FLIP when it does not; the exit is 0
    whole, 1 at any flip. The acceptance instrument AND the
    release-time re-fire instrument; never a pytest file (the CI
    gate never touches the corpus — the drift ruling).

Refuses when:
    Nothing — a FLIP is the instrument's own finding, printed and
    priced at the exit code; a missing file or unreadable manifest
    crashes loudly, never a quiet pass.

Re-run:
    python fixtures/run_gallery.py — deterministic: the same corpus
    bytes, the same engine, the same lines, every time.

Touches:
    fixtures/run_gallery.py alone; reads manifest.json and the 30
    texts, writes nothing.

Provenance:
    jikko (execute), packet fixtures/author-e, effort
    kepric-decomp-release, 2026-12-02 — the local fire made
    mechanical per the sitting (e) dispatch.
    shinko (convenor), the release-fixes act, 2026-12-11 — the
    would-bounce predicate cured to fire the task-lane verdict (the
    purity veto modeled by the engine itself, never re-derived in
    the instrument — FR-MEM-0030's census cure); the corpus count
    re-truthed (30 texts).
"""

import json
import pathlib
import sys
from typing import TypedDict, cast


class Row(TypedDict):
    """Row carries one manifest entry's fired fields."""

    id: str
    file: str
    lane: str
    preset: str
    expected_count: int
    expected_exit_code: int
    expected_would_bounce: bool
    expected_strategy: str | None


class Manifest(TypedDict):
    """Manifest carries the corpus's fixtures table."""

    fixtures: list[Row]


def main() -> int:
    """Main fires the gallery — one line per fixture, PASS or FLIP;
    the exit 0 whole, 1 at any flip."""
    here = pathlib.Path(__file__).resolve().parent
    src = here.parent / "src"
    if str(src) not in sys.path:
        sys.path.insert(0, str(src))
    from kepric_decomp import DecompConfig, run_decomp

    manifest = cast(
        Manifest,
        json.loads((here / "manifest.json").read_text(encoding="utf-8")),
    )
    flips = 0
    for row in manifest["fixtures"]:
        text = (here.parent / row["file"]).read_text(encoding="utf-8")
        config = (
            DecompConfig.cued()
            if row["preset"] == "cued"
            else DecompConfig.plain()
        )
        verdict = run_decomp(text, config, lane=row["lane"])
        task_verdict = run_decomp(text, config, lane="task")
        count = int(str(verdict["found"]).split(" ", 1)[0])
        fired_bounce = task_verdict["exit_code"] == 1
        ok = (
            count == row["expected_count"]
            and verdict["exit_code"] == row["expected_exit_code"]
            and fired_bounce == row["expected_would_bounce"]
            and verdict["strategy"] == row["expected_strategy"]
        )
        if not ok:
            flips += 1
        print(
            f"{row['id']}: {'PASS' if ok else 'FLIP'} "
            f"count {count} (expected {row['expected_count']}), "
            f"exit {verdict['exit_code']}, "
            f"strategy {verdict['strategy']!r}"
        )
    print(f"{len(manifest['fixtures'])} rows, {flips} flips")
    return 1 if flips else 0


if __name__ == "__main__":
    raise SystemExit(main())
