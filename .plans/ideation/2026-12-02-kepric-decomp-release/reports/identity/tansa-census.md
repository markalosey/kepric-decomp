<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — identity/tansa-census

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T21:59:45Z |
| 2 | report | tansa | 2026-12-02T22:04:44Z |
## Reported by tansa — 2026-12-02T22:04:44Z

THE IDENTITY AUDIT — the "junro" census over the tree, every occurrence classified (tansa, packet identity/tansa-census, 2026-12-02). The rename's priced surface for the checkpoint's ruling on Q-release-identity — the question read first-hand at the store's heart (.junro/junro.json:130-133, status open: "the audit prices the exact surface; the checkpoint rules with the census in hand").

§0 INSTRUMENTS + COVERAGE. Case-insensitive grep (?i)junro + whole-file reads at this seat's own instruments; no git, no shell, nothing persisted outside this report event. COVERED, NAMED: src/kepric_decomp/ (all 9 entries), tests/ (test_golden_battery.py, the only test file), fixtures/ (all 27 entries — the 24 texts, manifest.json, README.md, run_gallery.py), README.md, CONTINUATION.md, pyproject.toml, AGENTS.md, HUMAN.md, Makefile, LICENSE, .gitignore, uv.lock, opencode.json, .env, .envrc, .githooks/. EXCLUDED, NAMED: .plans/ (the store's records, internal by design — the cited heart read first-hand per the dispatch, its occurrences the store's own, uncensused), .opencode/ (the emission's own — the seat prompts' tool-grant tables and standing-laws lines name junro; out of census by the dispatch's law), .git/ (repo plumbing), .venv/ + .pytest_cache/ + .ruff_cache/ + __pycache__/ (local state, regenerated caches).

§1 THE CENSUS — 80 occurrence-lines in the shipped/build surfaces + 13 harness lines at the root; class per line, verbatim.

