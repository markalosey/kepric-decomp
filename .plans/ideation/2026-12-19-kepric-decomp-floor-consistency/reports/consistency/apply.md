<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — consistency/apply

**Route:** floor-consistency (composed) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-20T01:32:22Z |
| 2 | report | jikko | 2026-12-20T01:32:54Z |
## Reported by jikko — 2026-12-20T01:32:54Z

The floor-consistency sweep applied — the one-line classifiers cure, nothing else touched.

THE DIFF (verbatim, applied clean):

--- a/pyproject.toml
+++ b/pyproject.toml
@@ -40,3 +40,4 @@
     "Programming Language :: Python :: 3.12",
     "Programming Language :: Python :: 3.13",
+    "Programming Language :: Python :: 3.14",
 ]

READ-BACK VERDICT (pyproject.toml re-read whole: 148 lines, 5826 bytes, LF):
- The new line lands at :42 — "Programming Language :: Python :: 3.14" — immediately after 3.13 (:41), immediately before the list's closing bracket (now :43). Format byte-identical to its siblings: 4-space indent, double quotes, trailing comma.
- The classifiers list (:33-43) well-formed TOML: opening `classifiers = [` at :33, 9 quoted entries each trailing-comma'd, closing `]` at :43. The list now carries {3.12, 3.13, 3.14} — matching the ruled matrix at the comment (:21-26).
- Every other entry byte-identical: lines 1-41 match the pre-patch read exactly; lines 43-148 map 1:1 onto the old 42-147 (the closer and everything below shifted down one line, no byte changed). Size delta 5780 -> 5826 = exactly the 46 bytes of the one new line (indent + quoted string + comma + LF) — nothing else touched.

FINDINGS FIXED IN-TURN: none — the patch applied on the first pass, zero findings in the apply output; no re-read-and-fix cycle was needed.

WHAT WAS NOT DONE (the dispatch's ruled scope, honored):
- CHANGELOG.md untouched — the convention: a metadata change rides the NEXT release's section at its ship.
- README.md untouched (the badge is PyPI-driven), the workflows untouched, uv.lock untouched, requires-python (:27) untouched, the ruled-matrix comment (:21-26) untouched.
- The store's .junro/ records untouched.

The disk is the truth: pyproject.toml carries the cure at :42; the census-confirmed single lag is closed.
