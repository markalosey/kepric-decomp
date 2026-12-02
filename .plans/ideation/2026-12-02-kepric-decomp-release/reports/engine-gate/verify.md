<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — engine-gate/verify

**Route:** kepric-decomp-release (executing) | **Events:** 4 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T15:56:40Z |
| 2 | report | kensho | 2026-12-02T16:02:42Z |
| 3 | result | shinko | 2026-12-02T16:03:40Z |
| 4 | report | kensho | 2026-12-02T16:09:44Z |
## Reported by kensho — 2026-12-02T16:02:42Z

# kensho report — packet engine-gate/verify: THE ENGINE-GATE'S VERIFICATION LEG

Seat: kensho (verify). Date: 2026-12-02. Subject: src/kepric_decomp/ (seven modules + py.typed, every line read first-hand) + the pyproject's [tool.pytest.ini_options] pythonpath = ["src"] tool table + tests/test_golden_battery.py (the composed spec, 520 lines, read whole) + jikko's report (reports/engine/build.md — read and treated as a CLAIM; every leg re-priced at this seat's own instruments: read whole-file, grep the literal scans, glob the inventories, lint check + lint typecheck, the test run attempt). No shell, no git; this report's filing is the seat's only write.

## THE COMPOSED CONDITIONS — QUOTED VERBATIM (the store's route record, .junro/junro.json, the gates map, "engine-gate", type assessment, lines 19-28 — read first-hand; ALL six quoted so hyoka's leg composes from the same read)

1. "the engine implements Q-scope's CORE whole at zero dependencies: the density gate run_decomp, the store-aware check_junro (the three accept branches — the effort dir, the .junro/ dir, the junro.json file; doctrine-shaped refusals for every other form, never SystemExit(prose)), the presets (env-proof; \"meikai\" renamed to a public word; kwarg > config > preset with frozen-dataclass immutability), the CLI (no bare env-var defaults; the JunroArgumentParser form), py.typed present, the import surface light (kensho verifies)"
2. "the seam schema-compatible per H2: the four consumed fields' names/shapes (expected/found/next_action/exit_code) + the exit-code semantics unchanged — the found content deliberately changed per the found-line law; the lane field (task | prompt) in the verdict body (kensho verifies)"
3. "THE DEATHS whole, verified surface by surface: no LLM lane, no DEFINITIONS artifact, no exit-2 emit-fail lane, no solutions axis, no τ arithmetic, no typo lexicon, no hardcoded verb list, no banner chrome, no O(n²) dedup, no from_env twelve-var surface, no internal jargon, no bare friction-handle citations, no never-set sidecar fields, ONE dynamic version source, latency_ms exiled (kensho verifies)"
4. "the golden battery GREEN at the engine (all ten pins), the check never writes the store byte-proven, the determinism law held (same inputs → same bytes) (kensho verifies)"
5. "the new grammar authored per the re-earning contract + Q-release-grammar's ruling: the family's real list dialects recognized as lists (numbered lines, inline (1)(2)(3), PATCH N — / TASK-N / LEG N — headers, apply-all-N), items counted never prose shards, no synthetic floors (hyoka assesses)"
6. "the no-poisoning floor green over the engine's whole source: no byte-match, no old strings, the literal scan (hyoka assesses)"

Conditions 1-4 are kensho's to verify; 5-6 are hyoka's to assess — this report's first-hand evidence stands for the gate's assessor.

## THE VERDICTS

### Condition 1 — PASS (every leg first-hand, path:line)

- **run_decomp**: judge.py:65-110 — `run_decomp(text, config=None, **overrides)`, the verdict a mapping.
- **check_junro's three accept branches**: check.py:113-115 (a file named junro.json → heart = its parent), :125-126 (a directory named .junro → heart = itself), :127-128 (a directory carrying .junro/ → heart = that .junro). Doctrine-shaped refusals for every other form: :105-112 (a path that does not exist), :116-123 (a file that is not junro.json), :129-136 (a directory with no .junro/ effort record), :137-144 (neither file nor directory) — every one exit 1, Expected/Found/Next-action, the wrong form named in path-free literals. **Never SystemExit(prose)**: grep SystemExit over src/ → exactly three CODE sites, all CLI-side, all INT-coded — command.py:56 (SystemExit(1) AFTER the doctrine is written to stderr :49-55), command.py:110 (SystemExit(2) after the doctrine :105-109), __main__.py:26 (SystemExit(main())); the SEAM (judge/check) raises none; the fourth grep match is __init__.py:14's docstring prose naming the law.
- **The presets env-proof**: zero env reads anywhere (grep environ|getenv|from_env|import os|os\. over src/ → five matches, ALL docstring prose naming the law: command.py:8, measure.py:19, __init__.py:18, judge.py:20, configure.py:9 — zero code). **"meikai" renamed to a public word**: grep "meikai" over src/ → ZERO matches — the public word is plain() (configure.py:49-52), the rename whole. **kwarg > config > preset with frozen-dataclass immutability**: judge.py:44-62 (resolve: the allowlist :52, the type gates :54-61 — unknown key or wrongly-typed value raises TypeError — dataclasses.replace :62, the preset never mutated); configure.py:35 @dataclass(frozen=True) — a mutation attempt refuses FrozenInstanceError.
- **The CLI**: no bare env-var defaults (zero env reads; --file/--store default None at command.py:68-74; text nargs="*" :65-67 — the old TEXT/FILE/TASK/STORE env defaults dead); the JunroArgumentParser form (command.py:42-56): error() writes the three-line doctrine to stderr then raises SystemExit(1) — usage errors exit 1 doctrine-shaped, never argparse's exit-2 prose.
- **py.typed present**: src/kepric_decomp/py.typed (read; the PEP 561 marker inside the package).
- **The import surface light**: importing the seam (kepric_decomp) pulls exactly json, pathlib, typing, dataclasses, re (__init__ :30-32 → check :33-38 → judge :32-35 → measure :32-33 → configure :31-32) — five stdlib modules; the CLI's argparse/sys/collections.abc load only at the CLI form (command is NOT imported by __init__ — the FR-MEM-0168 class priced).
- **Zero dependencies**: the full import enumeration (grep ^import|^from over src/ → 25 matches) — re, dataclasses, typing (Literal/Any/NoReturn), json, pathlib, argparse, sys, collections.abc + the package's own five relative imports. ZERO third-party names.

### Condition 2 — PASS (the seam schema-compatible per H2)

- **The four consumed fields**: every verdict the engine returns carries expected / found / next_action / exit_code — judge.py:82-89 (prompt lane), :91-102 (task refuse), :103-110 (task pass); check.py:65-72 (_build_refusal) and :164-165 (the store-resolved verdict, run_decomp's + proposals). The battery's DOCTRINE_KEYS (tests/:93) = exactly these four + lane — all five enforced by _assert_doctrine on every verdict it touches.
- **Exit-code semantics unchanged**: 0 pass / 1 density refusal / 2 the check's own operational failure (judge.py:86/:99/:107; check.py:111/:122/:135/:142/:154/:162).
- **The found content deliberately changed per the found-line law**: measure.py:76-86 — "{n} work items counted from {dialects}: {items}" (the true items "; "-joined), the zero case "0 work items counted (no list dialects counted)"; grep "subject|bundled" over src/ → ZERO — the old "N subjects bundled" wording appears nowhere.
- **The lane field in the verdict body**: every return dict carries "lane" (judge.py:88/:101/:109; check.py:71 — the resolved config's lane).
- **The battery's imports resolve against the engine's bytes** (leg a): tests/:52 `from kepric_decomp import DecompConfig, check_junro, run_decomp` — __init__.py:30-32 imports exactly those three members from their owning modules, __all__ :34. The TYPE-TIER proof at my own run: pyright over the include set returns ZERO kepric_decomp errors (the red's reportMissingImports at :52 is dead — only pytest's :50 import remains missing); no extraPaths needed. The RUNTIME resolution rides the pytest lane (owed — Condition 4 below).

### Condition 3 — PASS (THE DEATHS, surface by surface — every grep named, the prose exceptions named)

The literal scans over src/kepric_decomp/ (the census's named dead surfaces, read first-hand at the birth store):

- **No LLM lane**: grep llm|LLM|model|openai|anthropic|requests|urllib|socket|http → ZERO.
- **No DEFINITIONS artifact**: grep DEFINITIONS|EXAMPLES|definitions → ZERO.
- **No exit-2 emit-fail lane**: grep "emit" → ZERO; exit 2 exists ONLY as the check's operational fail-open (check.py:146-163, the unreadable/non-mapping record) — the ruled exit law, never the old emit-fail verb.
- **No solutions axis**: grep "solution" → ZERO.
- **No τ arithmetic**: grep tau|τ|confidence → ZERO (no scores, no thresholds, no constants).
- **No typo lexicon**: grep typo|frontmatter|paragaph|inconsistent|unclear|heading style → ZERO (the old defect lexicon whole, the literal misspelling included, absent).
- **No hardcoded verb list**: grep Restrict|Shrink|Land|Chase|Probe|Ensure|Implement → ZERO (the census's pattern.py:12-16 list — 17 alternatives labeled 15-verb); the engine's only enumerations: the override allowlist ("max_p","dispatch_cues","lane", judge.py:52), the lane pair ("task","prompt", judge.py:60 + command.py:85), and _WORD_NUMBERS (measure.py:46-66 — the apply-all dialect's own word-number parsing data two→twenty, never a verb lexicon).
- **No banner chrome**: grep FAT|THIN|under-decomposed|constructed from → ZERO (the old _BANNER_LINES vocabulary absent).
- **No O(n²) dedup**: grep dedup|seen = → ZERO (no dedup anywhere; each dialect counted in one pass).
- **No from_env twelve-var surface**: grep DECOMP_|MEIKAI_|ASI_|LOCAL_TAU → ZERO — the twelve env names (census §5 item 14) appear nowhere; the five environ-adjacent prose matches named at Condition 1 (the docstrings naming the env-proof law).
- **No internal jargon**: grep "Stream 22|MVI|Keich|D1|D4|s22|onto_kg|e32|e36" → ZERO.
- **No bare friction-handle citations**: grep "FR-" → ZERO.
- **No never-set sidecar fields**: every verdict field is set at construction (judge's three dicts; check's _build_refusal :65-72); proposals is set exactly when the record is read (check.py:165 — on every store-resolved verdict, pass and refuse) and absent on the wrong-form/exit-2 refusals per the composed contract — a field never declared-then-unset.
- **ONE dynamic version source**: grep __version__ over src/ → exactly ONE site, __init__.py:37 `__version__ = "0.1.0"`; pyproject.toml (read whole, 26 lines) carries NO version key (no [project] table — the repack stage's act) — no hand-synced second source.
- **latency_ms exiled**: grep "latency" → ZERO.

The docstring-prose exceptions, named per the dispatch's law: the five "no environment variable is ever read" docstring lines (command.py:8, measure.py:19, __init__.py:18, judge.py:20, configure.py:9) and __init__.py:14's "never SystemExit(prose)" — prose naming the laws, never code.

### Condition 4 — the static legs PASS first-hand; THE RUN LEG UN-FIRED at this seat's runtime — FAIL AS COMPOSED, the gate rides blocked on the finding (the battery-gate's precedent shape, never a stain)

- **THE RUN**: this seat's test instrument (test one tests/test_golden_battery.py) returned verbatim: `warning: No requires-python value found in the workspace. Defaulting to >=3.13.` (twice) + `error: Failed to spawn: pytest` + `Caused by: No such file or directory (os error 2)`. pytest is ABSENT at the [project]-less tree — the same measured state as the battery-gate's Finding 1 (the route's own record: "pytest absent at the [project]-less tree is measured — moho's probe"). The battery's GREEN at the engine is therefore NOT demonstrated at the runtime at this seat — the runtime's word is the runtime's, never faked. THE LANE IS OWED AND NAMED: the ruling party's ephemeral uv command (`uv run --with pytest pytest tests/` — the battery-gate's ruled precedent, its runtime word recorded in the store's amendment), expected GREEN — fifteen tests, every pinned literal walked and byte-matched at the engine's code below — the outcome to be read and priced at the store. Until then the gate rides blocked on this finding.
- **The static legs, first-hand**: the ten pins traceable (the map below); the check never writes the store at the code tier — grep .write|write_text|write_bytes|open( over src/ → exactly TWO sites, both the CLI's stderr doctrine (command.py:49, :105); check.py contains NO write verb (read whole — read_text only, :147); the byte-proof itself (pin 12's hash-tree) rides the pytest lane; **the determinism law at the code tier**: grep time|random|datetime|clock|uuid → the only matches are prose ("every time", "one at a time" — judge.py:96 inside the next_action doctrine literal); the engine is pure functions of (text, config) — no clock, no randomness, no env — same inputs → same bytes; the battery's test_same_inputs_same_verdict (tests/:517-520) pins it at the run.

## THE TEN PINS — TRACEABLE AT THE ENGINE'S CODE (the walk, path:line)

- **Pin 1 (MAX_P=2 the frozen ceiling)**: configure.py:45 (max_p: int = 2), :50-52 (plain = the bare constructor), :54-57 (junro flips cues only); judge.py:76-79 (the expected line "at most 2 work items per dispatch (the policy ceiling, max_p=2)"), :90 (count > max_p), :103-110 (the pass branch); measure.py:124-127 (numbered lines counted cuelessly).
- **Pin 2 (numbered-list density → veto, doctrine-shaped)**: measure.py:37 (_NUMBERED), :124-127, :76-86 (render); judge.py:91-102 (exit 1, the full doctrine).
- **Pin 3 (single imperative → pass at plain)**: measure.py:117-153 (no dialect matched → empty inventory), :80-81 (the zero render); judge.py:103-110, :37 (_NEXT_ACTION_PASS).
- **Pin 4 (prose without dialects grounds to empty)**: the semicolon clauses are mid-line prose — _NUMBERED needs line-start digits (measure.py:37), _HEADERS needs PATCH/TASK/LEG line heads (:38-41), the cued pair gated off at plain (:138) → count 0 → pass (judge.py:103-110). No clause/shard dialect exists.
- **Pin 7 (inline lists count only under cues)**: measure.py:138 (the cue gate), :139-142 (inline markers), :42 (_INLINE); the cued refusal at judge.py:91-102; the uncued pass at :103-110.
- **Pin 8 (apply-all-N floors the count at N)**: measure.py:43 (_APPLY_ALL), :143-144 (the floor), :89-96 (_convert_word), :46-66 (the word map), :146-152 (the floor applied; the named items via :99-114 _collect_named_items — the true items cited, never synthetic padding), :151-152 (floor > total → total = floor).
- **Pin 9 (cues off by default on plain)**: configure.py:45-47 (the defaults: max_p 2, dispatch_cues False, lane task), :50-52, :54-57; judge.py:50 (config None → DecompConfig() — the bare call IS plain).
- **Pin 10 (explicit config env-proof)**: the whole engine — zero env reads (the greps above); judge.py:74-75 (resolve → measure, pure); no os import anywhere (the enumeration).
- **Pin 11 (kwarg > config > preset, presets frozen)**: judge.py:44-62 (resolve — the kwarg replaces via dataclasses.replace over the config, the preset untouched); configure.py:35 (frozen — setattr refuses FrozenInstanceError).
- **Pin 12 (the check never writes the store; the three accept branches; the wrong forms; the exit-2 lane)**: check.py:91-166 whole — :104-144 (the accept/refuse lattice), :146-163 (the exit-2 fail-open: unreadable or non-mapping record), :75-88 (_collect_proposals — compose/<id> in structure order), :164-165 (the verdict + proposals); zero write calls (the grep above). The battery's fixture (STORE_SHELL, tests/:325-349) yields exactly ["compose/build/pins", "compose/build/engine", "compose/build/refire"] (:415-419).
- **The lane test (per H11)**: judge.py:81-89 (the prompt branch — exit 0, ok True, lane "prompt", _NEXT_ACTION_PROMPT :38-41), the found identical to the task lane's (the same measurement).
- **Determinism**: pure functions, no clock/randomness/env (the greps); tests/:517-520 pins it at the run.

## THE NINE TESTS-SIDE ERRORS — PRICED (my own typecheck, verbatim)

`uvx pyright` (the tree's [tool.pyright] include = ["src", "tests"], typeCheckingMode strict) →

```
/Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:50:8 - error: Import "pytest" could not be resolved (reportMissingImports)
/Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:119:12 - error: Return type, "dict[Unknown, Unknown]", is partially unknown (reportUnknownVariableType)
/Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:280:5 - error: Type of parameter "monkeypatch" is unknown (reportUnknownParameterType)
/Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:280:18 - error: Type of "MonkeyPatch" is unknown (reportUnknownMemberType)
/Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:283:9 - error: Type of "delenv" is unknown (reportUnknownMemberType)
/Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:286:9 - error: "setenv" is unknown (reportUnknownMemberType)
/Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:287:5 - error: Type of "setenv" is unknown (reportUnknownMemberType)
/Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:288:5 - error: Type of "setenv" is unknown (reportUnknownMemberType)
/Users/marklosey/projects/kepric/kepric-decomp/tests/test_golden_battery.py:318:10 - error: Type of "raises" is unknown (reportUnknownMemberType)
9 errors, 0 warnings, 0 informations
```
(stderr: `make: *** [typecheck] Error 1` — no src-does-not-exist complaint; the include set resolved src/, which contributed ZERO errors.)

- **jikko's claim verified at my own wrapper**: pyright strict over src/ → ZERO errors (the engine clean); over tests/ → exactly NINE, in exactly the two named classes.
- **The 8 pytest-environment** (:50, :280×2, :283, :286, :287, :288, :318): pytest's types absent at this [project]-less tree's environment — the dev-legs rider (the repack one-act's cure), the battery-gate's blocked-finding class. Neither absorbed nor suppressed.
- **The 1 structural at :119 — the exact shape at my read**: the line is `return verdict` — the last line of `_assert_doctrine(verdict: object) -> dict[str, object]` (declared tests/:114); the bare-dict isinstance narrow at :116 (`assert isinstance(verdict, dict)`) types the value dict[Unknown, Unknown]; pyright strict refuses the partially-unknown return against the declared dict[str, object] (reportUnknownVariableType at :119:12). **The one-line cure jikko priced**: a one-line battery edit at :119 making the return's type fully known (an explicit dict[str, object]-typed capture, or a typing.cast — the battery carries no cast import today; a type-ignore is barred by the zero-suppression law, and grep noqa|ignore|suppress|cast over src/ returns ZERO — the engine itself is suppression-free). The byte is GATE-VERIFIED SPEC (the battery-gate's condition 1 PASS covers the 520 lines as authored; the battery is the composed spec) — the edit is the ROUTE's ruling, never a seat's unilateral call. Priced OPEN.

## THE OTHER LEGS THE DISPATCH PRICED

- **(d) The found-line format byte-matching the battery's inline literals**: walked at the code — FOUND_EMPTY (tests/:99) = measure.py:81 byte-for-byte; pin 1's pass found (tests/:135-138) and pin 2's refusal found (:153-158) = measure.py:86's render over _NUMBERED's captures byte-for-byte; pin 7's cued found (:208-211) = render over _INLINE's captures; pin 8's "6 work items counted from the apply-all declaration: the parser split; the resolver guard; the exit-code merge; the coverage sweep" (:230-234) = the floor 6 over four true named items (measure.py:146-152 + :99-114); the expected/next_action trio (tests/:95-111) = judge.py:37-41, :76-79, :94-98; the store-form doctrine trio (tests/:357-365, :467-472) = check.py:40-53; the wrong-form found literals (tests/:430-434) = check.py:109/:120/:133. The multi-dialect " and " join (measure.py:82) is composed but unpinned by the battery — the corpus re-fire grades it.
- **(e) The CLI's exit law**: usage errors exit 1 doctrine-shaped (command.py:47-56 — the JunroArgumentParser.error() writes Expected/Found/Next-action to stderr then SystemExit(1), never argparse's exit-2 prose); the file-read failure exits 2 doctrine-shaped (:104-110); the verdict's exit code returned with an int guard (:131-135); __main__.py:26 (SystemExit(main())); no env-var defaults (the greps above).
- **(f) py.typed present** (read) **and __version__ at exactly one site** (grep over src/ → __init__.py:37 alone; pyproject carries no version).
- **(g) The 0/0/0 legs**: ruff at my own wrapper — `uv run ruff check .` → `All checks passed!` (zero findings, zero suppressions); pyright strict over src/ → zero errors (above); the nine tests/-side errors priced in the two named classes (above). The tests-side typecheck bar rides the dev legs + the :119 ruling.
- **(h) The zero-dependency law**: the import enumeration (above) — stdlib only, no third-party name.
- **(i) The no-poisoning floor at the engine (the literal scan, the battery-gate's form)**: every named old string grepped over src/ → ZERO matches: "N subjects bundled" (subject|bundled); the artifact names (DEFINITIONS|EXAMPLES|definitions); the old fixture names (FAT_ASK|THIN_ASK|CASE_00|TWO_ITEM); the banner chrome (FAT|THIN|under-decomposed|constructed from); the defect lexicon (typo|frontmatter|paragaph|inconsistent|unclear|heading style); the internal jargon (Stream 22|MVI|Keich|D1|D4|s22|onto_kg|e32|e36); the calibration provenance (e32|e36); the old __all__ surface (DEFAULT_MAX_P|DecompVerdict|LocalDecompResult|apply_rules|attach_decomp|count_inventory|dispatch_list_prior|emit_inventory|user_preamble|llm_enabled|load_packet|packet_from_request|run_local_decomp|save_packet|CUSTOM_KEY|local_gate); the old env surface (DECOMP_|MEIKAI_|ASI_|LOCAL_TAU); the tau/confidence/latency vocabulary; "meikai" itself. **The read wall named**: the old tree at kepric-clarity sits outside this seat's read grant (the external-directory read refused — measured, the permission denial verbatim in this session's instrument log; the battery-gate's Finding 4's same wall) — the byte-match leg of the floor is therefore priced at the literal scan + the authored-fresh reads (every engine line read this sitting: new prose throughout), never at a byte-level comparison of the old tree. Condition 6 is hyoka's to assess; this scan stands as the evidence.

## THE INSTRUMENTS' VERBATIM OUTPUTS (this seat's own runs)

- ruff (lint check): `uv run ruff check .` → `All checks passed!`
- pyright (lint typecheck): `uvx pyright` → the nine errors quoted above + `9 errors, 0 warnings, 0 informations` + stderr `make: *** [typecheck] Error 1`
- pytest (test one tests/test_golden_battery.py): the spawn refusal quoted at Condition 4
- jikko's line-count claims, re-measured at whole-file reads: __init__.py 37 ✓, configure.py 57 ✓, measure.py 153 ✓, judge.py 110 ✓, check.py 166 ✓, command.py 135 ✓, __main__.py 26 ✓ — all exact; the pyproject's [tool.pytest.ini_options] pythonpath = ["src"] tool table present (pyproject.toml:21-26) with NO [project] table (the repack stage's act, per ruling).

## FINDINGS NAMED (data, never stains)

1. **THE GREEN RUN OWED** (Condition 4's run leg): pytest absent at the [project]-less tree — the spawn refusal verbatim; the lane named (the ruling party's ephemeral `uv run --with pytest pytest tests/`, the battery-gate's ruled precedent); the gate rides blocked until the runtime word is delivered and priced at the store. The construction evidence (the pins' walk, the byte-matched literals, the type-tier seam resolution) makes the green the expected outcome — never the claimed one.
2. **The :119 cure ruling owed to the route** (the nine's structural one): the one-line battery edit jikko priced, named at its exact shape above; the byte is gate-verified spec — the route rules, never a seat.
3. **A pytest cache residue at tests/__pycache__/test_golden_battery.cpython-313-pytest-9.2.0.pyc** (glob tests/**): a pytest 9.2.0 collection reached this tree's battery at some point (the battery-gate's recorded ephemeral red run is the known candidate); a .pyc carries NO outcome evidence — it prices nothing about the green; named so the gate's owner knows the artifact exists (untracked cache; a future green run would reuse it).
4. **The read wall at kepric-clarity** (measured, quoted at leg (i)): the byte-match leg's honest limit at this seat's instruments.
5. **jikko's report accuracy, re-read whole**: every leg verified — the line counts, the modules' act-statements (the five-field docstrings present in all seven), the seam's final shape, the grammar-as-implemented description, the deaths claims (all reproduced by my greps), pyright's src/-zero (reproduced), the nine's two classes (reproduced exactly — 8+1, and the arithmetic 65+9=74 corroborates the red's share), ruff clean (reproduced), the seven composition choices (all verified at the code), the found-line format (byte-matched), the left-open items (all honestly named). NO discrepancies found at this re-read.

## THE GATE'S STATE

Conditions 1, 2, 3: PASS at first-hand instruments. Condition 4: the static legs PASS (the ten pins traced, the check-never-writer at the code tier, determinism at the code tier); the RUN leg UN-FIRED at this seat's runtime — FAIL AS COMPOSED, **THE GATE RIDES BLOCKED on Finding 1** until the ephemeral run's word is priced at the store (the battery-gate's precedent: the blocked state is the tree's missing runner, never the engine's defect — the engine's bytes satisfy every composed surface this seat can reach). Conditions 5-6 are hyoka's; this report's first-hand evidence (the traceability map, the literal scans, the read wall's limit) stands for the assessor.

## LEFT OPEN (honestly)

- The GREEN RUN (Finding 1's cure): the ruling party's ephemeral uv command at the gate, or the dev legs at the repack one-act (suisen's caveat — by then the run is the battery's first GREEN); the outcome read and priced at the store.
- The :119 one-line cure: the route's ruling (a gate-verified spec byte).
- The 8 pytest-environment typecheck errors: the dev legs (repack's one-act) — the battery-gate's blocked-finding class.
- The CLI's console-script entry point: repack's act ([project] — never this unit); the module form (python -m kepric_decomp) born whole.
- hyoka's legs: condition 5 (the grammar per the contract — evidence: measure.py:37-44 the four dialects, items counted never shards, no synthetic floors: the apply-all floors the count at its named N with the true items cited) and condition 6 (the floor over the engine's source — evidence: the literal scans above, zero matches across every named old string).
- The corpus re-fire (the grammar's grade over the 1,664 + 1,542 events): the refire unit's act; the multi-dialect join composed, unpinned by the battery.
## Reported by kensho — 2026-12-02T16:09:44Z

# kensho report — packet engine-gate/verify (the resumed continuation): THE DELTAS — THE BLOCK DISSOLVED, THE CURE RE-MEASURED

Seat: kensho (verify), the same packet's resumed session. Date: 2026-12-02. The prior leg's report (this packet, filed first) left the gate blocked on ONE finding (Condition 4's run leg un-fired — pytest absent at the [project]-less tree) and named the :119 cure ruling in flight. Both have been paid at the records; this report prices THE DELTAS ONLY at this seat's own instruments — the prior leg's measurements stand as filed (append-only; nothing re-derived). jikko's cure report (reports/battery/cure.md) read and treated as a claim; every delta re-measured first-hand: read (the two amendments at the store's route record; the battery's cure region and tail fresh from disk), lint typecheck + lint check (my own wrapper), grep (the literal map, the suppression scan). No shell, no git; this report's filing is the seat's only write.

## (a) THE GREEN RUN WEIGHED AGAINST THE PRIOR FINDING — THE RUNTIME VERDICT PAID, THE BLOCK DISSOLVED

The store's route record carries the two amendments verbatim, read first-hand (junro.json, the amendments container, lines 442-449):

- **Amendment 43 (THE CURE RULED, the collaborator)**: "the golden battery's verdict-helper at tests/test_golden_battery.py:119 carries one structural pyright error (the bare-dict isinstance narrow producing dict[Unknown, Unknown] against the declared dict[str, object]); the ONE-LINE CURE — a type annotation, behavior-identical, the ten pins and every expected shape untouched — RULED TO LAND NOW (the battery is the gate-verified spec; the edit rides this ruling, never a unilateral hand)." — with the landing and the re-verify lanes named in the ruling itself.
- **Amendment 44 (THE GREEN RUN DELIVERED, the ruling party's shell — the engine-gate's condition-4 run leg paid, the ephemeral lane again)**: verbatim, quoted whole: "uv run --with pytest pytest tests/ — collected 15 items — tests/test_golden_battery.py ............... [100%] — 15 passed in 0.03s". The amendment names it "THE ENGINE-GATE'S RUNTIME WORD: the golden battery GREEN against the born engine at the runtime — the ten live pins, the H11 lane tests, the determinism test, all passing; the red run's ModuleNotFoundError (amendment 37) dissolved at src/kepric_decomp/'s birth."

**Weighed against the prior finding**: the prior leg's Finding 1 demanded exactly this — the runtime's word on the battery against the engine, never a faked expectation. The word is delivered by the ruled lane (the ruling party's ephemeral uv command, the battery-gate's precedent; this seat's own instrument had measured the spawn refusal and named the lane). **15 collected, 15 passed, [100%]** — the count matches the battery's composition exactly (nine pin tests + four pin-12 tests + the H11 lane test + the determinism test = fifteen, every `def test_` confirmed present by name this leg at the grep below). **The prior leg's blocked finding is CURED; Condition 4's run leg is PAID at the runtime.**

**The run fired pre-cure — the cure's behavior-identity priced at MY reads, not jikko's claim alone**: the cure region re-read fresh from disk (tests/test_golden_battery.py:108-152): :114 the helper's signature `def _assert_doctrine(verdict: object) -> dict[str, object]:` as born; :116 the isinstance assert as born; :117-118 the DOCTRINE_KEYS loop as born (":118 `assert key in verdict, f\"the verdict body must carry {key!r}\"` stands as born" — jikko's claim, verified byte-true); :119-120 the cure itself: `mapping: dict[str, object] = verdict` / `return mapping`. The identity is airtight at Python semantics, stronger than a claim: per PEP 526, an annotation on a LOCAL variable inside a function body is NOT evaluated at runtime — the annotation is inert; the assignment binds the SAME object; the return carries the SAME dict. No new import, no cast, no suppression (the scan below: zero). The green run's word therefore extends to the post-cure bytes at the runtime tier by construction — and the one post-cure runtime word at the gate's close remains OWED per amendment 44's own text ("the :119 cure (amendment 43, behavior-identical — a type annotation) rides its own re-verify at the type tier plus one post-cure runtime word at the gate's close") — named open below, never faked.

## (b) THE STRUCTURAL CLASS RE-MEASURED AT MY OWN WRAPPER — 9 → 8 CONFIRMED, THE :119 ERROR GONE

`uvx pyright` (the tree's [tool.pyright] include = ["src", "tests"], strict) — this seat's verbatim output:

```
tests/test_golden_battery.py:50:8 - error: Import "pytest" could not be resolved (reportMissingImports)
tests/test_golden_battery.py:281:5 - error: Type of parameter "monkeypatch" is unknown (reportUnknownParameterType)
tests/test_golden_battery.py:281:18 - error: Type of "MonkeyPatch" is unknown (reportUnknownMemberType)
tests/test_golden_battery.py:284:9 - error: Type of "delenv" is unknown (reportUnknownMemberType)
tests/test_golden_battery.py:287:9 - error: Type of "setenv" is unknown (reportUnknownMemberType)
tests/test_golden_battery.py:288:5 - error: Type of "setenv" is unknown (reportUnknownMemberType)
tests/test_golden_battery.py:289:5 - error: Type of "setenv" is unknown (reportUnknownMemberType)
tests/test_golden_battery.py:319:10 - error: Type of "raises" is unknown (reportUnknownMemberType)
8 errors, 0 warnings, 0 informations
```
(stderr: `make: *** [typecheck] Error 1` — the eight ride repack's dev legs, outside the engine's bytes.)

- **The structural class GONE**: the :119 reportUnknownVariableType error is ABSENT — the annotation at :119 makes the return's type fully known; pyright's complaint at the helper dissolves.
- **Exactly jikko's claim (9 → 8), reproduced**: the eight remaining are ALL the pytest-environment class — the import at :50:8 plus seven Unknown-member errors, their line numbers shifted +1 EXACTLY as the inserted line predicts (the prior leg's :280:5/:280:18/:283:9/:286:9/:287:5/:288:5/:318:10 → now :281:5/:281:18/:284:9/:287:9/:288:5/:289:5/:319:10).
- **ZERO errors over src/** — no src/ line in the output at all; the engine's type-clean share stands.

## (c) THE PINS' LITERALS AT THEIR +1 OFFSETS — BYTE-IDENTICAL, THE MAP VERIFIED

The grep map over the battery (this leg), compared line-by-line against the prior leg's whole-file read:

- **Above the cure (unchanged, as the inserted line at :119 predicts)**: EXPECTED_CEILING_TWO :95 (assignment; string :96), FOUND_EMPTY :99 — `"0 work items counted (no list dialects counted)"` byte-identical, NEXT_ACTION_PASS :101, NEXT_ACTION_REFUSE_TWO :103 (string :104), NEXT_ACTION_PROMPT_LANE :108 (string :109).
- **Below the cure (+1, byte-identical text at every site)**: the pin-1 pass found :137 `"2 work items counted from numbered lines: "` (was :136); pin 2's refusal found :155 and pin 12's check-side found :410 `"3 work items counted from numbered lines: "` (were :154/:409); pin 7's cued found :210 `"3 work items counted from inline markers: "` (was :209); pin 8's :232 `"6 work items counted from the apply-all declaration: "` (was :231); EXPECTED_STORE_FORMS :358 (was :357), NEXT_ACTION_STORE_FORMS :363 (was :362); the proposals triple :417-419 `compose/build/pins` / `compose/build/engine` / `compose/build/refire` (was :416-418).
- **All fifteen test functions present by name, each at +1 below the cure**: pin 1 :126, pin 2 :146, pin 3 :166, pin 4 :181, pin 7 :197, pin 8 :219, pin 9 :242, pin 10 :280, pin 11 :300, pin 12's four :388/:424/:451/:477, the lane test :499, the determinism test :518 — the count FIFTEEN, matching the green run's "collected 15 items" exactly.
- **The tail re-read fresh (:498-521)**: the lane test's assertions (:503-512) and the determinism test (:518-521) byte-identical at +1; the file ends at **521 lines** (the read instrument: "End of file — total 521 lines") — 520 → 521, EXACTLY the one inserted line, nothing else moved.

## (d) RUFF CLEAN — RE-RUN AT MY OWN WRAPPER

`uv run ruff check .` → `All checks passed!` — zero findings. **Zero suppressions over the battery** (grep noqa|type: ignore|# type|cast over tests/ → ZERO matches): the cure is a declared type, never a suppression — the zero-findings bar held through the edit.

## THE GATE'S CONDITIONS 1-4 — NOW STANDING WHOLE

- **Condition 1 (the engine implements Q-scope's CORE whole at zero dependencies)** — the prior leg: PASS, first-hand at every surface. No delta touches the engine's bytes: src/kepric_decomp/ is UNCHANGED by the cure and the run (this leg's typecheck returns zero src/ errors — the same clean share; ruff clean over the whole tree).
- **Condition 2 (the seam schema-compatible per H2)** — the prior leg: PASS. The green run adds the runtime-tier confirmation: the fifteen tests' seam imports and verdict-shape assertions all passed at the runtime.
- **Condition 3 (THE DEATHS whole)** — the prior leg: PASS, surface by surface. No delta touches the engine's bytes; the deaths stand.
- **Condition 4 (the battery GREEN at the engine, the check never writes the store byte-proven, the determinism law held)** — the prior leg: the static legs PASS, the run leg UN-FIRED (the gate blocked). **This delta: the run leg PAID at the runtime (amendment 44's verbatim word, 15/15 green); the blocked finding CURED.** The check-never-writer law is now RUNTIME-PROVEN (pin 12's four byte-proof tests among the fifteen passed — the hash-tree before/after asserted green at the runtime); the determinism law runtime-proven (test_same_inputs_same_verdict passed). **Condition 4: PASS.**

Conditions 5-6 remain hyoka's to assess; the prior leg's evidence (the traceability map, the literal scans, the read wall's limit) plus this leg's literal map stand for the assessor.

## FINDINGS NAMED (data, never stains)

1. **The one post-cure runtime word OWED at the gate's close** (amendment 44's own composition): the green run fired on the pre-cure battery; the cure's behavior-identity is priced at this seat's reads (PEP 526 inertness + the byte-identical literals + the unchanged engine), so the green extends by construction — but the amendment composes its own closing word ("one post-cure runtime word at the gate's close"), the same ephemeral lane. Named open; the ruling party's hand, never this seat's fake.
2. **jikko's cure report accuracy, re-read whole**: every claim verified at this seat's instruments — the before/after lines exact, the count 9 → 8 exact, the +1 line-number predictions exact, the "no new import, no cast, no suppression" exact, the 520 → 521 exact, the pins' literal map exact. NO discrepancies.

## LEFT OPEN (honestly)

- The post-cure runtime word at the gate's close (Finding 1) — the ephemeral lane, the ruling party's hand.
- The 8 pytest-environment typecheck errors — repack's dev legs (the one-act's named riders), unchanged in class and count.
- hyoka's conditions 5-6 (the grammar per the contract; the no-poisoning floor over the engine's source) — the assessor's legs; this packet's evidence stands.
- The corpus re-fire (the refire unit's act) — unchanged.

## THE GATE'S STATE

The prior leg's blocked finding is CURED at the runtime word (amendment 44, 15/15 green); the ruled cure is re-measured whole at this seat's own instruments (the structural class gone, 9 → 8; the literals byte-identical at +1; ruff clean; zero suppressions). **Engine-gate conditions 1-4: ALL PASS** (the prior leg's first-hand measurements + these deltas). The gate's close waits on hyoka's conditions 5-6 and the one post-cure runtime word named owed at the gate's close per amendment 44 — never this seat's unilateral declaration of the whole.
