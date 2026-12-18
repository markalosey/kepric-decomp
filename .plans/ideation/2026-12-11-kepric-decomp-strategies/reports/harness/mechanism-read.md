<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — harness/mechanism-read

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T01:00:59Z |
| 2 | report | rikai | 2026-12-18T01:14:00Z |
## Reported by rikai — 2026-12-18T01:14:00Z

# THE HARNESS MECHANISM READ (packet harness/mechanism-read, 2026-12-17)

[Filed by the convenor from the member's verbatim return — shinko. Read-back verified: the Cellar resolutions compose (llama.cpp build 10150 present at the Homebrew Cellar — the binaries live); the GGUF gap named honestly (the presence unverifiable from the seat's realpath lane — the build gate's dependency, the provision act the ruling party's; the ruling's own instrument text attests the intended served state — qwen4 with thinking and grammars enabled); the grammar's composed form carries the four byte-exact members (the ruled inventory) with the fixed key order and the empty-items legality; the thinking-mode interaction named with its two behaviors and the plan-time verification owed (the probe ask at the live service, the mitigation forms named); the asymmetry named (the grammar's FOUR vs the gate's THREE + null — judge.py:111-124, the staging member riding the refusal path) — the comparison map the plan's ruling; greenfield re-verified (dependencies = [] at pyproject.toml:44 — the zero-dependency law the collaborator's same-session ruling re-affirms).]

THE RETURN VERBATIM:

## (1) THE SERVE PATH

**The binaries: PRESENT, confirmed.** The exact-path probes (kaidoku raw, tree-confined by design — the refusal itself the probe lane) resolve symlinks: `/opt/homebrew/bin/llama-server` → **`/opt/homebrew/Cellar/llama.cpp/10150/bin/llama-server`** and `/opt/homebrew/bin/llama-cli` → **`.../llama.cpp/10150/bin/llama-cli`** — the Homebrew llama.cpp install, build 10150, live on this host. Symlink resolution is the only disclosure this lane makes (realpath resolves only what exists).

**The qwen4 GGUF: PRESENCE UNVERIFIABLE from this seat — the gap named.** All four model homes (`~/.cache/llama.cpp/`, `~/models/`, `~/llama.cpp/models/`, `/opt/homebrew/share/`) and the alternate binary homes (`/usr/local/bin/`, `~/llama.cpp/build/bin/`, the family trees under `/Users/marklosey/projects/kepric/`) return identity realpaths — the lane cannot distinguish a real directory from an absent path. The model file is therefore **the build gate's dependency, the ruling party's provision act** — its verification fires against the local service at serve time. The ruling's own instrument text attests the intended served state: *"The current llama.cpp served model is qwen4 with thinking and grammars enabled (GBNF)"* (question record `question:Q-release-strategies`, `.plans/ideation/2026-12-02-kepric-decomp-release/.junro/junro.json`).

