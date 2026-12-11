<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — inventory-sweep

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-10T18:57:55Z |
| 2 | report | tansa | 2026-12-10T19:12:57Z |
## Reported by tansa — 2026-12-10T19:12:57Z

# THE UNION INVENTORY — 91 stores swept through the junro channel (2026-12-10)

[Filed by the convenor from the member's verbatim return — shinko]

**Read-back recount complete — five of five match the table, zero discrepancies.** All sums carry calculate traces.

**Provenance.** Map read from disk: `.junro/evidence/Q-release-disjunction/store-inventory.md` (88 hikari heart paths, 36 worktree + 52 main). Instrument: `junro query status` + `junro query packets` (bare enumeration), two reads per store — 182 primary calls over 91 stores, plus a 5-store read-back re-pull; every sum through `calculate` (traces in-session). READ-ONLY held: query ops and file reads only, nothing written. The channel was wall-independent as measured: hikari's worktree hearts, hikari's main hearts, and all three local stores served.

**Path legends.** `WT` = `/Users/marklosey/projects/kepric/hikari/.worktrees/tool-ambiguity-reduction` · `MAIN` = `/Users/marklosey/projects/kepric/hikari` · all worktree `.plans` rows live at `WT/.plans/ideation/<suffix>/.junro`, all main rows at `MAIN/.plans/ideation/<suffix>/.junro`.

## Grand totals — the corpus's TRUE denominators through the channel

| Denominator | Value |
|---|---|
| **Live stores** | **55** (35 worktree hearts + 17 main-only + 3 local) |
| **Total packets** (enumerated at live hearts) | **1,022** |
| **Total dispatch texts** (dispatch events) | **1,464** |
| **Total prompt bytes** (volume projection) | **2,687,765 B** (≈ 2.69 MB) |

Prompt bytes are measured on 841 packets; **181 packets carry `prompt_bytes: null`** (dispatch events predating the prompt-bytes measurement, which went live during the report-projector era) — the totals are projections, the text pulls are Stage 2.

## Band subtotals

| Band | Live stores | Packets | Dispatches | Prompt bytes |
|---|---|---|---|---|
| Worktree (35 live + 1 not-a-store) | 35 | **830** | **1,209** | **2,011,257** |
| Main (17 live; 32 refused twins + 3 served twins deduped) | 17 | **95** | **158** | **422,669** |
| Local side | 3 | **97** | **97** | **253,839** |
| **Union** | **55** | **1,022** | **1,464** | **2,687,765** |

## The worktree band (36 hearts, swept first)

| # | Store id | Path (suffix under `WT`) | Liveness | Route status | Pkts | Disp | Prompt B | null-era pkts |
|---|---|---|---|---|---|---|---|---|
| 1 | — | `.junro` (worktree root heart) | **NOT A STORE** (engine refusal, verbatim below) | — | 0 | 0 | 0 | — |
| 2 | temporality-vintage | `.plans/ideation/2026-11-14-temporality-vintage` | live | done | 89 | 90 | 93,165 | 26 |
| 3 | wide-acquisition | `.plans/ideation/2026-11-08-wide-acquisition` | live | composed | **204** | **355** | **843,552** | 0 |
| 4 | absorption-trigger-fix | `.plans/ideation/2026-10-29-absorption-trigger-fix` | live | done | 5 | 6 | 15,336 | 0 |
| 5 | universal-report-op | `.plans/ideation/2026-11-21-universal-report-op` | live | done | 15 | 20 | 58,439 | 2 |
| 6 | friction-triage | `.plans/ideation/2026-11-30-friction-triage` | live | done | 2 | 2 | 3,656 | 0 |
| 7 | macro-expansion | `.plans/ideation/2026-11-12-macro-expansion` | live | done | 25 | 58 | 135,737 | 0 |
| 8 | michigan-first-dataset-evaluation | `.plans/ideation/2026-10-31-michigan-first-dataset-evaluation` | live | done | 14 | 76 | 44,902 | 0 |
| 9 | execution-surface-cure | `.plans/ideation/2026-11-01-execution-surface-cure` | live | composed | 8 | 25 | 12,513 | 0 |
| 10 | explicit-pin | `.plans/ideation/2026-10-28-explicit-pin` | live | composed | 2 | 2 | 5,196 | 0 |
| 11 | national-ingestion | `.plans/ideation/2026-11-04-national-ingestion` | live | done | 46 | 77 | 106,755 | 0 |
| 12 | production-redeploy | `.plans/ideation/2026-10-28-production-redeploy` | live | done | 7 | 7 | 32,314 | 0 |
| 13 | r3-register-revision | `.plans/ideation/2026-10-28-r3-register-revision` | live | done | 3 | 3 | 17,460 | 0 |
| 14 | baseline-repair | `.plans/ideation/2026-10-28-baseline-repair` | live | done | 2 | 3 | 11,362 | 0 |
| 15 | census-execution | `.plans/ideation/tool-ambiguity-reduction/system-cleanup` | live | checkpoint | 61 | 63 | 6,155 | 58 |
| 16 | junro-tool | `.plans/ideation/tool-ambiguity-reduction/opencode-generation/junro-tool` | live | done | 10 | 12 | 0 | 10 |
| 17 | content-system | `.plans/ideation/tool-ambiguity-reduction/plan-execution/junro` | live | done | 50 | 51 | 0 | 50 |
| 18 | clarity-battery-visual-replay | `.plans/ideation/noesis-presentation-prep/junro-visual-replay` | live | composed | 1 | 1 | 0 | 1 |
| 19 | cure-arc-retro | `.plans/ideation/2026-10-28-cure-arc-retro` | live | composed | 1 | 1 | 6,444 | 0 |
| 20 | api-mcp-surface-cure | `.plans/ideation/2026-10-26-api-mcp-surface-cure` | live | done | 27 | 34 | 111,727 | 0 |
| 21 | calculate-expansion | `.plans/ideation/2026-11-24-calculate-expansion` | live | executing | 60 | 62 | 68,316 | 18 |
| 22 | mecs-unit-retirement | `.plans/ideation/2026-10-31-mecs-unit-retirement` | live | done | 5 | 5 | 7,974 | 0 |
| 23 | deploy-bank-repin | `.plans/ideation/2026-12-01-deploy-bank-repin` | live | done | 3 | 3 | 11,598 | 0 |
| 24 | corrective-actions | `.plans/ideation/2026-10-28-corrective-actions` | live | done | 26 | 36 | 40,296 | 0 |
| 25 | deploy-validation | `.plans/ideation/2026-11-03-deploy-validation` | live | composed | 5 | 6 | 24,791 | 0 |
| 26 | disk-management | `.plans/ideation/2026-11-21-disk-management` | live | done | 37 | 37 | 44,948 | 0 |
| 27 | vitals-extraction | `.plans/ideation/2026-10-01-vitals-extraction` | live | composed | 3 | 3 | 2,428 | 0 |
| 28 | r1-r3-completions | `.plans/ideation/2026-10-27-r1-r3-completions` | live | done | 2 | 2 | 12,061 | 0 |
| 29 | calculate-consumption | `.plans/ideation/2026-11-29-calculate-consumption` | live | done | 11 | 19 | 17,577 | 0 |
| 30 | new-data-exposure | `.plans/ideation/2026-11-03-new-data-exposure` | live | done | 19 | 26 | 50,835 | 0 |
| 31 | junro-upgrades | `.plans/ideation/2026-12-03-junro-upgrades` | live | done | 25 | 42 | 72,990 | 0 |
| 32 | mayo-clinic-presentation | `.plans/ideation/2026-09-30-mayo-clinic` | live | composed | 12 | 14 | 0 | 12 |
| 33 | ouncemcp-evaluation | `.plans/ideation/2026-11-28-ouncemcp-evaluation` | live | done | 18 | 23 | 39,901 | 0 |
| 34 | report-projector | `.plans/ideation/2026-11-21-report-projector` | live | done | 7 | 7 | 8,059 | 0 |
| 35 | decomp-inversion | `.plans/ideation/2026-12-03-decomp-inversion` | live | done | 14 | 14 | 77,042 | 0 |
| 36 | binding-unification | `.plans/ideation/2026-11-11-binding-unification` | live | done | 11 | 24 | 27,728 | 0 |

## The main band — the 17 main-only live stores

| # | Store id | Path suffix | Liveness | Route status | Pkts | Disp | Prompt B |
|---|---|---|---|---|---|---|---|
| 1 | brave-web-engine | `2026-12-10-brave-web-engine` (born today — the youngest) | live | composed | 12 | 21 | 65,193 |
| 2 | l4-operational-runtime | `2026-12-08-l4-operational-runtime` | live | done | 4 | 4 | 23,901 |
| 3 | l7-fused-vocabulary | `2026-12-06-l7-fused-vocabulary` | live | done | 4 | 4 | 25,041 |
| 4 | l8-ui-delivery | `2026-12-07-l8-ui-delivery` | live | done | 4 | 4 | 30,387 |
| 5 | l1-persistence | `2026-12-07-l1-persistence` | live | done | 4 | 4 | 23,018 |
| 6 | l11-integration-connectors | `2026-12-09-l11-integration-connectors` | live | done | 4 | 4 | 13,680 |
| 7 | hikari-data-inventory | `2026-12-08-hikari-data-inventory` | live | executing | 10 | 64 | 26,935 |
| 8 | l3-state-management | `2026-12-07-l3-state-management` | live | done | 4 | 4 | 26,130 |
| 9 | l2-users-authorization | `2026-12-08-l2-users-authorization` | live | done | 4 | 4 | 15,537 |
| 10 | par26-042-evaluation | `2026-12-07-par26-042-evaluation` | live | executing | 14 | 14 | 39,622 |
| 11 | l5-artifact-spec | `2026-12-06-l5-artifact-spec` | live | done | 4 | 4 | 12,645 |
| 12 | composable-frameworks-research | `2026-12-05-composable-frameworks-research` | live | done | 4 | 4 | 12,342 |
| 13 | composable-frameworks-design | `2026-12-06-composable-frameworks-design` | live | done | 7 | 7 | 21,156 |
| 14 | l10-security-authorship | `2026-12-08-l10-security-authorship` | live | done | 4 | 4 | 10,520 |
| 15 | l9-conversational-loop | `2026-12-07-l9-conversational-loop` | live | done | 4 | 4 | 31,159 |
| 16 | l12-hosting-tenancy | `2026-12-09-l12-hosting-tenancy` | live | done | 4 | 4 | 22,060 |
| 17 | l6-versioning-export | `2026-12-08-l6-versioning-export` | live | done | 4 | 4 | 23,343 |

## The twin-resolution table — 35 pairs, each resolved by the guard's own verdicts

Both reads (status + packets) were fired at every main-band twin. **32 refused; 3 served.** The refusal shape, verbatim (temporality-vintage's, the first fired — every refused twin returned this same doctrine shape with its own paths):

> `REFUSED — Expected: a read from the store's declared worktree (the record declares worktree '.worktrees/tool-ambiguity-reduction', normalized slug 'tool-ambiguity-reduction')`
> `Found: the read resolved OUTSIDE the declared worktree — the stale twin at /Users/marklosey/projects/kepric/hikari/.plans/ideation/2026-11-14-temporality-vintage`
> `Next-action: re-run with --store /Users/marklosey/projects/kepric/hikari/.worktrees/tool-ambiguity-reduction/.plans/ideation/2026-11-14-temporality-vintage (the absolute live-heart path under the declared worktree)`

Each next-action was followed ONCE — the live hearts were already enumerated in the worktree band (band order), so no twin is double-counted. Per-pair verdicts (all 32 refused twins resolved → live heart at `WT`): temporality-vintage, wide-acquisition, absorption-trigger-fix, universal-report-op, friction-triage, macro-expansion, michigan-first-dataset-evaluation, execution-surface-cure, explicit-pin, national-ingestion, production-redeploy, r3-register-revision, baseline-repair, system-cleanup, junro-tool, plan-execution/junro, cure-arc-retro, api-mcp-surface-cure, calculate-expansion, mecs-unit-retirement, deploy-bank-repin, corrective-actions, deploy-validation, disk-management, r1-r3-completions, calculate-consumption, new-data-exposure, junro-upgrades, ouncemcp-evaluation, report-projector, decomp-inversion, binding-unification. The three served twins carry legacy worktree labels (`noesis-presentation-prep`, `hikari`) whose slugs appear as path components at main, so the guard's containment check passes and the main copy serves reads of the same store: junro-visual-replay (1/1/null — identical to the worktree heart), vitals-extraction (3/3/2,428 — identical), mayo-clinic (12/14/null — identical); each counted ONCE at the worktree heart.

## The local side (3 stores)

| # | Store id | Absolute path | Liveness | Route status | Pkts | Disp | Prompt B | null-era |
|---|---|---|---|---|---|---|---|---|
| 1 | kepric-decomp-birth | `.../kepric-decomp/.plans/ideation/2026-12-01-kepric-decomp-birth` | live | done | 25 | 25 | 77,351 | 0 |
| 2 | kepric-decomp-release | `.../kepric-decomp/.plans/ideation/2026-12-02-kepric-decomp-release` | live | executing | 68 | 68 | 176,488 | 0 |
| 3 | input-harness | `.../kepric/kepric-input` | live | done | 4 | 4 | 0 | 4 |

Observer effect, recorded honestly: the release store's packet `inventory-sweep` is this dispatch itself (1 dispatch, 2,345 prompt bytes, no result at pull time) — included in the release store's 68.

## Refusals recorded verbatim (liveness data, not stains)

**The worktree root heart** — the only heart on the map that is not a store through the channel; both reads refused identically:

> `REFUSED — Expected: a store: .junro/junro.json under --store /Users/marklosey/projects/kepric/hikari/.worktrees/tool-ambiguity-reduction`
> `Found: not a store (no .junro/junro.json there)`
> `Next-action: pass --store <the effort directory> — the directory that contains .junro/junro.json`

A raw filesystem check of that `.junro` directory was additionally blocked by this session's external-directory permission config — so whether the directory exists holding non-junro.json contents is unresolvable from this seat; through the channel it is not a store, and it contributes 0/0/0.

## Read-back (the verification pass)

Five stores re-pulled and recounted against the table — **five of five match, zero discrepancies**: temporality-vintage (89/90/93,165), binding-unification (11/24/27,728), hikari-data-inventory (10/64/26,935), kepric-decomp-birth (25/25/77,351), kepric-input (4/4/0-null). All band subtotals and grand totals re-derived through `calculate` traces (830+95+97 = 1,022 packets; 1,209+158+97 = 1,464 dispatches; 2,011,257+422,669+253,839 = 2,687,765 bytes).

## Structural markers and bounds

- **The corpus's shape**: wide-acquisition dominates (204 packets, 355 dispatch texts, 843,552 B — 31% of all measured prompt bytes); temporality-vintage (89/90) and the release store (68/68) follow. The main band's recent arc (the L1–L12 series) is uniformly small (4 packets, 4 dispatches, ~10–31 KB each) except hikari-data-inventory (10 packets, 64 dispatches — its `synthesize/documents` packet alone carries 48).
- **Null-era packets** (181) cluster in the pre-measurement stores (census-execution 58, content-system 50, junro-tool 10, mayo-clinic 12, kepric-input 4, visual-replay 1) and mid-effort straddles (temporality-vintage 26, calculate-expansion 18, universal-report-op 2).
- **Point-in-time bound** (2026-12-10): new efforts birth new stores — re-derive before any later census. The map's arithmetic reconciles exactly with the sweep: 32 refused + 3 served + 17 main-only + 1 root + 35 worktree = 88. ✓
- **No unswept remainder.** All 91 stores on the map plus the local side were swept in band order; nothing refused beyond the recorded refusals.

**The fence:** read-only throughout — query ops and file reads only; zero writes, zero creations, zero modifications. This return is the report.
