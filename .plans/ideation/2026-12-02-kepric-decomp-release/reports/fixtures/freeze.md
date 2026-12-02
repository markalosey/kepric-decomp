<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — fixtures/freeze

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T21:48:00Z |
| 2 | report | jikko | 2026-12-02T21:52:23Z |
## Reported by jikko — 2026-12-02T21:52:23Z

# THE PRE-REPACK PAIR LANDED — the manifest frozen, the battery's residue cured

**Seat:** jikko (execute), packet `fixtures/freeze`, effort `kepric-decomp-release` (store at `/Users/marklosey/projects/kepric/kepric-decomp/.plans/ideation/2026-12-02-kepric-decomp-release`). **Date:** 2026-12-02. **The rulings applied first-hand:** hyoka's register-balance judgment (`reports/fixtures/judgment.md`, §6's five) + Q-release-fixtures' disposition (5) (the store's `.junro/junro.json`). **Two patches, one mutation verb each — no git, no shell, zero suppressions.**

## §1 — THE MANIFEST FREEZES (fixtures/manifest.json — 3 hunks applied)

Hyoka's five, landed:

1. **F1 — prompt-09's row (line 245):** `"words": 180` → `"words": 190` (the landed bytes' truth; hyoka's hand-sum 85+35+70).
2. **F2 — prompt-16's row (line 357):** `"words": 420` → `"words": 366` (74+127+165).
3. **F3 — the rotation line (line 11):** the false "no single domain recurring" claim RETIRED; the true claim landed — eight domains named (docs, code, infra, web, data, tooling, testing, release-ops), the ruled allocation's own shape named: code recurs at 6 and data at 4 (the dense and upper bands' anatomy classes the envelope's own arithmetic — never a rotation failure, the re-domaining rejected at the judgment); the no-private-product-direction-recoverable claim KEPT (it is true).
4. **F4 — the words_note (line 14):** the "register targets" framing RETIRED; the landed-bytes form landed: "the rows carry the landed texts' word counts; the within-long placement designed, never measured" (the designed-placement claim kept).
5. **The freeze marker (line 6):** the status field's frozen form — "frozen 2026-12-02 — the register-balance judgment delivered green at reports/fixtures/judgment.md (hyoka, packet fixtures/judgment: the balance holds, the five corrections applied); the manifest the ruled spec from here — post-freeze edits ride rulings, never hands."

## §2 — THE BATTERY'S RESIDUE CURES (tests/test_golden_battery.py — 1 hunk applied)

The store-contract fixtures' member fields, before → after (behavior-identical — pin 12 reads the store's FORM, never the ids, hyoka's verified claim):

- STORE_SHELL's three increments (lines 343-345): `"owner": "jikko"` → `"owner": "author"` (×3).
- STORE_LEDGER's dispatch event (lines 353-354): `"member": "jikko"` → `"member": "author"`; `"actor": "shinko"` → `"actor": "coordinator"`.

The docstring-provenance class STAYS untouched (line 37) — accepted and named at the ruling; attribution is the metadata boundary's own side. The pins' expected shapes byte-untouched: no assertion consumes owner/member/actor (pin 12's proposals derive from the increment ids; every verdict field identical).

## §3 — THE READ-BACK (this session's own greps + instruments)

- **The retired forms, ZERO:** grep over the manifest for `"words": 180`, `"words": 420`, `no single domain recurring`, `register targets`, `born whole` — no matches.
- **The five landed:** line 6 the freeze marker; line 11 the eight-domain claim with code-at-6/data-at-4 named; line 14 the landed-bytes words_note; line 245 `"words": 190` (prompt-09's row); line 357 `"words": 366` (prompt-16's row). (Line 277's `"words": 190` is prompt-11's pre-existing row, untouched.)
- **The residue:** grep jikko/shinko over tests/ — the store-fixture values GONE; the battery's generic values landed at lines 343-345 and 353-354; the docstring-provenance standing at line 37 per the ruling.
- **ruff:** `uv run ruff check .` — All checks passed.
- **pyright:** 8 errors, 0 warnings, 0 informations — the count UNCHANGED by construction (the baseline taken this session before the patch: the same 8, the same pre-existing pytest-resolution errors at the same lines — 50, 281, 284, 287, 288, 289, 319; value swaps, never types; the known [project]-less host state whose dev-extra rides the repack).

## §4 — WHAT WAS NOT DONE

- No git, no shell — patch the one mutation verb, both files, nothing else.
- The 24 fixture texts untouched — the corrections land in the manifest, never the texts (the ruled lane; the texts are landed, verdict-verified bytes).
- The battery's docstring untouched — the ruling's "never touched."
- The local fire's re-fire NOT run by this seat — the ruling party's lane (the judgment's §6 close expects 24 rows, 0 flips BY CONSTRUCTION: the corrections touch no verdict-bearing field; the runner's Row consumes id/file/lane/preset/expected_count/expected_exit_code/expected_would_bounce — the words field, the rotation line, the words_note, and the status marker sit outside the instrument's set).
- Nothing else touched: the README, the runner, the engine — byte-identical to their pre-patch state.

The pair landed whole; the freeze marker names the corpus the ruled spec from here.
