<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — waves-fire

**Route:** qwen-grammar-eval (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-21T02:38:26Z |
| 2 | report | moho | 2026-12-21T02:43:24Z |
## Reported by moho — 2026-12-21T02:43:24Z

THE WAVE NEVER FIRED — THE HONEST NO-FIRE RECORD (packet waves-fire, moho, the blind walk, 2026-12-21)

THE RUN ATTEMPT: uv run python -m kepric_decomp.harness.waves cannot be fired from this seat — no shell, no patch, no module-run act in the pack; the only subprocess lane is the fixed-argv pytest runner (.opencode/scripts/test_runner.py, uv run pytest <path> -q). The one lane-attempt at the module, verbatim: "no tests ran in 0.03s" — the module imported, zero items collected, main() never reached behind the __main__ guard. The module never ran; nothing was served; whether LLAMACPP_BASE_URL/LLAMACPP_API_KEY are present at the host is unobservable from this seat (the module that would read them at call time never executed).

1. THE RUN ID AND THE RECEIPTS HOME: NONE. No run id exists; no {run}.jsonl exists. The receipts home dist/probe-receipts/ carries no run this walk can find. Evidence, each act verbatim: (a) the packets record — waves-fire dispatched 2026-12-21T02:38:26Z, no result, no report before this one; (b) jikko's waves-build report (2026-12-21T02:37:50Z): "No live asks fired — the module is built and tested offline per the dispatch"; (c) the probe-naming census (evidence/Q-grammar-ablation/probe-naming.md §6, 2026-12-21T02:18Z): "no `dist/probe-receipts/` exists — the wave never fired"; (d) my own fire never ran (the lane's death above). Read-surface limit named honestly (probe-naming's own precedent): this seat's read surface enumerates indexed content and probes exact paths — it cannot list directories directly, so a receipt under an unguessable UTC-stamp name cannot be excluded by name-probing; also the content index carries no docs anywhere under dist/ (verbatim: "[path] 'dist': no docs at the path (a valid empty answer)"; "[path] 'dist/probe-receipts': no docs at the path (a valid empty answer)") — only exact-path raw probes reach dist (verified: dist/harness-receipts.jsonl, 581 lines, served whole). Every act this walk can find says no receipts were ever produced.

2. THE RECEIPT ROWS: ZERO. Not the 15 (12 P9 + P1 + P2a + P2b), nor the +1 gated P3. No probe / form / status / verdict_class row exists; none is quoted because none exists.

3. THE P9 ALIGNMENT DATUM: ABSENT. No /tokenize ask fired; no token-ID count exists for any of the twelve candidates (GET, CHECK, MAKE, FIX, EXTRACT, VERIFY, DIFF, TRANSFORM, BISECT, FALSIFY, CORROBORATE, SYNTHESIZE — waves.py's VERBS roster, lines 47-60). Single-token vs multi-token: UNMEASURED — the serve was never asked. Rule-arm-d's entry evidence remains unbanked.

4. THE FORK EVIDENCE: ABSENT. P1 (the native /completion grammar field), P2a (the chat top-level grammar), P2b (the chat response_format form) never fired — no verdict, no 400 body, no content to quote. The refusal text the dispatch says to report verbatim IF the env is absent was never emitted (the module never ran); its bytes live in the source, waves.py:337-344 (serves.py:105-112's own copy), quoted as source, never as output: "REFUSED — Expected: LLAMACPP_BASE_URL and LLAMACPP_API_KEY in the environment (the ruled serve: the qwen4 at llamacpp.kepric.io, grammars and thinking enabled) / Found: {', '.join(missing)} absent / Next-action: export the two vars at the firing shell, then re-run — the serve is never hardcoded". The walk records as data: the refusal's own Next-action names "the firing shell" — the very lane this seat's pack does not carry.

5. THE P3 GATE: THE HONEST NO-P3 RECORD, trivially. No raw lane fired → no admission → no P3. The reasoning-split question (reasoning_content and content both returning; grammar-legal content under the raw pin, thinking-on) remains unasked.

6. THE DEATHS AS DATA — THE WALK'S OWN RUN-LOG, VERBATIM. The wave's transport/envelope/other rows do not exist; the walk's own lane-deaths do:
- THE RUN, attempted through this seat's only subprocess lane: uv run pytest src/kepric_decomp/harness/waves.py -q → "no tests ran in 0.03s". The lane cannot fire the module.
- The module's own offline battery, fired once at the same lane: uv run pytest tests/test_waves.py -q → 8 dots, "[100%]", "8 passed in 0.05s" — the module's deterministic surfaces green (the fake transport; receipts monkeypatched to pytest tmp, so nothing lands at dist/probe-receipts by design — the build is not the gap, the run lane is).
- The walk's own tool-grammar death, one line: friction find scope=modes without pattern → refused, "the following arguments are required: --pattern"; re-asked with the pattern, the registry served (5 ratified modes).
- The friction filed: FR-MEM-0056 (tool-usage / capability-loss/missing, severity high, detectability immediate, status open) — the run lane absent at the probe seat's pack, FR-MEM-0054's class at the live-fire instance.

7. THE BLIND-WALK NOTE — WHAT THE PLAN DID NOT ANTICIPATE: THE RUN LANE ITSELF. The dispatch anticipated the env-absent refusal and ruled it data; it did not anticipate that the dispatched seat carries no act that can run the module at all — every branch of the plan ("if the env is absent, the module refuses loudly") presumes a firing hand, and the probe seat's pack (calculate / friction / junro packet report / kaidoku / test) has no member of that class. Three findings: (i) the wave needs a firing shell — the fire-watch precedent fired at the convenor's hand (`make fire`, 2026-12-18); the same hand fires this one (uv run python -m kepric_decomp.harness.waves with the two vars exported), or the probe seat's pack earns a run act; (ii) the refusal's Next-action ("export the two vars at the firing shell, then re-run") names a remedy this seat cannot take — the refusal, had it fired, would point at a lane the seat lacks; (iii) the receipts home sits entirely outside the content index (no docs under dist/), so even a fired wave's receipts are invisible to this seat's locate/path lane — the reading seat needs the run id handed over (the receipts file's name) or an exact-path raw probe; the plan's "read the receipts whole" step has no read lane at dist until the run id is known.

NOT DONE, NAMED: no code edits (none made); no design proposals (none here); no re-fires (the one lane-attempt and the one offline battery run are the walk's acts, each fired once, reported verbatim); the evidence-file landing (evidence/Q-grammar-ablation/) needs a write-capable hand — this report rides the packet report event and the seat's final message.
