"""Command the console — the module's CLI form, doctrine-shaped errors.

Purpose:
    Command the command line: python -m kepric_decomp wraps the
    seam — the density ask (the text argument or --file PATH) and
    the store-check form (--store STORE with the task). Usage
    errors exit 1 doctrine-shaped (Expected / Found /
    Next-action), never argparse's prose; no environment variable
    is ever read as a default (the config is the only source).

Refuses when:
    The command line is malformed — exit 1, the doctrine on stderr;
    a well-formed ask whose file cannot be read exits 2 (the
    operational lane); otherwise the verdict's exit code is the
    process exit (0 a pass, 1 a refusal, 2 operational).

Re-run:
    Deterministic: the same argv produces the same output and exit
    code, every time.

Touches:
    src/kepric_decomp/command.py and __main__.py; the seam imported
    from the package's own modules.

Provenance:
    jikko (execute), packet engine/build, 2026-12-02 — the
    DoctrineArgumentParser form per the engine contract; the
    console-script entry point lands at repack, never this act.
    shinko (convenor), the release-fixes act, 2026-12-11 — the
    --version flag authored and the --cues help taught the purity
    arm (the docs census's CLI debt, FR-MEM-0030).
"""

import argparse
import pathlib
import sys
from collections.abc import Sequence
from typing import NoReturn

from . import __version__
from .check import check_effort
from .configure import DecompConfig
from .judge import run_decomp


class DoctrineArgumentParser(argparse.ArgumentParser):
    """DoctrineArgumentParser parses the command line — usage errors exit 1
    doctrine-shaped (Expected / Found / Next-action), never
    argparse's exit-2 prose."""

    def error(self, message: str) -> NoReturn:
        """Report the usage error doctrine-shaped and exit 1."""
        sys.stderr.write(
            "Expected: a well-formed ask — the text argument, or "
            "--file PATH, or --store STORE with the task\n"
            f"Found: {message}\n"
            "Next-action: pass one density ask; see --help for the "
            "forms\n"
        )
        raise SystemExit(1)


def _build_parser() -> DoctrineArgumentParser:
    """Build the CLI surface — the two asks, no env-var defaults."""
    parser = DoctrineArgumentParser(
        prog="kepric_decomp",
        description="The zero-dependency decomposition gate.",
    )
    parser.add_argument(
        "text", nargs="*", help="the dispatch text to size"
    )
    parser.add_argument(
        "--file", help="read the dispatch text from this file"
    )
    parser.add_argument(
        "--store",
        help="check the task against this effort record's store",
    )
    parser.add_argument(
        "--max-p", type=int, help="override the policy ceiling"
    )
    parser.add_argument(
        "--cues",
        action="store_true",
        help=(
            "count the cue-gated dialects and arm the purity refusal "
            "(the dispatch preset)"
        ),
    )
    parser.add_argument(
        "--lane",
        choices=["task", "prompt"],
        help="the verdict's lane (task refuses; prompt measures)",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"{parser.prog} {__version__}",
        help="print the version and exit",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Main runs the CLI — the verdict's doctrine printed, the
    verdict's exit code returned."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.file is not None and args.text:
        parser.error(
            "the dispatch text was passed both as the argument and via --file"
        )
    if args.file is not None:
        try:
            text = pathlib.Path(args.file).read_text(encoding="utf-8")
        except OSError:
            sys.stderr.write(
                f"Expected: a readable text file at {args.file}\n"
                "Found: the file could not be read\n"
                "Next-action: check the path and pass a readable file\n"
            )
            raise SystemExit(2)
    else:
        text = " ".join(args.text)
    if not text.strip():
        parser.error("no dispatch text given")

    overrides: dict[str, object] = {}
    if args.max_p is not None:
        overrides["max_p"] = args.max_p
    if args.lane is not None:
        overrides["lane"] = args.lane
    config = DecompConfig.cued() if args.cues else None

    if args.store is not None:
        verdict = check_effort(args.store, text, config, **overrides)
    else:
        verdict = run_decomp(text, config, **overrides)

    print(f"Expected: {verdict['expected']}")
    print(f"Found: {verdict['found']}")
    print(f"Next-action: {verdict['next_action']}")
    exit_code = verdict["exit_code"]
    if not isinstance(exit_code, int) or isinstance(exit_code, bool):
        raise TypeError("the verdict's exit_code must be an int")
    print(f"Exit: {exit_code}")
    return exit_code
