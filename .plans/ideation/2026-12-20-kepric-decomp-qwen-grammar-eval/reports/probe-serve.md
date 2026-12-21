<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — probe-serve

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-21T06:28:07Z |
| 2 | report | jikko | 2026-12-21T06:57:06Z |
## Reported by jikko — 2026-12-21T06:57:06Z

The probe-serve build complete and verified green — the honest state first: the prior turn's final message returned empty because the first patch had been REFUSED at parse (nothing had landed; the tree at its pre-build state); the resumed session landed the build and verified.

THE MODULE MAP: waves.py 887 → 1109 lines (+222) — LONG_TEXT + GetFire constants; _p8_body (the unpinned long ask, no bound key); _p8_facts (finish_reason + usage parse); _first_divergence (the P10 diff); _get (the P11 GET transport, _post's pattern — env refusal, SERVE_TIMEOUT, 404-as-data); p8/p10/p11 (five-field docstrings each); the wave order grown: P9×12 → P1 → P2a → P2b → P2c → P3 (gated) → P4 → P5 → P6 → P7 → P8 → P10 → P11. tests/test_waves.py 567 → 740 lines (+173) — FakeGet (the offline props transport); the census pins grown (39 fired / 38 gated-off); the route-order pins extended; the absent-key pin (bodies[35] carries no max_tokens/n_predict); the three new fixtures (p8 length/stop/dead; p10 identical/differing; p11 200/404/transport — ONE GET, never retried); 12 waves() call sites inject get=FakeGet() (no live asks).

THE VERIFICATION (verbatim): pytest: 105 passed, 16 deselected in 0.36s; ruff: All checks passed! (one I001 import-order finding fixed in-turn); pyright: 0 errors, 0 warnings, 0 informations.

WHAT THE RE-FIRE WILL SHOW: 39 receipt rows when all fire — P8's unpinned long ask at the 2000-word history prompt (finish_reason length/stop + completion_tokens naming the serve's default bound; a SERVE_TIMEOUT death receipted as transport, never retried); P10's pinned ask twice (chat-determinism-a/-b, one summary line: identical or differing first_divergence=N); P11's one GET at {LLAMACPP_BASE_URL}/props (the props JSON raw whole, n_ctx wherever it rides; a 404 receipted as other — data, never retried).

CHOICES REPORTED: P8/P11 reuse _verdict_of (P8's served_ok = finish_reason present; P11's = the props JSON parses as a dict); P11's row carries request {} (a GET has no body); _first_divergence uses the range/index form (no zip). NOT DONE: no live asks fired (the re-fire is the collaborator's hand); no other module touched; no junro write (this report is the message).
