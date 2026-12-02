"""Run the module form — python -m kepric_decomp.

Purpose:
    Run the CLI at the module form: the entry into command.main,
    the verdict's exit code the process exit.

Refuses when:
    Nothing here — the refusing verbs are the CLI's own (command)
    and the seam's (judge, check).

Re-run:
    python -m kepric_decomp — deterministic, the same argv the same
    exit.

Touches:
    src/kepric_decomp/__main__.py alone.

Provenance:
    jikko (execute), packet engine/build, 2026-12-02 — the module
    form works now; the console-script entry point lands at repack.
"""

from .command import main

if __name__ == "__main__":
    raise SystemExit(main())
