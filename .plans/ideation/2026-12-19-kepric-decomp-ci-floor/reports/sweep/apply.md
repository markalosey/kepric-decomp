<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — sweep/apply

**Route:** ci-floor (composed) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-20T01:01:11Z |
| 2 | report | jikko | 2026-12-20T01:10:52Z |
## Reported by jikko — 2026-12-20T01:10:52Z

# THE CI-FLOOR SWEEP — APPLY (jikko, packet sweep/apply, effort ci-floor, question Q-ci-floor)

Dated 2026-12-19. Applied by jikko (実行 — execute) at the tree /Users/marklosey/projects/kepric/kepric-decomp. The sweep's input: tansa's census (packet sweep/census, four report parts; the standing projection at <store>/reports/sweep/census.md, read whole this turn — 203 lines, 26676 bytes, EOL LF). The tree's sub-floor set — the sweep's whole input: ci.yml:23's "3.11" matrix entry (consumed at ci.yml:29 — the failing battery leg) plus the stale sub-floor comment at ci.yml:2-3. Everything else in the tree stands at-floor, is absent, or carries no request (census §10).

## The applied diff, file-by-file — .github/workflows/ci.yml, the only file touched (3 lines changed: 2, 3, 23)

**Line 23 (the matrix, the failing leg's source):**

-        python-version: ["3.11", "3.12", "3.13"]
+        python-version: ["3.12", "3.13", "3.14"]

WHY: the "3.11" leg retired per the ruling at Q-ci-floor (the collaborator, ruled 2026-12-19; the ledger's UTC stamp 2026-12-20), verbatim: "Python 3.11 is retired — no support restore, no declaration move. The project's declaration stands: requires-python >=3.12, correct and untouched ... the declaration never moves to the requests." The "3.14" leg added per the ruled matrix {3.12-3.14} recorded at pyproject.toml:21-26's comment (re-baselined 2026-12-17) — the CI matrix mirrors the ruled matrix. The declaration (pyproject.toml:27, requires-python = ">=3.12") stands untouched; the request side moved.

**Lines 2-3 (the leading comment, the stale claim):**

-# push and PR to main; the matrix over the floor's pythons (3.11, 3.12, 3.13 —
-# requires-python >=3.11's own range, 3.13 the measured runtime) running the
+# push and PR to main; the matrix over the floor's pythons (3.12, 3.13, 3.14 —
+# requires-python >=3.12's own range, re-baselined 2026-12-17, 3.13 the measured runtime) running the

WHY: the comment named 3.11 a floor python and asserted "requires-python >=3.11" (census §1, row 3: SUB-FLOOR CLAIM), stale against pyproject.toml:27's actual ">=3.12". Moved to the ruled form: the matrix named (3.12, 3.13, 3.14 — mirroring line 23), the true floor named (requires-python >=3.12, re-baselined 2026-12-17 — the ruled-matrix cite at pyproject.toml:21-26), the "3.13 the measured runtime" clause preserved, the two-line structure preserved (the parenthetical spanning both lines, "running the" flowing into line 4).

## What was NOT touched (the dispatch's exclusions, held)

- pyproject.toml — requires-python (:27) stands; the classifiers (:33-42) stand (the 3.14-classifier question is the collaborator's release surface, out of scope).
- .github/workflows/release.yml — stands (3.13, at-floor; census §1: no sub-floor anywhere in release.yml). uv.lock — stands. The docs — stand (already at-floor; census §7).
- The store's .junro/ records — no byte touched; the dispatched evidence write there is refused (below).

## The read-back verdict (kaidoku raw, the file whole after the final apply)

.github/workflows/ci.yml — 52 lines, EOL LF, 1570 bytes (pre-sweep 1545; +25 = the "re-baselined 2026-12-17, " insertion at line 3):

- Line 23: `        python-version: ["3.12", "3.13", "3.14"]` — a valid YAML flow list (three quoted scalars), consumed unchanged at line 29's `uv sync --extra dev --python ${{ matrix.python-version }}`.
- Lines 2-3: both still open with `#` (still a comment); line 2 names the matrix (3.12, 3.13, 3.14 —, the em dash intact); line 3 names the true floor (requires-python >=3.12's own range, re-baselined 2026-12-17) with the "3.13 the measured runtime" clause and "running the" closing the parenthetical into line 4.
- Collateral: none — every other line byte-identical to the pre-sweep read (the census's own ci.yml read); lines 40/51 still `--python "3.13"` (at-floor); the uv pins still "0.9.5" at :28/:39/:50.

VERDICT: GREEN — both hunks at their stated locations, the matrix a valid YAML list, the comment still a comment, zero collateral.

## The evidence landing — BOTH dispatched files REFUSED at the patch lane (verbatim, never forced)

census.md and apply.md at .junro/evidence/Q-ci-floor/ — both REFUSED identically by the patch tool: "REFUSED — Expected: a mutable target — the store files are the friction/junro tools' governed surfaces (amendment 43: the stores are read, appended, and mutated ONLY through their owning governed surface) / Found: .../Q-ci-floor/{census.md,apply.md} is a governed store's backing file (a junro store heart member (under .junro/ — junro.json, packets.jsonl, the packets store included)) / Next-action: file friction through the friction tool's write; land junro records through the junro op family — patch refuses store files, the refusal IS the protection (zero bytes land) / REFUSED mid-apply — the transaction REVERSED; NO CHANGES LANDED". FR-MEM-0052's assumed workaround ("the convenor's patch lane persists these bytes there") is falsified at this tree. THIS report therefore rides the refusal's own Next-action lane — the sweep/apply packet's report event (this event). The census's bytes already lawfully live in the store: the sweep/census packet's four report events + the standing projection at <store>/reports/sweep/census.md. The evidence-file home stays empty (zero bytes landed).

## Findings fixed in-turn

1. The first ci.yml patch REFUSED at parse — hunk 2's header said -7,+7 but the body carried 8 pre/post lines (a context-line miscount); nothing landed (parse refuses before apply). Fixed: the corrected header (@@ -19,8 +19,8 @@) — applied clean.
2. The first applied comment (line 3) lacked the ruled "re-baselined 2026-12-17" clause — a transcription slip in the re-composed patch, caught by the dispatch's own read-back; fixed in-turn with a 1-hunk patch; verified at the final read-back.
3. The first census-copy patch call was truncated mid-JSON (Unknown operation: undefined — nothing landed); the re-landed copy REFUSED at the governed store (verbatim above — nothing landed, the transaction reversed).
4. The apply.md attempt first REFUSED at parse (the create hunk's header said +46, the body carried 55 lines — my count error); fixed in-turn; the corrected attempt then REFUSED at the governed store (the same protection, first-hand for the second file).
5. The first packet-report call REFUSED on store ambiguity (the ambient walk-up found the sibling stores kepric-clarity and kepric-input); fixed with the explicit store path (this store).

## Provenance

jikko (実行 — execute), packet sweep/apply, effort ci-floor, question Q-ci-floor; the mutations at patch (unified diff, strict semantics — every refusal honored, never forced); the reads at kaidoku raw (the tree's true bytes); the friction FR-MEM-0053 (the evidence-lane block, filed this turn). 2026-12-19 (the ledger's UTC stamps read 2026-12-20). The tree is the truth; this report points at it.