**The serve form** (the documented llama-server shape at the confirmed install; flag-level verification is the build gate's, against the live service): `llama-server --model <gguf-path> --ctx-size <N> --port <P>` with the grammar pinned either server-wide via `--grammar-file <strategy.gbnf>` (or inline `--grammar`) or per-request at the chat endpoint via `response_format {"type": "json_schema", ...}` (composed to a grammar server-side; default port 8080). The chat-completion request: `POST /v1/chat/completions` with `{"messages": [...], "response_format": ...}` — the OpenAI-compatible envelope.

## (2) THE GBNF CONSTRAINT — MECHANISM, COMPOSED FORM, THINKING INTERACTION

**Mechanism**: llama.cpp compiles the GBNF into a grammar automaton; at every sampling step the candidate pool is masked to tokens whose bytes can extend a valid parse from the current state — the sampled response stream is forced into the grammar's language by construction (mask before sampling, per response token; the prompt excluded). The ruled design pins the **strategy output only**; the execution battery (whole vs decomposed) runs unpinned, thinking on.

**The composed form** — the ruled shape `{strategy: enum(the four), items: list, reason: string}`, the four byte-exact per the ruling:

```gbnf
root     ::= "{" ws "\"strategy\"" ws ":" ws strategy ws ","
              ws "\"items\"" ws ":" ws items ws ","
              ws "\"reason\"" ws ":" ws string ws "}"
strategy ::= "\"class-split\"" | "\"per-decision-split\""
           | "\"per-item-split\"" | "\"staging-discipline\""
items    ::= "[" ws "]" | "[" ws string (ws "," ws string)* ws "]"
string   ::= "\"" char* "\""
char     ::= [^"\\\x7F\x00-\x1F] | "\\" escape
escape   ::= ["\\\/bfnrt] | "u" hex hex hex hex
hex      ::= [0-9a-fA-F]
ws       ::= [ \t\n]*
```

Fixed key order (deterministic parse); the **empty items list legal** (the empty-return signal must stay measurable at the pin); `reason` free, possibly empty; the items' element form (composed as strings — the work-item labels) is the plan's ruling. The json_schema lane composes the equivalent.

**The thinking interaction — the mechanism question named**: the mask binds the sampled stream from its **first response token**; GBNF has **no anchor at the think/answer boundary** (no lookahead — "skip the think block, then JSON" is inexpressible; a permissive prefix rule would swallow the JSON). With qwen4 thinking on at the pinned ask, two behaviors are possible: (a) the think-opener is model-emitted → masked out at token 0 → **thinking suppressed by construction**, the response forced straight into JSON; (b) the served template prefills the opener into the prompt → the sampled stream starts inside the think block → the mask forces JSON-legal tokens into the thinking phase (derailed). **The local surfaces evidence nothing here** — greenfield (below), the binaries unreadable from this lane, the served template not on this tree's disk. **Plan-time verification**: one probe ask at the live service (pinned + thinking on), reading the reasoning/content split; the plan rules the mitigation (`/no_think` / `enable_thinking=false` for the pinned ask, or accept the squeeze — noting the ruled "thinking on" labels the *execution* battery, not necessarily the strategy ask).

## (3) THE HARNESS'S REQUEST/PARSE SURFACE

**Request forms** (at the local endpoint): the **strategy ask** (pinned) — system turn carrying the four strategies' ruled definitions + the output contract, user turn the dispatch text whole → `{strategy, items, reason}`; the **whole execution** (unpinned, thinking on) — the labeled text as the single user turn; the **decomposed execution** — the strategy's items as turns (per-item: one turn per item; per-decision: one per decision; class-split: the choice its own turn + the action work one sized ask each; staging: one primary act per fresh session, 3-4 heavy texts per sitting). **Parse surface**: the pinned class returns grammar-guaranteed JSON — the parse cannot fail inside the pin; the failure surface is transport/empty-content. The unpinned class is free prose — instrumented directly.

**The metric hooks named** (the ruled metric): **empty-return rate** (empty-content/empty-items per fired text — 0587 the pure-empty specimen); **re-dispatch/rework count** (the re-fire loop per text); **step-skips** (0188b's unexecutable-instruction class); **verdict agreement** (the model's strategy vs the gate's field) — **the asymmetry the plan must rule**: the grammar's enum is FOUR; the gate's landed field emits THREE + null (`_render_strategy`, judge.py:111-124 — `per-decision-split` at `offloaded_forks ≥ 2`, `class-split` at `== 1`, `per-item-split` at `counted_items ≥ 3` [the cueless numbered+header core], else `null`; "staging-discipline NOT a member" — it rides the refusal path, tests/test_golden_battery.py:1036-1041). The gate's null (healthy silence) has no grammar counterpart (the model must pick one of four); the gate's staging case shows at exit_code/next_action, never the strategy field — the comparison map (null↔?, refusal-path↔staging) is keikaku's plan-time ruling. Token/step economy never a metric (the golden-goose doctrine).

## (4) THE GREENFIELD NOTE — RE-VERIFIED, STANDS

- **src/**: judge.py read whole (215 lines) — the strategy vocabulary is the deterministic renderer's own (judge.py:111-124); `__init__.py` whole — the seam `DecompConfig`/`run_decomp`/`check_effort`; **zero-dependency** (pyproject.toml:44 `dependencies = []` — no model client installable at runtime).
- **tests/**: test_golden_battery.py — deterministic, inline literals, "no network" pinned (:28); the strategy pins are the gate's own vocabulary (:1033-1047).
- **scripts/**: **absent** — retired at amendment 77 (pyproject.toml:96-98).
- The locate probes (qwen/qwen4/gguf/llama/GBNF/grammar): every top hit lands in `.plans/` records or the human docs — no src/tests/scripts hit for the model vocabulary. **No qwen4/GBNF/model-harness surface exists at this tree — the ruling's note, re-verified.**

**Read-back**: every tree mechanism verified at its source, read whole (judge.py, measure.py's counted-items lane, `__init__.py`, pyproject.toml, the battery's head + strategy pins, fixtures/README.md, the ruling record, signal-recommendations §8); the outside-tree probes disclosed exactly what the tree-confined lane can (the Cellar symlink resolution = presence; identity realpaths = the unverifiable remainder, named as the gap). Nothing written, nothing created — read-only held.
