<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — repack/inventory

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T22:33:14Z |
| 2 | report | tansa | 2026-12-02T22:35:17Z |
## Reported by tansa — 2026-12-02T22:35:17Z

THE ONE-ACT'S RECEIPTS INVENTORY — the collaborator's four acts priced at the disk
Seat: tansa (discover) · Packet: repack/inventory · Dispatched by shinko 2026-12-02T22:33:14Z · Read instruments only (read, grep); no git, no shell — as dispatched.

RECEIPT 1 — THE BUILD: dist/ at the tree root — CONFIRMED (existence, names, version, dialects); byte sizes NOT-READABLE at this seat's instruments (refusals quoted below)
- /Users/marklosey/projects/kepric/kepric-decomp/dist EXISTS. Directory listing (read instrument), 3 entries, the full contents:
  - .gitignore
  - kepric_decomp-0.1.0-py3-none-any.whl
  - kepric_decomp-0.1.0.tar.gz
- Version 0.1.0 in both distribution names — confirmed. Wheel dialect py3-none-any — confirmed. Sdist dialect tar.gz — confirmed.
- dist/.gitignore content, verbatim (dist/.gitignore:1): `*`
- Sizes: the read instrument's directory listing carries names only, no byte counts; the binary reads refuse, verbatim:
  - "Cannot read binary file: /Users/marklosey/projects/kepric/kepric-decomp/dist/kepric_decomp-0.1.0-py3-none-any.whl"
  - "Cannot read binary file: /Users/marklosey/projects/kepric/kepric-decomp/dist/kepric_decomp-0.1.0.tar.gz"
  The no-shell law bars ls -l / stat. Byte sizes: not-found at this seat's instruments — an instrument limit, named, never a stain on the build.

RECEIPT 2 — THE WIRING: .git/config [core] carries hooksPath — CONFIRMED
- /Users/marklosey/projects/kepric/kepric-decomp/.git/config read whole (14 lines). The [core] section (lines 1-8) carries the wired line. Verbatim (.git/config:8): `	hooksPath = .githooks` (tab-indented, as on disk). The wired state core.hooksPath = .githooks — present, not absent. CONFIRMED.

RECEIPT 3(a) — THE REGEN, patch.py's import block: isort-compliant — CONFIRMED
- /Users/marklosey/projects/kepric/kepric-decomp/.opencode/scripts/patch.py — the import block, verbatim (patch.py:57-65):
  57: from __future__ import annotations
  58:
  59: import argparse
  60: import json
  61: import subprocess
  62: import sys
  63: import tomllib
  64: from pathlib import Path
  65: from typing import Any
- The I001 judgment, from the bytes: `__future__` section first (isolated by the blank at :58); then the stdlib block — straight imports alphabetical (argparse, json, subprocess, sys, tomllib), from-imports after, alphabetical (pathlib, typing) — the isort-default shape. One contiguous block at the head: after the module docstring (:1-55), before the first statement (_REFUSAL at :67).
- Whole-file census (grep `^(import |from )` over patch.py): exactly 8 import statements, ALL at :57-65 — no import outside the head block. The known violation's line range (:57-65, FR-MEM-0001) now carries the sorted block — I001 clean. CONFIRMED.

RECEIPT 3(b) — THE REGEN, lint.ts's check op: composes `make lint` — CONFIRMED (the widening NOT carried)
- /Users/marklosey/projects/kepric/kepric-decomp/.opencode/tools/lint.ts — the check op's case, verbatim (lint.ts:32): `        return formatOutput(await runArgv(["make", "lint"], { cwd: context.directory }))`
- It composes `make lint`, NOT `make check` — the widening NOT carried; FR-MEM-0004 banks earned-later (no structural close at this regen). Corroborating bytes, same file: lint.ts:22 (description) "check (make lint — ruff over the tree at its Makefile's lint target)"; lint.ts:38 (help) "check  [make lint]".

RECEIPT 4 — THE SIBLING'S SOURCE: kepric-calculate resolved from PUBLIC PYPI — CONFIRMED
- /Users/marklosey/projects/kepric/kepric-decomp/uv.lock — the kepric-calculate entry ([[package]] at uv.lock:23-30). The source line, verbatim (uv.lock:26): `source = { registry = "https://pypi.org/simple" }`
- The entry's own artifact bytes corroborate (files.pythonhosted.org — the public PyPI file host):
  - uv.lock:27 (sdist): `sdist = { url = "https://files.pythonhosted.org/packages/c9/9c/646f8370eba44021310b1674dd9cd7353c1e5323703d01aaff7523669624/kepric_calculate-0.2.0.tar.gz", hash = "sha256:1707a06f4965b14ef22e8b2c6f36ad488ebf09ed42c37fe2d0e0bc007c3bead3", size = 50846, upload-time = "2026-11-29T16:02:13.761Z" }`
  - uv.lock:29 (wheel): `{ url = "https://files.pythonhosted.org/packages/ed/9a/ada03dc187a02a2c007aa1d6ee3270f21764ddb19a9add993b83c67a9da1/kepric_calculate-0.2.0-py3-none-any.whl", hash = "sha256:1e53cf79353d5cf8311065f146c757e470babe869ee1d2e12e33d95e5965b41c", size = 35448, upload-time = "2026-11-29T16:02:12.742Z" }`
- Registry https://pypi.org/simple, artifacts at files.pythonhosted.org — PUBLIC PYPI; no Gitea index URL anywhere in the entry's bytes. CONFIRMED.

RECEIPT 5 — THE RESTART: this inventory itself is the evidence — CONFIRMED, named as such
- This session's wrappers (the read/grep instruments bound to the current .opencode/ emission) read the re-emitted bytes in producing receipts 1-4: lint.ts's bytes carry the @generated header (lint.ts:1: `// @generated by scripts/generation/clarity_scaffold.py from hikari's family wrapper forms — do not edit manually`); patch.py's bytes (the sorted import block above) are the regen's emission. The opencode restart's receipt is THIS inventory — the tools binding against the current .opencode/ and returning its bytes. Named as such, per the dispatch.

THE VERDICTS, one line each:
1. BUILD — CONFIRMED (dist/ exists; wheel + sdist, both 0.1.0, py3-none-any + tar.gz; sizes not-readable at the instruments, both refusals quoted)
2. WIRING — CONFIRMED (hooksPath = .githooks at .git/config:8)
3a. REGEN/patch.py — CONFIRMED (import block at :57-65 isort-compliant; whole-file census: all 8 imports in the head block)
3b. REGEN/lint.ts — CONFIRMED (check op composes `make lint`; the widening not carried — FR-MEM-0004 banks earned-later)
4. SIBLING — CONFIRMED (public PyPI: registry https://pypi.org/simple; artifacts at files.pythonhosted.org)
5. RESTART — CONFIRMED (this inventory is the evidence, named as such)
