<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — release/apply

**Route:** release-031 (composed) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-20T01:52:23Z |
| 2 | report | jikko | 2026-12-20T01:53:43Z |
## Reported by jikko — 2026-12-20T01:53:43Z

RELEASE SWEEP APPLIED — three edits, three files, one patch call, zero refusals, zero findings.

FILES TOUCHED (the standing projection):

1. src/kepric_decomp/__init__.py — the one dynamic version source, :51.
2. CHANGELOG.md — the census-composed 0.3.1 section inserted between :2 and the 0.3.0 header.
3. README.md — the census-composed mirror inserted immediately before the `## What changed in 0.3.0` header.

THE DIFF, VERBATIM, PER FILE:

--- src/kepric_decomp/__init__.py (1 hunk, @@ -48,4 +48,4 @@)
 context :48 `__all__ = ["DecompConfig", "check_effort", "run_decomp"]`
 context :49 (blank)
 context :50 `# The ONE dynamic version source — never hand-synced anywhere else.`
-__version__ = "0.3.0"
+__version__ = "0.3.1"

--- CHANGELOG.md (1 hunk, @@ -1,3 +1,9 @@)
 context :1 `# Changelog`
 context :2 (blank)
+## 0.3.1 — 2026-12-19
+
+One metadata surface, no behavior change — the floor-consistency completion.
+
+- **Changed:** the trove classifiers name the ruled support matrix whole — `Programming Language :: Python :: 3.12`, `3.13`, `3.14` — the 3.14 leg completing the floor-consistency arc (the `>=3.12` floor's own range; the set ended at 3.13 until this release); no code, dependency, or behavior change rides the release.
+
 context :3 `## 0.3.0 — 2026-12-18`

--- README.md (1 hunk, @@ -181,3 +181,9 @@)
 context :181 `No universal number is claimed — the cost scales with the text; the instrument re-fires at any release and its receipt carries the current measurement.`
 context :182 (blank)
+## What changed in 0.3.1
+
+One metadata surface, no behavior change:
+
+- **Changed:** the support classifiers name the ruled matrix whole — 3.12, 3.13, 3.14 — the 3.14 leg completing the floor-consistency arc.
+
 context :183 `## What changed in 0.3.0`

READ-BACK VERDICT (all three surfaces re-read raw after apply — every check green):

1. src/kepric_decomp/__init__.py — :51 reads `__version__ = "0.3.1"`; :50's comment intact (`# The ONE dynamic version source — never hand-synced anywhere else.`); line_count unchanged at 51 — a pure literal swap, nothing else in the file moved.
2. CHANGELOG.md — 40 → 46 lines (exactly +6, the section verbatim); the 0.3.1 section well-formed at :3–:8 between the file header (:1–2) and the 0.3.0 section (:9 `## 0.3.0 — 2026-12-18`); the 0.3.0 entry byte-untouched — the old :3–40 now ride at :9–46, verified at the seam (:11's intro sentence byte-identical to the pre-patch :5).
3. README.md — 204 → 210 lines (exactly +6, the mirror verbatim); the mirror sits at :183–:188 immediately before the 0.3.0 section (:189 `## What changed in 0.3.0`); history intact — old :183+ now ride at :189+, verified at the seam (:191's intro sentence byte-identical to the pre-patch :185).

Every other byte identical: the hunks touched exactly the stated lines; context lines verified byte-identical on read-back (init :48–50, CHANGELOG :1–2, README :181–182).

TOUCH NOTHING ELSE held: pyproject.toml stands, uv.lock stands (no lock byte moves — the root entry is version-free editable), the workflows stand, the stores' .junro/ records untouched — the patch applied exactly 3 files.

CHOICES MADE: none divergent — the census-composed sections landed verbatim as dispatched; each hunk composed from a fresh raw read of the current lines (the first __init__.py read was out-of-bounds and refused loudly, disclosing the true 51-line extent — the re-ask within bounds composed the hunk; no guessing, no forcing).

GAPS FOUND: none.

FINDINGS FIXED IN-TURN: none — the patch applied clean (3 files, 1 hunk each, zero findings; no re-patch needed).

NOT DONE: nothing outside the three-edit sweep — per dispatch.
