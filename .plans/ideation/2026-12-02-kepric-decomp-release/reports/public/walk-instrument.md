<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — public/walk-instrument

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-03T01:11:30Z |
| 2 | report | jikko | 2026-12-03T01:17:33Z |
## Reported by jikko — 2026-12-03T01:17:33Z

THE STANDING WALK INSTRUMENT BORN, THE RECORD HOME'S STRAYS DEAD — jikko (public/walk-instrument, 2026-12-02; amendment 73 read first-hand at the store's .junro/junro.json, moho's block read first-hand at reports/public/walk.md, tansa's ordered frame at reports/public/walk-extract.md)

THE ACT, LANDED — one dispatch, one patch fired as three sections, with one stumble named: the FIRST apply reported "APPLIED — 2 file(s)" — the birth (scripts/walk.sh) and the engine-commit-message.txt deletion landed, but the MIDDLE section (the walk-script.sh deletion) was absent from the apply report AND from the disk (no refusal, no finding — the section silently not applied). Per the patch law the file was re-read first-hand (unchanged, 85 lines, byte-identical to the supplied removal side) and the deletion re-fired as its own single-section patch in the same sitting — landed. The act is whole; the stumble is finding 1 below.

1. scripts/walk.sh BORN (106 lines) — the standing instrument, version-agnostic, self-contained, the log self-written. THE SHAPE, section by section:
- THE HEADER (lines 2-6, the five-line comment block): what it is (the walk-gates-the-tag instrument — the blind walk fired at the installed wheel; moho's fifteen invocations verbatim, the report the source, tansa's extraction the ordered frame), what it needs (uv on PATH + the built wheel at dist/, installed by glob), where the log lands (dist/walk-log.txt, the log self-written).
- THE LOG SELF-WRITTEN (lines 8-9): mkdir -p dist (the log's home guaranteed even at a failed precondition — dist/ gitignored at .gitignore:13, the walk log riding the build home) then the dispatch's exact line: exec > >(tee dist/walk-log.txt) 2>&1 — the collaborator's ONE COMMAND (bash scripts/walk.sh) carries no redirect, no paste.
- THE NO-ABORT (line 11): set +e, commented — the stumbles' exit 1/2 are the tested shapes, never script failures.
- THE SHA HELPER (lines 13-19): record_sha256() — sha256sum with a shasum -a 256 fallback (the standing instrument's darwin/linux portability; amendment 72's stray was shasum-only).
- THE SETUP (lines 21-40): rm -rf /tmp/kepric-decomp-walk + uv venv (the fresh throwaway venv each run), uv pip install --python /tmp/kepric-decomp-walk/bin/python dist/kepric_decomp-*.whl (THE GLOB — version-agnostic, surviving 0.2+; today it matches exactly kepric_decomp-0.1.0-py3-none-any.whl), the PATH export to that venv, then moho's throwaway ground VERBATIM (the two mkdirs at their absolute-path bytes + the junro.json heredoc birth), BIRTH_SHA captured at birth.
- MOHO'S BLOCK (lines 42-95): the fifteen invocations + the file birth, each ask followed by its [exit N] marker line — ASK 1a/1b (the thin text at both forms), ASK 2 (the fat numbered text, the multi-line quote), ASK 3a/3b/3c (the three accept branches), the six stumbles (4a the hyphen; 4b the flag form; 4c the unreadable file; 4d the wrong-form store; 4e fired twice — cues off then on; 4f the apply-all floor).
- THE CLOSE (lines 97-106): END_SHA (the record's sha256 again), the byte-proof line (identical → "[byte-proof: identical — the check never wrote the store]"; DRIFT otherwise), the final line "=== THE WALK FIRED WHOLE ===".

2. .plans/state/walk-script.sh DELETED (amendment 72's misplaced instrument, 85 lines — superseded by this birth).
3. .plans/state/engine-commit-message.txt DELETED (the one-time commit-payload file, 13 lines — its commit landed long ago).
.plans/state now carries ONLY friction-ledger.jsonl (the tree's junro store) — the record home clean.

THE READ-BACK (the greps, fired at my seat — the pairs identical, walk.sh line ↔ walk.md line; the report's 4-space code-block indent the only difference, presentation never bytes):
- The fifteen invocation pairs: 1a walk.sh:43 ↔ walk.md:41; 1b :47 ↔ :45; ASK 2 :51-54 ↔ :60-63; 3a :58 ↔ :75; 3b :62 ↔ :79; 3c :66 ↔ :83; 4a :70 ↔ :94; 4b :74 ↔ :100; 4c :78 ↔ :106; 4d :82 ↔ :112; 4e first :86 ↔ :120; 4e second :90 ↔ :121; 4f :94 ↔ :127 — all byte-identical (grep receipts: 19 command-line matches at walk.sh, 21 at walk.md — the report's two extra being ASK 2's standalone composed text, which tansa's own equivalence note prices byte-identical to the quoted command).
- The setup pairs: the mkdirs walk.sh:28-29 ↔ walk.md:20-21 (moho's absolute-path bytes — amendment 72's stray had recomposed them relative after a cd; the report's own lines restored as the source); the heredoc birth walk.sh:30 ↔ walk-extract.md:31 (tansa's frame byte-matched; walk.md:23 names the path); the JSON walk.sh:31-37 ↔ walk-extract.md:32-38 = walk.md:25-31 minus the report's indent — the birth's bytes moho's own.
- The presence checks, all green at the read: THE GLOB present (walk.sh:24, dist/kepric_decomp-*.whl); THE TEE present (walk.sh:9, dist/walk-log.txt); THE BYTE-PROOF present (walk.sh:97-104); THE NO-ABORT present (walk.sh:11, set +e); the final line present (walk.sh:106).
- The two strays GONE: .plans/state read — one entry, friction-ledger.jsonl; both stray paths absent.

THE FINDINGS (named, never silently absorbed):
1. THE PATCH TOOL'S THREE-SECTION STUMBLE: the middle section of a three-section diff (a deletion flanked by a birth and another deletion) was silently not applied — no refusal, no finding, the section absent from the apply report; the disk was the truth that named it. The single-section re-fire landed clean. A candidate for the coordinator's pricing at the ledger (the tool's diff parser possibly blind to a middle section); NOT filed as a friction entry at my seat — named here first-hand for the ruling party's pricing.
2. THE SCRIPT'S BASH SYNTAX: UNTESTED HERE — no shell at this seat (the no-shell law; bash -n cannot run). The runtime word is the ruling party's ONE COMMAND: bash scripts/walk.sh (fired at the tree root — the script resolves dist/ relative to the firing cwd, the family's precedent).
3. THE MULTI-WHEEL EDGE: the glob installs every dist/kepric_decomp-*.whl — today exactly one (the tar.gz never matched by *.whl). If wheels ever accumulate at dist/, uv's resolution names it loudly in the log; the fresh-build discipline at tag time keeps one. Named, not engineered around.
4. THE TEE'S MICRO-RACE: bash does not reap the process-substitution tee at the script's exit — in practice the log's final bytes flush within microseconds; the ruling party reads the log after the command returns. Named, priced at the runtime word.
5. The friction ledger's historical entry (its line 18) cites .plans/state/engine-commit-message.txt as the engine land's interim — an append-only historical record, never a live dependency; the deletion invalidates nothing (verified: no live reference to either stray outside the record home — only the ledger's history and the store's own amendments).

WHAT WAS NOT DONE (honest): the walk itself NOT fired (the firing is the ruling party's one command — the walk-gates-the-tag law's own lane); no git (no commit, no tag — the ruling party's hands); the script's syntax untested here (finding 2); no friction entry filed unilaterally (finding 1 named in this report for the coordinator's pricing).
