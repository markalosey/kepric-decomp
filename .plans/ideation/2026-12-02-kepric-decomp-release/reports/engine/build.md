<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — engine/build

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T15:09:45Z |
| 2 | report | jikko | 2026-12-02T15:55:39Z |
## Reported by jikko — 2026-12-02T15:55:39Z

# jikko report — packet engine/build: THE ENGINE BORN, src/kepric_decomp/ WHOLE

## The resumed session's inventory (named first, honestly)

The PRIOR session landed NOTHING: src/ absent, no pytest table, the packet ledger carrying only the dispatch. The resumed session's own reads measured the empty tree first (glob src/** → zero; pyproject → the birth tool legs alone), then completed the act whole this sitting. Two patch refusals preceded the landing (a hunk-count miscount — my counting, never content; and two parameter truncations split into smaller patches); the findings below name everything else.

## The modules born (seven + the marker, paths, line counts, act-statements)

- `src/kepric_decomp/__init__.py` — 37 lines — the seam: "Expose the public seam the battery pins…" — exports DecompConfig / run_decomp / check_junro, __version__ = "0.1.0" at exactly this ONE site (grep-verified: one match).
- `src/kepric_decomp/configure.py` — 57 lines — "Configure the gate's presets…" — DecompConfig, frozen dataclass (max_p=2, dispatch_cues=False, lane Literal["task","prompt"]="task"); plain() = the bare constructor (the battery's naming-law act-statement carried verbatim as its docstring); junro() flips the cues only.
- `src/kepric_decomp/measure.py` — 153 lines — "Measure the work items a dispatch text bundles — the grammar" — the four dialects, Inventory(count, dialects) + render() (the found line).
- `src/kepric_decomp/judge.py` — 110 lines — "Judge the measured inventory against the frozen ceiling…" — resolve() (kwarg > config > preset, validated: unknown key or wrong type raises TypeError, the preset never mutated) + run_decomp() (the three verdicts: prompt-lane pass, task-lane refuse, task-lane pass).
- `src/kepric_decomp/check.py` — 166 lines — "Check the store…" — check_junro(): the three accept branches, the wrong-form/exit-2 refusals, _collect_proposals() (compose/<id>, structure order), read-only by construction.
- `src/kepric_decomp/command.py` — 135 lines — "Command the console…" — JunroArgumentParser (error() → doctrine on stderr, SystemExit(1)); main(): the text/file density ask, the --store form; the file-read failure exits 2 doctrine-shaped; no env-var defaults anywhere.
- `src/kepric_decomp/__main__.py` — 26 lines — "Run the module form…" — python -m kepric_decomp (the console-script entry lands at repack).
- `src/kepric_decomp/py.typed` — the PEP 561 marker, inside the package.
- `pyproject.toml` — +[tool.pytest.ini_options] pythonpath = ["src"] (the green's path, a TOOL table; NO [project] table born — the repack stage's act).

## The seam's final shape

`DecompConfig` frozen (setattr refuses FrozenInstanceError; == by fields; presets plain()/junro()); `run_decomp(text, config=None, **overrides)` → dict[str, object] carrying expected / found / next_action / exit_code / ok / lane; `check_junro(store, task, config=None, **overrides)` → the same + proposals (present on every store-resolved verdict, pass and refuse; absent on the wrong-form and exit-2 refusals — the never-set-fields law). The lane field rides every verdict (the resolved config's lane). Both entry points schema-compatible per H2; the prompt tier measures never refuses (exit 0, the consumer-policy teaching line).

## The grammar as implemented (Q-release-grammar's ruling, the contract whole)

CUELESS: numbered lines (line-start `N.`/`N)`); patch/task/leg headers (line-start `PATCH N —`/`TASK-N[a-z]?`/`LEG N —`, em/en/hyphen separators, the header title the item) — the census's measured misses recognized. CUE-GATED (dispatch_cues only): inline `(N)` markers (text between markers, non-empty); the apply-all declaration (`apply all N items`, digits or the word map two→twenty) — floors the COUNT at N (no synthetic padding: the true named items cited — pin 8's 6-count/4-named shape); the named items ride the citation only when no enumerated dialect already carries the true items (the densest-true-items law; no double-count shards). NO synthetic floors anywhere; semicolon prose grounds to the empty inventory (no clause dialect exists); no dedup (the O(n²) death absent); multi-dialect found lines join the dialect names with " and ". Found-line format: "{n} work items counted from {dialects}: {items}" (items "; "-joined, verbatim); the zero case: "0 work items counted (no list dialects counted)" — matching the battery's inline literals byte-for-byte (read back first-hand at judge.py/measure.py).

## The seven composition choices, resolved (from my battery report)

1. Mapping verdicts at both entry points ✓ (dict[str, object]; + ok; the config optional → the plain default). 2. The found-line format ✓ (public dialect words: numbered lines / inline markers / the apply-all declaration / patch-task-leg headers). 3. The cue split ✓ (numbered + headers cueless; inline + apply-all cued — pin 7's law composed to the whole cued apparatus). 4. Single imperative + no-dialect prose ground to empty ✓ (no verb list anywhere). 5. The store split ✓ (wrong FORM → exit 1 path-free; accepted form + unreadable record → exit 2 fail-open; a JSON-valid non-mapping record also exits 2 — composed, unpinned). 6. proposals = compose/<id> in structure order ✓. 7. The prompt lane never refuses by default ✓ (any consumer veto is a separate named act per H11).

## The read-back (the second ask) — findings and fixes

- Every battery import resolves: pyright's kepric_decomp share (65 of the red's 74) DIED at the landing (the type verdict's first-hand proof; no extraPaths needed — the include set resolved the src layout).
- The ten pins walked against the engine's behavior (the traceability map: pins 1/9 → configure.py:45-47; 2/3/4/10 → measure.py cueless arms + judge.py:90-110; 7/8 → measure.py:137-152; 11 → judge.py:44-62 + the frozen dataclass; 12 → check.py:104-166; the lane test → judge.py:81-89; determinism → pure functions, no clock).
- THE DEATHS ABSENT (grep over src/, zero matches except the docstring prose naming the law): no os.environ/getenv/from_env (the config the only source), no network/LLM imports, no DEFINITIONS/EXAMPLES/TASK artifacts, no solutions axis, no tau/confidence, no typo lexicon, no verb list (the _WORD_NUMBERS map is the apply-all dialect's own parsing data, never a verb lexicon), no banner chrome, no dedup, no internal jargon, no bare friction-handle citations, no never-set fields (proposals set only when read), latency_ms exiled (zero matches), __version__ at exactly one site, SystemExit only in the CLI with INT codes (1/2/main()) — the seam raises none.
- PYRIGHT STRICT over src/: ZERO errors (the engine clean). Over tests/: 9 remain, ALL outside the engine's bytes — 8 pytest-environment (import pytest + MonkeyPatch/delenv/setenv/raises Unknowns: pytest ABSENT at this [project]-less tree's env — the dev-legs rider, the battery-gate's blocked-finding class, the repack one-act's cure) + 1 STRUCTURAL at the battery's own :119 (_assert_doctrine returns an isinstance-narrowed dict[Unknown, Unknown] against its declared dict[str, object] — authored and battery-gate-verified in exactly this state; the cure is a one-line battery edit the ROUTE must rule, never this seat's unilateral call while the battery is the composed spec). The red's 74 → 9, the engine's share zero; both remainder classes named, never absorbed, never suppressed.
- RUFF: clean (`uv run ruff check .` → All checks passed!) — zero suppressions (no type-ignore, no noqa — grep-verified zero).
- Fixed same-turn (the same-turn law): my own 11 pyright findings — the first land's 8 in check.py (isinstance-narrowing of Any → Unknown propagation in the record walk) and the first fix's 3 (declared-type captures still poisoned by narrowed values); the cure: no narrowing at the boundary — the collector walks inside a try (Any flows; a malformed member stops the collection at what was read, never a crash) and the record gate tests mapping-ness via hasattr(record, "get") (exact for JSON-parsed values). Plus one hunk-depth refusal (context lines at the wrong indentation — my diff's error, the file pristine).

## Left open (honestly)

- THE GREEN RUN is the gate's act — no shell at this seat fires pytest (and pytest is absent at this tree until the repack dev legs): kensho verifies the battery's fifteen tests green at the engine; the runtime word prices at the engine-gate.
- The 9 tests/-side typecheck errors (two classes, named above) — the typecheck leg over tests/ rides the dev legs (repack's one-act) and the route's ruling on the battery's :119 one-liner.
- The corpus re-fire (the grammar's grade over the 1,664 + 1,542 events) is the refire unit's act — the dialect set as implemented is ready for it.
- The CLI's console-script entry point lands at repack ([project] — never this act); the module form (python -m kepric_decomp) is born whole.
- Zero store writes, zero git, no cycle-generated files touched; the old package at kepric-clarity read never (the no-poisoning law held by construction — every byte new prose).
