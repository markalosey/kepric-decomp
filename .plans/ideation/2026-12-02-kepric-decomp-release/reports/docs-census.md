<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — docs-census

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-11T12:44:45Z |
| 2 | report | tansa | 2026-12-11T12:51:42Z |
## Reported by tansa — 2026-12-11T12:51:42Z

# THE PRE-RELEASE DOCS CENSUS (packet docs-census, 2026-12-11)

[Filed by the convenor from the member's verbatim return — shinko. Every count second-read.]

**The 0.2.0 engine truth, anchored first:** the cue-gated fork arm at measure.py:278; the cluster dialect "the unresolved choice" (measure.py:290) with the two state lexicons (_OFFLOAD_PHRASES :54-57, _RESOLUTION_MARKERS :59-67); the purity veto (judge.py:146-155); advisory in every verdict branch (judge.py:144/:154/:168/:177); __version__ = "0.2.0" (__init__.py:41); 37 battery tests.

## The surface table

| Surface | Grade | The stale / owed |
|---|---|---|
| README.md | **STALE** | dialect table :42-47 — the fifth dialect (the unresolved choice) absent; cues bullet :50 — the cluster dialect unnamed; exit law :52 — the purity refusal class absent from the exit-1 enumeration; verdict mapping :87 + worked example :94-97 — six keys shown, 0.2.0 returns seven (advisory); corpus count :119/:123/:154 — "twenty-four" vs **30 texts on disk** (9 task-tier); curation claim :121 — "names every deviation" false at 30; speed :160-165 — the basis is the birth profile's §7 (the OLD PACKAGE's 3,206-fire corpus), re-prices off the refire's timing receipt. **ABSENT:** the version story (no 0.2.0 section, no CHANGELOG); **ABSENT:** the purity section — a whole refusal class taught nowhere user-facing |
| fixtures/README.md | **STALE** | :3 "Twenty-four texts" (truth: 30 — 9 task, 21 prompt); :58-59 "all twenty-four texts"; **ABSENT:** the s-series teaching (the choice-resolution states) |
| fixtures/manifest.json | **SPLIT** | the fixtures array CURRENT — 30 rows, the s-series present (:452, :458). The corpus block STALE: :4 "n": 24; :6 status; :9 exit_law "no corpus row expects a refusal" vs task-s1 :455 expected_exit_code 1; :16-45 allocation "3 task + 21 prompt = 24". Curation :47-58 — the ten-entry named-approximation law held at 24, not extended to the six s-rows |
| fixtures/run_gallery.py | **STALE AND BROKEN** | :22 "the 24 texts" (30); **:79 + :83 — the would-bounce predicate (count > ceiling) cannot model the purity veto: task-s1 FLIPS by construction** (count 1==1 ✓, exit 1==1 ✓, fired_bounce 1 > 2 False ≠ expected true) — the corpus's acceptance instrument breaks at its own new-law row |
| __init__.py docstring | **STALE** | :7-9 the seam shape (advisory absent); :24-31 provenance ends at 0.1.1 — the 0.2.0 line absent while :41 carries 0.2.0 |
| measure.py docstring | **STALE** | :4-11 Purpose teaches the 0.1.x grammar — the cluster dialect, the resolution rule, the lexicons all absent; :25-33 provenance ends 2026-12-02 (the measure() docstring :249-253 IS current) |
| judge.py docstring | **STALE** | :6-8 the verdict shape (advisory absent); :13-16 Refuses-when names only the count-over-ceiling — the purity arm absent; :26-29 provenance ends 2026-12-02 |
| check.py docstring | CURRENT | five fields held; minor: the advisory riding the accepted verdict unnamed; the seam note — check.py's local refusals (:65-72) carry no advisory while judge.py's every branch does |
| configure.py docstring | CURRENT | unchanged by 0.2.0 |
| command.py (CLI) | **STALE (in part)** | --cues help :79-82 true-but-incomplete — the flag now arms the purity refusal, untaught; **the version's render ABSENT — no --version at command.py or __main__.py; 0.2.0 unreachable from the CLI** |
| __main__.py | CURRENT | — |
| .github/workflows/ci.yml | CURRENT | battery matrix 3.11/3.12/3.13 + ruff + pyright; the walk deselected by design |
| .github/workflows/release.yml | CURRENT | build → wheel-test → trusted-publisher OIDC publish → GitHub release; tag-gated v*; the walk-gates-the-tag law named :2-3 |
| LICENSE | CURRENT | MIT, (c) 2026 Mark A Losey |
| CONTRIBUTING.md | **ABSENT** | no file at root — named |
| CHANGELOG.md | **ABSENT** | the version story's home — nothing on disk tells the 0.1.0 → 0.1.1 → 0.2.0 story |
| pyproject.toml [project] | CURRENT | description, readme, classifiers, dynamic version ✓; urls Homepage-only (Issues/Changelog URLs minor-owed); the lean law held |
| dist/ | **ABSENT (0.2.0)** | only 0.1.0/0.1.1 artifacts — the 0.2.0 build not yet made |
| test_golden_battery.py docstring | **STALE** | :4-5 "the ten live measured behaviors" — 37 tests on disk; the in-code header :559-567 carries the four rulings, the module docstring does not; :36-48 provenance ends 2026-12-02 |
| test_walk.py | STALE (ask set) | the asks are the 0.1.x set — the purity-refusal ask ABSENT (owed at the 0.2.0 walk) |
| CONTINUATION.md | STALE (by design) | the 0.1.0-era release shape; :31 self-declares the staleness; the 0.2.0 rider not landed |
| AGENTS.md / HUMAN.md | HARNESS / OUT OF SCOPE | outside the user-facing debt |
| docs/ dir | ABSENT | none at root; PyPI renders README — nothing owed |

## The census's one-line shape

**The engine is 0.2.0; every teaching surface still teaches 0.1.x — the purity veto, the advisory field, and the cluster dialect are documented nowhere user-facing, the corpus counts twenty-four against thirty texts on disk, the speed claim prices the old engine's corpus, and the gallery's own runner — the corpus's acceptance instrument — flips at the one row that pins the new law.**

## Second-read (every count verified twice)

30 texts on disk = 30 manifest rows vs corpus block "n": 24; 37 battery test functions twice-counted; the s1-flip derived from the text's grammar (an either-cluster with a live or-partner and "your design choice" in-sentence → count 1, purity exit 1; the runner's fired_bounce reads False against expected true); the README's three quoted rows match the manifest exactly (the quotes current, the framing stale); the speed basis traced to the birth profile's §7 (the old package's wired corpus); the .md census: five files repo-wide.
