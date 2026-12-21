# The fourth wave — the serve facts banked (run 2026-12-21T08:27:28.205601+00:00; packet wave-read-4, tansa)

- The receipts: dist/probe-receipts/2026-12-21T08:27:28.205601+00:00.jsonl (39 rows, 59,036 bytes — all 39 fired, P3's gate open). The four new rows read whole; the full read rides the ledger (projected at reports/wave-read-4.md).

## P8 — the default generation bound: UNLIMITED

The unpinned 2000-word-history ask: finish_reason "stop" at 2,664 completion tokens (the model's own stop — eleven numbered sections, the essay complete); the timing block — the rare long-generation datum: predicted_ms 54,350.995 at 48.996 tok/s (per-token 20.41ms), prompt side 95.07 tok/s, speculative draft 2,638 / accepted 1,344 (50.95%). The props confirm the mechanism: default n_predict −1, max_tokens −1 — the serve's default generation is UNLIMITED; the window and the timeout are the only bounds. The finish=="length" rework lane can never fire from the serve's default.

## P10 — byte-determinism proven at the byte grain

The pinned ask fired twice (two separate asks — distinct completion ids, same-second created): content exactly "yes" (3 bytes) both — byte-identical. With the 162-pair zero-diff crossing, the serve is deterministic at both the run-to-run signal grain and the content byte grain, at temperature 0 seed 0.

## P11 — THE WINDOW RECEIPTED

The props read (GET /props, 200): n_ctx **131072** — riding inside default_generation_settings as a sibling of params — **the serve's own word confirming the operator card's 131,072** (the superseded 136,000 now doubly dead: the card corrected it, the receipt confirms). The model facts receipted: model_path /models/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf, Q4_K-Medium, total_slots 1 (the single-slot law receipted), eos <|im_end|>, build_info b12973-59b716523 — the same stamp every row's system_fingerprint carries; the Qwen4 Jinja chat template rides the props whole.

## P6 pattern — the hang class, 2-of-2

The anchored ^[0-9]+$ ask died the identical transport death both runs: status null, the bare "The read operation timed out" string, the identical 302-second wall cost both times (the neighbors' created stamps). A stable serve behavior, named on the record: pattern-bearing schemas hang at this serve; the re-fire question is a timeout-policy ruling, never a blind retry.

## The drift census + the minor facts

P9 four-for-four identical (the twelve token-ID lists byte-identical across all four runs); P1/P2a/P2c/P3/P4/P5 shape-stable across runs (drift only in ids, stamps, cache depth, wall-clock); P7's compile-tax signature held (the alternating grammars slower, the one|two grammar worst both runs); the serve-clock skew reproduced (~86s ahead of the host). The P6 anomaly pair (additionalProperties-false and required) returned the identical prose sentence in BOTH runs — twice-identical at temperature 0, the greedy-decode determinism signature again.
