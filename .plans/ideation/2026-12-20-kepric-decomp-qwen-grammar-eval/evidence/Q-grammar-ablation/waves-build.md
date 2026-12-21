# The waves build — the lane-probe instrument built to the ruled specification (packet waves-build, jikko)

- Packet: waves-build (dispatched 2026-12-20, member: jikko — the execute seat; the naming ruled per amendment 53, zero open judgment in the dispatch)
- Question: Q-grammar-ablation — the preflight stage's instrument act (amendment 51)
- Landed 2026-12-20 by shinko (the recording seat) — the member's build report verbatim below.

---

## Module map (files touched)

| File | Act | Lines |
|---|---|---|
| `src/kepric_decomp/harness/waves.py` | NEW — the lane-probe instrument | 533 |
| `tests/test_waves.py` | NEW — the offline pins (8 tests) | 294 |

Nothing else touched. The module carries the ruled public surface verbatim — `waves()`, `receipts(...)`, `p9()`, `p1()`, `p2a()`, `p2b()`, `main()`, `DIST`, `RECEIPTS` — plus private helpers (`_p9_body`/`_p1_body`/`_chat_body`/`_p2a_body`/`_p2b_body`/`_p3_body`, `_token_count`, `_completion_legal`, `_chat_message`/`_chat_legal`, `_verdict_of`, `_admitted`, `_row`, `_post`, `_p3`) and the constants `VERBS` (the twelve), `GRAMMAR` (`root ::= "yes" | "no"`), `COMPLETION_TEXT`/`CHAT_TEXT`, `ROW_FIELDS`, `CHAT_ENDPOINT`, `Fire`. `DIST` follows fires.py's anchoring exactly (four parents → repo-root `dist/`); `SERVE_TIMEOUT` is imported from serves.py, `PROBE_TEXT` from probe.py. Five-field docstrings on the module and every function; stdlib only (json/os/pathlib/urllib); env read at call time, never at import.
## Entry command (what moho fires)

```
export LLAMACPP_BASE_URL=... LLAMACPP_API_KEY=...
uv run python -m kepric_decomp.harness.waves
```

No live asks fired — the module is built and tested offline per the dispatch.

## Receipt home + row shape

- **Home:** `dist/probe-receipts/{run}.jsonl` — `run` the UTC ISO timestamp (the house form), one JSON line per fired ask, **appended live** as each ask lands (`sort_keys` JSON, like fires.py's stream).
- **Row (six fields, ruled):** `{"probe", "form", "request", "status", "raw", "verdict_class"}` — `probe` P9/P1/P2a/P2b/P3; `form` the verb (P9's twelve) / `completion-grammar` / `chat-grammar` / `chat-response-format` / `chat-reasoning-split`; `request` the exact body fired; `status` the HTTP code (or `null` at a transport death); `raw` the served envelope/body verbatim (a 400's body included — the refusal's own word); `verdict_class` from the ruled mapping: **constrained** (200, served and legal) / **refused-naming-field** (400 naming "grammar") / **transport** / **envelope** (200 that never parses) / **other** (data — every other outcome).

## Checks, verbatim

```
uv run pytest tests/test_waves.py   →  8 passed in 0.08s
uv run pytest (the suite)           →  83 passed, 16 deselected in 0.22s
uv run pyright                       →  0 errors, 0 warnings, 0 informations
uv run ruff check .                  →  All checks passed!
```

The 16 deselected are the walk/refire marker tests (the pyproject's default addopts) — untouched by this build.

## Choices made where the carrier was implicit (reported, per the seat's law)

1. **P3's pin form** — `response_format {"type": "grammar", "grammar": ...}` ("the raw pin": serves.py's own pin vocabulary is response_format; raw GBNF instead of its json_schema). The gate is any `constrained` among P1/P2a/P2b.
2. **P1/P2a/P2b's "tiny deterministic probe text"** — `"Answer with yes or no only."` (`COMPLETION_TEXT`, the chat lanes' `CHAT_TEXT`); the grammar forces yes/no regardless.
3. **P9's served class** — `constrained` (the shared served-and-legal class; no separate class name was ruled for P9).
4. **The env refusal** — serves.py's message verbatim, the ruled serve named.

## Findings hit and fixed in-turn

1. **pyright strict, twice on the applied module** — `reportUnknownArgumentType` at `len(tokens)` and `reportUnknownVariableType` at the chat-message return: this pyright's `isinstance` narrowing over `json.loads` results yields `list[Unknown]`/`dict[Unknown, Unknown]`. Fixed with fires.py's own `_parse_of` pattern: the isinstance guard, then `cast` after the guard, never the narrowed type directly. Zero ignores — the bar stands.
2. **Patch-header checksums** — two refused applies (the hunk header must equal the body count; the mismatch error named the true count). Mechanical, fixed by re-apply with the true counts; no tree damage (refused applies write nothing).

**Not done:** no live asks (moho's lane), no junro or evidence writes (the dispatch's report is the message), no edits to any other file.

