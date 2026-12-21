# The probe-serve build — the p8/p10/p11 serve-fact probes (packet probe-serve, jikko)

- Packet: probe-serve (dispatched 2026-12-21, member: jikko — the execute seat; the naming by the ruled p&lt;N&gt; convention)
- Question: Q-grammar-ablation — the probe-serve increment (P8 the default generation bound, P10 the byte-determinism datum, P11 the served-window props read)
- Landed 2026-12-21 by shinko — the member's report below (also projected at reports/probe-serve.md). NOTE: the first run's final message returned empty (its first patch refused at parse — nothing had landed); the resumed session completed the build and verified — the honest state recorded.

## The module map

| File | Shape |
|---|---|
| `src/kepric_decomp/harness/waves.py` | 887 → 1109 lines (+222) — LONG_TEXT + GetFire; _p8_body (no bound key); _p8_facts; _first_divergence; _get (the GET transport, _post's pattern — env refusal, SERVE_TIMEOUT, 404-as-data); p8/p10/p11 (five-field docstrings); the wave order grown: P9×12 → P1 → P2a → P2b → P2c → P3 (gated) → P4 → P5 → P6 → P7 → P8 → P10 → P11 |
| `tests/test_waves.py` | 567 → 740 lines (+173) — FakeGet; the census pins grown (39 fired / 38 gated-off); the route-order pins extended; the absent-key pin (bodies[35] carries no max_tokens/n_predict); the three new fixtures (p8 length/stop/dead; p10 identical/differing; p11 200/404/transport — ONE GET, never retried); 12 waves() call sites inject get=FakeGet() (no live asks) |

## The verification (verbatim)

- pytest: 105 passed, 16 deselected in 0.36s
- ruff: All checks passed! (one I001 import-order finding fixed in-turn)
- pyright: 0 errors, 0 warnings, 0 informations

## What the re-fire will show (the collaborator's hand)

**39 receipt rows** when all fire (the +4: P8's unpinned long ask at the 2000-word history prompt — finish_reason length/stop + completion_tokens naming the default bound, a SERVE_TIMEOUT death receipted as transport never retried; P10's pinned ask twice, forms chat-determinism-a/-b, one summary line identical or differing first_divergence=N; P11's one GET at {LLAMACPP_BASE_URL}/props — the props JSON raw whole, n_ctx wherever it rides, a 404 receipted as other: data, never retried). Choices reported: P8/P11 reuse _verdict_of (P8's served_ok = finish_reason present; P11's = the props JSON parses as a dict); P11's row carries request {} (a GET has no body); _first_divergence uses the range/index form. No live asks fired; no other module touched.