[src/kepric_decomp — 30 lines]
- configure.py:7 — DOCSTRING-PROSE — "and junro() turning the dispatch cues on — the ceiling max_p" (the module docstring's Purpose names the preset pair)
- configure.py:55 — API-SYMBOL — `def junro(cls) -> "DecompConfig":` (the preset classmethod)
- configure.py:56 — DOCSTRING-PROSE (the act-statement) — """Junro configures the dispatch preset — the cue-gated dialects on, the frozen ceiling unchanged."""
- __init__.py:5 — DOCSTRING-PROSE — "DecompConfig (the plain and junro presets, a frozen dataclass)"
- __init__.py:6 — DOCSTRING-PROSE — "and check_junro (the store-aware check)"
- __init__.py:30 — API-SYMBOL — `from .check import check_junro`
- __init__.py:34 — API-SYMBOL — `__all__ = ["DecompConfig", "check_junro", "run_decomp"]`
- command.py:27 — DOCSTRING-PROSE — "the JunroArgumentParser form per the engine contract" (Provenance)
- command.py:37 — API-SYMBOL — `from .check import check_junro`
- command.py:42 — API-SYMBOL — `class JunroArgumentParser(argparse.ArgumentParser):`
- command.py:43 — DOCSTRING-PROSE — """Junro's own argument parser — usage errors exit 1 doctrine-shaped (Expected / Found / Next-action), never argparse's exit-2 prose."""
- command.py:59 — API-SYMBOL — `def _build_parser() -> JunroArgumentParser:`
- command.py:61 — API-SYMBOL — `parser = JunroArgumentParser(`
- command.py:79 — CLI-SURFACE — `"--junro-cues",` (the flag; its help :81 — "count the cue-gated dialects (the dispatch preset)" — carries no junro)
- command.py:121 — API-SYMBOL + CLI-SURFACE — `config = DecompConfig.junro() if args.junro_cues else None` (two tokens on one line: the preset call + the flag's attribute)
- command.py:124 — API-SYMBOL — `verdict = check_junro(args.store, text, config, **overrides)`
- check.py:4 — DOCSTRING-PROSE — "Check a dispatch task against the effort record: check_junro(" (the docstring names the API)
- check.py:6 — FORMAT-PATH — "three forms (the effort directory carrying .junro/, the .junro/"
- check.py:7 — FORMAT-PATH — "directory itself, the junro.json file), reads the record to"
- check.py:42 — FORMAT-PATH (RUNTIME refusal string) — _EXPECTED_STORE_FORMS: "its .junro/ directory, or the junro.json file"
- check.py:45 — FORMAT-PATH (RUNTIME) — _NEXT_ACTION_STORE_FORMS: "pass the effort directory, its .junro/ directory, or the junro.json file as the store"
- check.py:48 — FORMAT-PATH (RUNTIME) — _EXPECTED_READABLE = "a readable effort record (junro.json)"
- check.py:91 — API-SYMBOL — `def check_junro(`
- check.py:114 — FORMAT-PATH (accept branch 3) — `if path.name == "junro.json":`
- check.py:120 — FORMAT-PATH (wrong-form literal, RUNTIME) — "a file that is not junro.json"
- check.py:125 — FORMAT-PATH (accept branch 2) — `if path.name == ".junro":`
- check.py:127 — FORMAT-PATH (accept branch 1) — `elif (path / ".junro").is_dir():`
- check.py:128 — FORMAT-PATH — `heart = path / ".junro"`
- check.py:133 — FORMAT-PATH (wrong-form literal, RUNTIME) — "a directory with no .junro/ effort record"
- check.py:147 — FORMAT-PATH (the record read) — `json.loads((heart / "junro.json").read_text(encoding="utf-8"))`
- CLEAN in src (grep zero): judge.py, measure.py, __main__.py (read whole — the module form wraps command.main only), py.typed.

[tests/test_golden_battery.py — 36 lines]
- :9 — DOCSTRING-PROSE — "check_junro(store, task, config) return one verdict shape — a mapping"
- :12 — DOCSTRING-PROSE — "is a frozen dataclass whose presets are junro() (the dispatch preset,"
- :52 — API-SYMBOL — `from kepric_decomp import DecompConfig, check_junro, run_decomp` (the pinned import)
- :129, :130, :133, :148, :204, :226, :248, :285, :290, :301, :399, :441, :463, :486, :501, :505, :519, :520 — API-SYMBOL — eighteen DecompConfig.junro() call sites (pins 1, 2, 7, 8, 9, 10, 11, 12, the lane test, the determinism test)
- :388 — API-SYMBOL — `def test_pin_12_check_junro_never_writes_the_store_byte_proven(` — THE TEST'S OWN NAME carries the brand
- :396, :438, :460, :483 — API-SYMBOL — four check_junro call sites (pin 12's four tests)
- :360 — BATTERY-FIXTURE — the pinned EXPECTED_STORE_FORMS literal: "its .junro/ directory, or the junro.json file"
- :364 — BATTERY-FIXTURE — the pinned NEXT_ACTION_STORE_FORMS literal: "pass the effort directory, its .junro/ directory, or the junro.json file as the store"
- :372, :374 — BATTERY-FIXTURE — the store fixture's birth: `heart = effort / ".junro"`; `(heart / "junro.json").write_text(STORE_SHELL, encoding="utf-8")`
- :394 — BATTERY-FIXTURE — the three accept forms walked: `for store in (effort, effort / ".junro", effort / ".junro" / "junro.json"):`
- :433, :434 — BATTERY-FIXTURE — the wrong-form found literals: "a file that is not junro.json"; "a directory with no .junro/ effort record"
- :455, :457 — BATTERY-FIXTURE — the malformed-record fixture: `heart = effort / ".junro"`; `(heart / "junro.json").write_text("not json", encoding="utf-8")`
- :468 — BATTERY-FIXTURE — the exit-2 pinned literal: `assert sizing["expected"] == "a readable effort record (junro.json)"`

[fixtures/ — 14 lines; the 24 texts + README.md CLEAN, zero]
- run_gallery.py:73 — API-SYMBOL — `DecompConfig.junro()`
- run_gallery.py:74 — PRESET-NAME — `if row["preset"] == "junro"` — THE COUPLING STRING (the manifest's preset value ↔ the API preset)
- manifest.json:272, :320, :336, :368, :384, :416 — PRESET-NAME — `"preset": "junro",` at rows prompt-11, prompt-14, prompt-15, prompt-17, prompt-18, prompt-20 (the other 18 rows "plain"; the anatomy/band/note fields carry no junro)
- manifest.json:281, :329, :345, :377, :393, :425 — CLI-SURFACE — the same six rows' copy-paste commands carrying `--junro-cues` (e.g. :281 "python -m kepric_decomp --file fixtures/prompt-11-boundary-inline.txt --lane prompt --junro-cues")
- fixtures/README.md — CLEAN (read whole; its two taught commands :41/:46 carry no --junro-cues — the boundary example is prompt-10, a plain row). The 24 texts — CLEAN (grep zero).

[opencode.json — 13 lines, HARNESS-CONFIG, the emission's own surface at the root]
- :30, :67, :104, :141, :178, :215, :252, :292, :329, :366, :418, :455, :492 — the per-seat tool-permission grants, every one the identical line `"junro": "allow",` (13 seat blocks). Never a package surface by intent — but see §4: opencode.json is NOT in the ruled sdist-exclusion list (.plans/ .opencode/ .github/).

[The standing docs + build config — ALL CLEAN, grep-proven, zero]
- README.md (23 lines, read whole) — ZERO: the goal line :3 already generic ("reads the effort record but never writes a byte of it" — Q-release-identity's (d) confirmed first-hand). The docs unit's rewrite carries NO standing junro matches; the only junro the ruled README may ever carry is the FORMAT-NAMED-AS-FACT sentence (docs-gate: the store contract's three accept branches + what the effort record is).
- CONTINUATION.md (31 lines) — ZERO — standing prose, nothing to carry or stand.
- pyproject.toml (28 lines, read whole) — ZERO: [project]-less by ruling (:3-4 "NO [project] table by ruling"); NO entry points exist yet — the console script + [project] table compose at repack, AFTER the rename's timing (Q-release-identity: "the rename lands before repack"), so the entry points compose clean by construction. The pytest table carries only pythonpath = ["src"].
- AGENTS.md (4 lines — the goal line, generic), HUMAN.md (45), Makefile (43), LICENSE, .gitignore (223), uv.lock, .githooks/pre-commit, .env, .envrc — ZERO each.

§2 THE RENAME'S PRICED SURFACE — 58 brand lines, 7 files, five symbol groups (the format's 22 lines are NOT among them — §3):
(1) check_junro — 14 lines / 4 files: check.py:4, :91; __init__.py:6, :30, :34; command.py:37, :124; test_golden_battery.py:9, :52, :388, :396, :438, :460, :483. The public seam symbol — the one the consumers import (the question's own citation: hikari's sole import site names check_junro, the amendment-49 consumer contract). OUT-OF-TREE RIDERS, priced at the inversion per the question's design space (cited from the store's record, never hunted): hikari's import + call site; tane's own act's rider; seam cost ≈ zero per H7's meikai precedent.
(2) DecompConfig.junro() — 25 lines / 4 files: configure.py:7, :55, :56; __init__.py:5; command.py:121; test_golden_battery.py:12 + the eighteen call lines; run_gallery.py:73. THE NAMING-LAW TRAP at configure.py:56: the act-statement IS the definition ("Junro configures the dispatch preset — the cue-gated dialects on, the frozen ceiling unchanged") — the rename rewrites the act-statement first (the cued preset's generic subject), the symbol follows as its first word. The eighteen call sites are the battery's pins, not calluses — the rename is the battery's own spec-move (authored TO the battery).
(3) The preset-NAME string — 7 lines / 2 files: run_gallery.py:74 + manifest.json:272, :320, :336, :368, :384, :416. THE LOCKSTEP SUBTLETY: the manifest froze 2026-12-02 — "post-freeze edits ride rulings, never hands" (manifest.json:6) — the rename IS the checkpoint's ruling, so the six-row edit rides it by construction; but a PARTIAL rename (API only, manifest kept) is a measured break: run_gallery.py:74 falls to plain() for the six cued rows → counts fire 0, not 2/4/4/5/6/8 → six FLIPs, exit 1. The gallery (the drift instrument) is the tripwire; the census names the lockstep so the rename lands whole.
(4) The CLI flag --junro-cues — 7 lines / 2 files: command.py:79 (the flag; args.junro_cues at :121 renames with it) + manifest.json:281, :329, :345, :377, :393, :425 (the six copy-paste commands). The flag's help (:81), the parser description (:63 "The zero-dependency decomposition gate."), prog ("kepric_decomp"), and the usage-error doctrine (:50-54) carry NO junro — the flag name is the CLI's whole brand. A stale --junro-cues in the manifest after a flag rename = the stranger's copy-paste command exits 1 doctrine-shaped (unrecognized argument) — a teaching refusal, never silence, but a broken taught surface; the six commands rename in the same act.
(5) JunroArgumentParser — 5 lines / 1 file: command.py:27, :42, :43, :59, :61. Internal (no export; no CLI output names it — usage errors print the doctrine under prog kepric_decomp); zero riders beyond the file.
Per-file the 58: check.py 2, __init__.py 4, command.py 9, configure.py 3, test_golden_battery.py 26, run_gallery.py 2, manifest.json 12 (command.py:121 carries two groups, counted once).

§3 WHAT THE RENAME NEVER TOUCHES — the FORMAT inventory, separate (22 lines / 2 files), rename-immune by design: check.py — 12 lines: :6-7 (the docstring's format naming), :42, :45, :48 (the three RUNTIME refusal constants), :114, :125, :127, :128, :147 (the three accept branches + the record read), :120, :133 (the wrong-form literals). test_golden_battery.py — 10 lines: :360, :364 (the pinned store-form doctrine literals, byte-verbatim against check.py's), :372, :374 (the fixture store's birth), :394 (the three accept forms), :433, :434 (the wrong-form literals), :455, :457 (the malformed-record fixture), :468 (the exit-2 literal). THE FORMAT IS JUNRO'S (.junro/ heart, junro.json) — tane's live .junro/-dir form and hikari's effort-dir form (the question's own (c): "unchangeable without breaking the consumers"); the runtime strings naming it are format-truth, never brand-bleed — the docs owe the one FORMAT-NAMED-AS-FACT sentence and these literals stay. Also never touched: the 24 fixture texts, fixtures/README.md, README.md, CONTINUATION.md, pyproject.toml (the [project] table composes at repack, after the rename), AGENTS.md, HUMAN.md, Makefile, LICENSE, .gitignore, uv.lock, .githooks/, .env, .envrc, judge.py, measure.py, __main__.py, py.typed (zero each); the verdict field names (expected/found/next_action/exit_code/ok/lane/proposals); the exit law; the seam schema per H2 — a name change never touches the schema.

§4 THE SUBTLETY LIST — stranger vs family. A STRANGER SEES (the installed surface): (1) check_junro at the import surface — __all__, dir(), tab-complete (the wheel ships it); (2) DecompConfig.junro() — the preset pair, the docs' quickstart candidate (the README does not name it yet — the rename lands before the docs compose, so the ruled docs never carry it); (3) --junro-cues at --help; (4) the runtime store-form strings naming .junro//junro.json (the ruled keep — the format named as fact); (5) THE WHEEL/SDIST SPLIT — the wheel (src only) carries 18 brand lines (configure 3, __init__ 4, command 9, check 2); the sdist (ruled to carry tests/ + fixtures/) carries all 58 — the stranger's pip-installed truth is the 18; (6) JunroArgumentParser only in source/introspection — no CLI output names it; (7) the docstrings' claims at configure.py:56 and command.py:43 — "Junro configures…", "Junro's own argument parser" — prose that says the tool IS junro('s), read by anyone reading the source. ONLY THE FAMILY SEES: (1) the manifest's frozen-rows law (manifest.json:6) — the twelve manifest lines are post-freeze edits riding the ruling; (2) run_gallery.py:74's lockstep string — the partial-rename FLIP mode (six rows, exit 1), the drift instrument the tripwire; (3) the battery's own test name :388 — the spec's name carries the brand, edited in the same act per the authored-TO-the-battery law; (4) the naming-law trap at configure.py:56 — the act-statement first, the symbol its first word; (5) opencode.json's thirteen "junro": "allow" grants — the emission's own permission table at the ROOT: never a package surface by intent, but NOT in the ruled sdist-exclusion list (.plans/ .opencode/ .github/ — repack-gate condition 1) — THE CENSUS'S ONE BUILD-CONFIG FINDING: the repack's exclusion set must name opencode.json or the harness's grants ride the sdist; (6) .opencode/'s seat-prompt grant tables and standing-laws lines (excluded by the dispatch's law, matches observed, uncensused); (7) the store's own records at .plans/**/.junro/ — the format's home, internal by design; (8) the out-of-tree riders — hikari's sole import site + call (check_junro, the amendment-49 contract) and tane's heart-bridge (.junro/-dir) — cited from Q-release-identity's own text at the store, never hunted, priced at the inversion.

THE VERDICT, PRICED FOR THE RULING: the density gate is junro-free whole (confirmed first-hand: run_decomp, plain(), the CLI's density ask, judge.py/measure.py zero); the brand lives in exactly five symbol groups — 58 lines / 7 files in-tree, one consumer import site out-of-tree — and the format (22 lines, two files, the three accept branches + the runtime literals) is separate, kept, and named-as-fact by the ruling's own design. The rename's timing (before repack) makes the [project] table, the entry points, the CI, and the ruled docs compose clean by construction; the one build-config rider the census adds to the priced surface: opencode.json joins the sdist exclusions.
