<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — identity/rename

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T22:07:56Z |
| 2 | report | jikko | 2026-12-02T22:20:10Z |
## Reported by jikko — 2026-12-02T22:20:10Z

THE GENERIC RENAME LANDED (jikko, packet identity/rename, 2026-12-02) — the ruled set executed per Q-release-identity's resolution (the store's .junro/junro.json, read first-hand); the priced surface tansa's census (reports/identity/tansa-census.md — 58 brand lines / 7 files); every edit rode the ruling, the format kept whole.

§1 THE RENAME MAP (five symbol groups, before → after, the census's exact lines):
(1) check_junro → check_effort — 14 lines / 4 files: check.py:4 (the docstring's API naming), :91 (the def); __init__.py:6 (docstring), :30 (the import), :34 (__all__); command.py:37 (the import), :124 (the call); test_golden_battery.py:9 (docstring), :52 (the pinned import), :388 (the test's own name → test_pin_12_check_effort_never_writes_the_store_byte_proven), :396, :438, :460, :483 (the four call sites). The goal line's own vocabulary — "reads the effort record".
(2) DecompConfig.junro() → cued() — 25 lines / 4 files: configure.py:7 (docstring), :55 (the def), :56 (THE NAMING-LAW TRAP handled in the ruled order — the act-statement rewritten FIRST, verbatim per the ruling: "Cued configures the dispatch-cue preset — the cue-gated dialects on, the frozen ceiling unchanged." — the symbol its first word); __init__.py:5 (docstring, "the plain and cued presets"); command.py:121; the battery :12 (docstring) + the eighteen call sites (:129, :130, :133, :148, :204, :226, :248, :285, :290, :301, :399, :441, :463, :486, :501, :505, :519, :520); run_gallery.py:73.
(3) --junro-cues → --cues — command.py:79 (the flag; its help :81 byte-identical, carried no brand) + args.junro_cues → args.cues at :121 (the dest renames with the flag) + the manifest's six copy-paste commands (:281, :329, :345, :377, :393, :425).
(4) JunroArgumentParser → DoctrineArgumentParser — command.py:27 (the Provenance line's claim), :42 (the class), :43 (the act-statement composed at this sitting per the law's delegation — "DoctrineArgumentParser parses the command line — usage errors exit 1 doctrine-shaped (Expected / Found / Next-action), never argparse's exit-2 prose." — the name the first word; the dispatch's own description "the doctrine-shaped usage-error parser" the act named), :59 (the annotation), :61 (the call).
(5) The docstring/prose sweep — every claim saying the tool IS junro('s) died, the recomposed docstrings generic: configure.py:7, :56; __init__.py:5, :6; command.py:27, :43; check.py:4; battery :9, :12.

§2 THE LOCKSTEP (the same sitting, the ruling's (2)): run_gallery.py:74's coupling string "junro" → "cued" (the drift instrument's tripwire intact — the six cued rows fire cued(), never plain(), no FLIP mode); the manifest's six cued rows "preset": "junro" → "cued" (prompt-11/14/15/17/18/20 at :272, :320, :336, :368, :384, :416) + the six commands' flag swaps — THE FROZEN ROWS RE-OPENED BY THIS RULING (the freeze's own law: post-freeze edits ride rulings); the manifest's freeze marker (:6) gains the rename-ruling note, dated: "; re-opened by ruling once, 2026-12-02: Q-release-identity's generic rename (jikko, packet identity/rename) — the six cue-preset rows' preset value renamed to cued, their commands' cue flag renamed to --cues".

§3 WHAT NEVER TOUCHED (held, verified): the FORMAT's 22 lines byte-identical (check.py :6-7, :42, :45, :48, :114, :120, :125, :127, :128, :133, :147; battery :360, :364, :372, :374, :394, :433, :434, :455, :457, :468 — the .junro/ heart and junro.json the consumers' reality, format-truth kept); the verdict fields; the exit law; the pins' expected shapes (every battery edit a name swap, never behavior — no expected literal, no fixture text, no band/anatomy/note field touched).

§4 THE READ-BACK (the census re-grepped, (?i)junro over the shipped surfaces):
- src/kepric_decomp/ — 12 matches: check.py's 12 FORMAT lines at their census line numbers, verbatim; API-SYMBOL / PRESET-NAME / CLI-SURFACE / DOCSTRING-PROSE classes ZERO (configure.py, __init__.py, command.py clean).
- tests/ — 10 matches: the battery's 10 FORMAT lines at their census line numbers, verbatim; the other classes ZERO.
- fixtures/ — ZERO matches: the six rows + six commands + the coupling string swapped; the 24 texts and README.md clean (never touched, per the census).
- THE FORMAT CLASS STANDS AT EXACTLY 22 (12 + 10), every one byte-identical — proven twice over: each rode the strict patch's pre-image check as context (the apply refuses any byte drift), and the grep text matches the census's verbatim classification.
- ruff clean: "uv run ruff check . — All checks passed" (zero suppressions; the tree's select E4/E7/E9/F untouched).
- pyright: 8 errors, 0 warnings — UNCHANGED BY CONSTRUCTION (name swaps, never types), the count named at this wrapper per the dispatch: all eight the pytest-resolution class (the battery's "import pytest" at :50 unresolved in the uvx channel + its seven unknown-type cascades at :281, :284, :287, :288, :289, :319), every one on a line this rename never touched; zero errors in src/, zero in fixtures/, zero involving any renamed symbol.

§5 THE FINDINGS:
- The patch instrument refused twice before landing — honest refusals, both transactions reversed, nothing landed half: (a) configure.py:57's trailing context carried a wrong indent (the 8-space file line sent as 4-space content), and on the corrected re-send the same line again (the marker byte miscounted — 8 sent where the marker + 8 was due); (b) the battery's :441 pre-image (a 16-space line sent as 12) — and in that same re-audit I caught two of my own new-side lines (the clean/dirty calls at :285/:290) that had lost their closing parens, a defect the pre-image check cannot see, fixed before the landing send. The fourth send applied whole: 7 files, 41 hunks. The strict pre-image checks are themselves the byte-identity proof for every format line that rode as context.
- The patch hook's pyright leg could not spawn in the hook's environment ("Failed to spawn: pyright" — the hook's own gap, never a code finding); the typecheck's proper channel (make typecheck → uvx pyright over the [tool.pyright] include set) ran and its count is named in §4.
- One naming-law composition made at this sitting per the resolution's delegation: DoctrineArgumentParser (the act-statement composed first, the name its first word).
- One wording alignment inside a priced line, reported: the battery docstring's parenthetical at :12 read "(the dispatch preset," and now reads "(the dispatch-cue preset," — aligned to the ruled act-statement's vocabulary; generic framing per the sweep, no behavior.
- WHAT WAS NOT DONE: no consumer edits (hikari's import + call site, tane's rider — the seam riders ride the inversion per the resolution's (4); no consumer of the new names exists before the swap); opencode.json's 13 "junro": "allow" grants NOT touched (the census's build finding rides repack per the resolution's (8), a different act); the docs' FORMAT-NAMED-AS-FACT sentence is the docs unit's debt at the docs-gate, never this act's; the runtime words (the gallery 24/0 + the battery 15) NOT fired at this seat — the ruling party's shell per the resolution's (7), kensho's repack-gate verify pricing the whole package after (this seat never verifies its own work); no git, no shell.

The disk is the truth: the wheel's 18 brand lines → zero, the sdist's 58 → the format's 22, the seam shipping check_effort / DecompConfig.cued() / --cues / DoctrineArgumentParser, the battery's pins name-swapped whole.
