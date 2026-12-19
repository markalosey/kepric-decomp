"""Read hikari's kepric-decomp pin — a scratch probe.

Purpose:
    A one-shot diagnostic (the warm-up release gate's owed
    receipt): hikari's pyproject.toml read whole, every
    kepric-decomp mention carried verbatim with its line
    number and section, written to dist/hikari-pin.txt —
    the file the datum, never the assert.

Refuses when:
    Nothing — a probe; absence named in the file.

Re-run:
    uv run pytest tests/test_hikari_pin.py — deterministic
    given hikari's bytes.

Touches:
    tests/test_hikari_pin.py (scratch — deleted at the
    release's landing) and dist/hikari-pin.txt (the
    build-product home, untracked).

Provenance:
    jikko (execute), packet release/hikari-pin-read, effort
    kepric-decomp-strategies, 2026-12-18 — the python lane
    (FR-MEM-0048's correction), the store-locate precedent.
"""

import pathlib

HIKARI = pathlib.Path(
    "/Users/marklosey/projects/kepric/hikari/pyproject.toml"
)


def test_read_the_hikari_pin() -> None:
    """The probe — the file read whole, every kepric-decomp
    mention with its line and section, written."""
    lines = HIKARI.read_text(encoding="utf-8").splitlines()
    hits = [
        f"{n}: {line}"
        for n, line in enumerate(lines, 1)
        if "kepric-decomp" in line or "kepric_decomp" in line
    ]
    section = ""
    marks: list[str] = []
    for n, line in enumerate(lines, 1):
        if line.strip().startswith("["):
            section = line.strip()
        if "kepric-decomp" in line or "kepric_decomp" in line:
            marks.append(f"line {n} (section {section})")
    out = pathlib.Path(__file__).parent.parent / "dist"
    out.mkdir(exist_ok=True)
    (out / "hikari-pin.txt").write_text(
        f"total lines: {len(lines)}\n\n"
        + "\n".join(hits)
        + "\n\nsections:\n"
        + "\n".join(marks)
        + "\n",
        encoding="utf-8",
    )
