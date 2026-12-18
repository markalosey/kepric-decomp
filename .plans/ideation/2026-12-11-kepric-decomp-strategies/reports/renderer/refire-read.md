<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — renderer/refire-read

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T00:02:11Z |
| 2 | report | tansa | 2026-12-18T00:10:22Z |
## Reported by tansa — 2026-12-18T00:10:22Z

# THE RENDERER REFIRE-READ (packet renderer/refire-read, 2026-12-17)

[Filed by the convenor from the member's verbatim return — shinko. The return arrived in two pieces (the task channel's tail-cut at test_refire.py :229, the member re-fired from the same session and landed the tail + the Makefile whole) — both pieces carried, the cut marked where it fell. Read-back verified: the file totals (manifest 542 / run_gallery 102 / test_refire 328 / Makefile 56) compose with the census and the suite's own docstring; the manifest's 30 rows and field order compose with the census's row map; the gallery's three-field check (:85-89) and the suite's four assert legs (:282-328) match the filed diagnosis's legs. The manifest's full verbatim lives at its canonical tracked home (fixtures/manifest.json, read whole by the member); the row map carried here is the composition's derivation surface.]

THE RETURN'S LOAD-BEARING FACTS (the composition inputs):

**(1) fixtures/manifest.json — 542 lines, 30 rows.** Every row carries expected_count / expected_exit_code / expected_would_bounce — NO expected_strategy anywhere today. Field order per row: id, file, lane, preset, band, anatomy, domain, dialects, words, expected_count, expected_exit_code, expected_would_bounce, command, note. THE ROW MAP (id → the expected_would_bounce line → the would_bounce value → the ruled expected_strategy): task-01 :73 false null; task-02 :89 false null; task-03 :105 false null; prompt-01 :121 false null; prompt-02 :137 false null; prompt-03 :153 false null; prompt-04 :169 false null; prompt-05 :185 false null; prompt-06 :201 TRUE "per-item-split" (14 headers); prompt-07 :217 TRUE "per-item-split" (7 headers); prompt-08 :233 false null; prompt-09 :249 false null (1 numbered); prompt-10 :265 false null (2 numbered — the boundary); prompt-11 :281 false null (inline, cued-only arm); prompt-12 :297 TRUE "per-item-split" (3 numbered); prompt-13 :313 false null (slash facets — prose); prompt-14 :329 TRUE null (inline, cued-only); prompt-15 :345 TRUE null (apply-all floor, cued-only); prompt-16 :361 TRUE "per-item-split" (5 numbered); prompt-17 :377 TRUE null (inline, cued-only); prompt-18 :393 TRUE null (apply-all, cued-only); prompt-19 :409 false null (semicolon shards — prose); prompt-20 :425 TRUE null (apply-all, cued-only); prompt-21 :441 TRUE "per-item-split" (47 numbered); task-s1 :457 TRUE "class-split" (the offloaded fork, cued task lane, exit 1); task-s2 :473 false null; task-s3 :489 false null; task-s4 :505 false null; task-s5 :521 false null; task-s6 :537 false null. The corpus block: :4 "n": 30; :6 the status line (frozen 2026-12-02, re-opened by ruling twice — the rename and the 0.2.0 signal ruling; this extension is the third re-opening, riding Q-renderer-design); :8 the semantics line (the expected_* fields' meaning — expected_strategy joins).

**(2) fixtures/run_gallery.py — 102 lines.** The Row TypedDict :42-51 (expected_count/expected_exit_code/expected_would_bounce at :49-51); the manifest load :69-72; the fire :81-84 (verdict at the row's lane, task_verdict for the would-bounce); the three-field check :85-89 (count, exit_code, fired_bounce); the PASS/FLIP print :90-96; the summary/exit :97-98. The docstring's Purpose :4-10 names the three expected fields; the Provenance :25-33 carries jikko's authoring + shinko's 2026-12-11 would-bounce cure.

**(3) tests/test_refire.py — 328 lines.** The fire form :29 (make refire — uv run pytest -m refire); the receipt path :69 (dist/refire-receipt.txt); LABELED :71-81 (seven stores); TRIPWIRES :82-104 (nineteen stores); the tally birth :161-175 (stores, unreadable, task_texts, prompt_texts, prompt_refusals, plain_purity, labeled_purity, labeled_detected, labeled_task_refused, tripwire, flips, causes, bands); the prompt window :200-215 (both presets, the prompt_refusals check, the labeled detection at advisory["offloaded_forks"] >= 1); the task window :216-240 (both presets, plain_purity, the cued cause, the labeled/tripwire/flip routing); the receipt :243-278 (the lines list, the tally named per band, mkdir + write at RECEIPT_PATH); the four assert legs :282-328 (leg a labeled_detected >= 1; leg b tripwire == []; leg c causes <= {PURITY, COUNT}; leg d plain_purity == 0 and prompt_refusals == 0). The suite's docstring :1-46 (the four legs, the corpus homes, the receipt, the provenance).

**(4) Makefile — 56 lines.** refire :53-54 (uv run pytest -m refire — one recipe line, no receipt path in the target); walk :50-52 (uv build + pytest -m walk); gallery :55-56 (uv run python fixtures/run_gallery.py); all three at .PHONY :15. No strategies-bearing target exists; the diff's surfaces end at these bytes.

THE VERBATIM WINDOWS (run_gallery.py whole, test_refire.py whole, the Makefile whole) ride the member's returns at the session record; the composition diff (this convenor's act) carries every anchor line byte-exact against these windows.
