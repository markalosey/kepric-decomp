"""Waves the lane probes at the served endpoints in route order.

Purpose:
    Waves the lane probes at the served endpoints in route order — P9
    first (the tokenizer probe over the twelve candidate verbs, zero
    generation cost), then P1 (the native /completion grammar-field
    probe), P2a/P2b/P2c (the chat endpoint's grammar-carrying
    candidate forms), P3 auto-gated on a raw lane's admission (the
    reasoning-split probe under the raw pin, thinking-on), then P4,
    P5, P6, P7 (the invalid-grammar refusal, the counted-repetition
    dialect, the json_schema construct battery, the compile-tax
    signature), then P8 (the unpinned long ask — the default
    generation bound), P10 (the pinned ask fired twice — the
    byte-determinism datum), P11 (the /props read — the served
    window) — every fired
    ask receipted as one row at dist/probe-receipts/{run}.jsonl,
    stdlib-only at the env-driven serve, temperature 0 seed 0.

Refuses when:
    LLAMACPP_BASE_URL or LLAMACPP_API_KEY is absent from the environment
    at a default-fired ask (the ruled serve never hardcoded). Nothing
    else refuses: a probe death is a receipted row, never a crash.

Re-run:
    A run-time instrument — the run id the UTC timestamp (the house
    form), the receipts one row per fired ask, appended live per ask.

Touches:
    src/kepric_decomp/harness/waves.py alone at the composition; fires
    the served endpoints through urllib, writes the receipts at
    dist/probe-receipts/.

Provenance:
    jikko (execute), packet waves-build, effort qwen-grammar-eval,
    2026-12-20 — the lane-probe instrument, every judgment the
    convenor's ruling.
    The contract probes (P4/P5/P6/P7) added 2026-12-20, packet
    probe-contracts — the same ruling law.
    The serve-fact probes (P8/P10/P11) added 2026-12-21, packet
    probe-serve — the same ruling law.
"""

import json
import os
import pathlib
import urllib.error
import urllib.request
from datetime import datetime, timezone
from typing import Any, Callable, cast

from kepric_decomp.harness.probe import PROBE_TEXT
from kepric_decomp.harness.serves import SERVE_TIMEOUT

DIST = pathlib.Path(__file__).parent.parent.parent.parent / "dist"
RECEIPTS = DIST / "probe-receipts"
CHAT_ENDPOINT = "/v1/chat/completions"
VERBS = (
    "GET",
    "CHECK",
    "MAKE",
    "FIX",
    "EXTRACT",
    "VERIFY",
    "DIFF",
    "TRANSFORM",
    "BISECT",
    "FALSIFY",
    "CORROBORATE",
    "SYNTHESIZE",
)
GRAMMAR = 'root ::= "yes" | "no"'
BROKEN_GRAMMAR = 'root ::= "yes" | '
COUNTED_GRAMMAR = 'root ::= "n=" [0-9]{3}'
ALT_GRAMMARS = ('root ::= "a" | "b"', 'root ::= "one" | "two"')
SCHEMA_CONSTRUCTS: dict[str, dict[str, Any]] = {
    "enum": {
        "type": "object",
        "properties": {"answer": {"type": "string", "enum": ["yes", "no"]}},
    },
    "additionalProperties-false": {
        "type": "object",
        "properties": {"answer": {"type": "string"}},
        "additionalProperties": False,
    },
    "nested-object": {
        "type": "object",
        "properties": {
            "outer": {"type": "object", "properties": {"inner": {"type": "string"}}}
        },
    },
    "array-of-strings": {
        "type": "object",
        "properties": {"tags": {"type": "array", "items": {"type": "string"}}},
    },
    "required": {
        "type": "object",
        "properties": {"answer": {"type": "string"}},
        "required": ["answer"],
    },
    "oneOf": {
        "type": "object",
        "properties": {
            "choice": {
                "oneOf": [
                    {"type": "string", "enum": ["a"]},
                    {"type": "string", "enum": ["b"]},
                ]
            }
        },
    },
    "anyOf": {
        "type": "object",
        "properties": {
            "choice": {
                "anyOf": [
                    {"type": "string", "enum": ["a"]},
                    {"type": "string", "enum": ["b"]},
                ]
            }
        },
    },
    "pattern": {
        "type": "object",
        "properties": {"number": {"type": "string", "pattern": "^[0-9]+$"}},
    },
    "minItems": {
        "type": "object",
        "properties": {
            "tags": {"type": "array", "items": {"type": "string"}, "minItems": 2}
        },
    },
}
COMPLETION_TEXT = "Answer with yes or no only."
CHAT_TEXT = "Answer with yes or no only."
SKY_TEXT = "Describe the sky in a sentence."
LONG_TEXT = (
    "Write a detailed 2000-word history of computing, from the abacus"
    " to modern AI. Use numbered sections."
)
ROW_FIELDS = ("probe", "form", "request", "status", "raw", "verdict_class")
Fire = Callable[[str, dict[str, Any]], tuple[int | None, str]]
GetFire = Callable[[str], tuple[int | None, str]]


def _p9_body(verb: str) -> dict[str, Any]:
    """Composes the tokenize ask's body — one verb, zero cost.

    Purpose: the P9 ask's exact shape, {"content": verb}.
    Refuses when: never — a pure composition.
    Re-run: deterministic, the same bytes for the same verb.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    return {"content": verb}


def _p1_body() -> dict[str, Any]:
    """Composes the native /completion grammar-field ask.

    Purpose: the P1 ask's exact shape — the tiny deterministic probe
    text, the ruled grammar, n_predict 32, temperature 0, seed 0.
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    return {
        "prompt": COMPLETION_TEXT,
        "grammar": GRAMMAR,
        "n_predict": 32,
        "temperature": 0,
        "seed": 0,
    }


def _chat_body() -> dict[str, Any]:
    """Composes the normal chat ask — one tiny user turn, thinking off.

    Purpose: the shared P2a/P2b base — the one user turn, temperature
    0, seed 0, chat_template_kwargs enable_thinking false.
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    return {
        "messages": [{"role": "user", "content": CHAT_TEXT}],
        "temperature": 0,
        "seed": 0,
        "chat_template_kwargs": {"enable_thinking": False},
    }


def _p2a_body() -> dict[str, Any]:
    """Composes the P2a ask — the chat body plus top-level grammar.

    Purpose: the P2a ask's exact shape — the normal chat body plus
    "grammar".
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    body = _chat_body()
    body["grammar"] = GRAMMAR
    return body


def _p2b_body() -> dict[str, Any]:
    """Composes the P2b ask — the chat body plus response_format.

    Purpose: the P2b ask's exact shape — the normal chat body plus
    response_format {"type": "grammar", "grammar": the ruled grammar}.
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    body = _chat_body()
    body["response_format"] = {"type": "grammar", "grammar": GRAMMAR}
    return body


def _p2c_body() -> dict[str, Any]:
    """Composes the P2c ask — the free-form-inviting prompt under the pin.

    Purpose: the P2c ask's exact shape — the sky prompt, the top-level
    "grammar", enable_thinking false, temperature 0, seed 0 (the model
    wants a sentence, the mask holds it to yes/no).
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet waves-fix, 2026-12-20.
    """
    return {
        "messages": [{"role": "user", "content": SKY_TEXT}],
        "temperature": 0,
        "seed": 0,
        "grammar": GRAMMAR,
        "chat_template_kwargs": {"enable_thinking": False},
    }


def _p3_body() -> dict[str, Any]:
    """Composes the reasoning-split ask — the raw pin, thinking on.

    Purpose: the P3 ask's exact shape — probe.py's PROBE_TEXT at the
    raw pin (top-level grammar), enable_thinking true,
    temperature 0, seed 0.
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    return {
        "messages": [{"role": "user", "content": PROBE_TEXT}],
        "temperature": 0,
        "seed": 0,
        "grammar": GRAMMAR,
        "chat_template_kwargs": {"enable_thinking": True},
    }


def _p4_body() -> dict[str, Any]:
    """Composes the P4 ask — the deliberately broken grammar.

    Purpose: the invalid-grammar ask's exact shape — the normal chat
    body plus the top-level "grammar" carrying the truncated rule.
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet probe-contracts, 2026-12-20.
    """
    body = _chat_body()
    body["grammar"] = BROKEN_GRAMMAR
    return body


def _p5_body() -> dict[str, Any]:
    """Composes the P5 ask — the counted-repetition grammar.

    Purpose: the P5 ask's exact shape — the normal chat body plus the
    top-level "grammar" carrying the counted form.
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet probe-contracts, 2026-12-20.
    """
    body = _chat_body()
    body["grammar"] = COUNTED_GRAMMAR
    return body


def _schema_body(construct: str, schema: dict[str, Any]) -> dict[str, Any]:
    """Composes the P6 ask — one schema construct at the sky prompt.

    Purpose: the json_schema-lane ask's exact shape — the free-form-
    inviting sky prompt, response_format {"type": "json_schema"} with
    the one-construct schema, enable_thinking false, temperature 0,
    seed 0.
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet probe-contracts, 2026-12-20.
    """
    return {
        "messages": [{"role": "user", "content": SKY_TEXT}],
        "temperature": 0,
        "seed": 0,
        "response_format": {
            "type": "json_schema",
            "json_schema": {"name": construct, "schema": schema},
        },
        "chat_template_kwargs": {"enable_thinking": False},
    }


def _p7_body(grammar: str) -> dict[str, Any]:
    """Composes the P7 ask — the tiny prompt under the given grammar.

    Purpose: the compile-tax ask's exact shape — the normal chat body
    plus the top-level "grammar" carrying the ask's grammar.
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet probe-contracts, 2026-12-20.
    """
    body = _chat_body()
    body["grammar"] = grammar
    return body


def _p8_body() -> dict[str, Any]:
    """Composes the P8 ask — the unpinned long ask, no bound key.

    Purpose: the P8 ask's exact shape — the standard chat body
    (thinking-off, temperature 0, seed 0) at the long user turn with
    NO max_tokens/n_predict key: the absent key is the probe (the
    serve's default generation bound the datum).
    Refuses when: never — a pure composition.
    Re-run: deterministic, byte-identical every time.
    Touches: nothing — a pure function.
    Provenance: packet probe-serve, 2026-12-21.
    """
    return {
        "messages": [{"role": "user", "content": LONG_TEXT}],
        "temperature": 0,
        "seed": 0,
        "chat_template_kwargs": {"enable_thinking": False},
    }


def _token_count(raw: str) -> int | None:
    """Counts the token IDs in the tokenize endpoint's served body.

    Purpose: the P9 parse — the "tokens" list's length, None when the
    body never carries the list.
    Refuses when: never — the unparsed body is None, a datum.
    Re-run: deterministic over the same raw.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    try:
        tokens = json.loads(raw)["tokens"]
    except (ValueError, KeyError, TypeError):
        return None
    if not isinstance(tokens, list):
        return None
    return len(cast(list[Any], tokens))


def _completion_legal(raw: str) -> bool:
    """Reads the /completion body's content for grammar legality.

    Purpose: the P1 legality — the served "content" yes/no.
    Refuses when: never — the unparsed body is False, a datum.
    Re-run: deterministic over the same raw.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    try:
        content = json.loads(raw)["content"]
    except (ValueError, KeyError, TypeError):
        return False
    return isinstance(content, str) and content.strip() in ("yes", "no")


def _chat_message(raw: str) -> dict[str, Any] | None:
    """Reads the chat body's first choice's message.

    Purpose: the P2/P3 parse — the message dict, None when absent.
    Refuses when: never — the unparsed body is None, a datum.
    Re-run: deterministic over the same raw.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    try:
        message = json.loads(raw)["choices"][0]["message"]
    except (ValueError, KeyError, IndexError, TypeError):
        return None
    if not isinstance(message, dict):
        return None
    return cast(dict[str, Any], message)


def _chat_legal(raw: str) -> bool:
    """Reads the chat message's content for grammar legality.

    Purpose: the P2a/P2b legality — the message's content yes/no.
    Refuses when: never — the unparsed body is False, a datum.
    Re-run: deterministic over the same raw.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    message = _chat_message(raw)
    content = message.get("content") if message else None
    return isinstance(content, str) and content.strip() in ("yes", "no")


def _counted_legal(raw: str) -> bool:
    """Reads the chat message's content for the counted form.

    Purpose: the P5 legality — the message's content exactly the
    counted shape (n= followed by three digits).
    Refuses when: never — the unparsed body is False, a datum.
    Re-run: deterministic over the same raw.
    Touches: nothing — a pure function.
    Provenance: packet probe-contracts, 2026-12-20.
    """
    message = _chat_message(raw)
    content = message.get("content") if message else None
    if not isinstance(content, str):
        return False
    text = content.strip()
    return len(text) == 5 and text.startswith("n=") and text[2:].isdigit()


def _json_legal(raw: str) -> bool:
    """Reads the chat message's content for JSON-object legality.

    Purpose: the P6 legality — the message's content parses as a
    JSON object (the schema's root shape); free-form prose is
    False, the silently-unconstrained class's own datum.
    Refuses when: never — the unparsed body is False, a datum.
    Re-run: deterministic over the same raw.
    Touches: nothing — a pure function.
    Provenance: packet probe-contracts, 2026-12-20.
    """
    message = _chat_message(raw)
    content = message.get("content") if message else None
    if not isinstance(content, str):
        return False
    try:
        parsed = json.loads(content)
    except ValueError:
        return False
    return isinstance(parsed, dict)


def _grammar_legal(raw: str, grammar: str) -> bool:
    """Reads the chat message's content against the ask's grammar.

    Purpose: the P7 legality — the content one of the trivial
    grammar's quoted literals (the alternation's own words).
    Refuses when: never — the unparsed body is False, a datum.
    Re-run: deterministic over the same inputs.
    Touches: nothing — a pure function.
    Provenance: packet probe-contracts, 2026-12-20.
    """
    message = _chat_message(raw)
    content = message.get("content") if message else None
    if not isinstance(content, str):
        return False
    literals = tuple(
        part.strip().strip('"')
        for part in grammar.split("::=", 1)[1].split("|")
    )
    return content.strip() in literals


def _p8_facts(raw: str) -> tuple[str | None, dict[str, Any] | None]:
    """Reads the chat body's finish_reason and usage totals.

    Purpose: the P8 parse — the first choice's finish_reason (length
    vs stop) and the usage dict (completion_tokens names the bound
    when finish_reason is length), the None-pair when the body never
    carries them.
    Refuses when: never — the unparsed body is a None-pair, a datum.
    Re-run: deterministic over the same raw.
    Touches: nothing — a pure function.
    Provenance: packet probe-serve, 2026-12-21.
    """
    try:
        body = json.loads(raw)
        finish = body["choices"][0]["finish_reason"]
        usage = body["usage"]
    except (ValueError, KeyError, IndexError, TypeError):
        return None, None
    if not isinstance(finish, str) or not isinstance(usage, dict):
        return None, None
    return finish, cast(dict[str, Any], usage)


def _first_divergence(left: str, right: str) -> int | None:
    """Finds the first differing character position of two strings.

    Purpose: the P10 diff — the first divergence position when the
    two contents differ, None when they are identical.
    Refuses when: never — a pure comparison.
    Re-run: deterministic over the same inputs.
    Touches: nothing — a pure function.
    Provenance: packet probe-serve, 2026-12-21.
    """
    if left == right:
        return None
    limit = min(len(left), len(right))
    for index in range(limit):
        if left[index] != right[index]:
            return index
    return limit


def _verdict_of(status: int | None, raw: str, served_ok: bool) -> str:
    """Maps one ask's outcome to its verdict class.

    Purpose: the ruled mapping — transport (the ask never served),
    refused-naming-field (400 naming the grammar field), other (any
    other 4xx/5xx), constrained (served and legal), envelope (a 200
    whose body never parses), other (a 200 whose body never satisfies).
    Refuses when: never — every outcome is a class, a datum.
    Re-run: deterministic over the same inputs.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    if status is None:
        return "transport"
    if status == 400 and "grammar" in raw:
        return "refused-naming-field"
    if status >= 400:
        return "other"
    if served_ok:
        return "constrained"
    try:
        json.loads(raw)
    except ValueError:
        return "envelope"
    return "other"


def _admitted(verdicts: tuple[str, ...]) -> bool:
    """Reads the raw lanes' verdicts for the P3 gate.

    Purpose: the auto-gate's rule — P3 fires only when a raw lane
    admitted (a constrained verdict among the four).
    Refuses when: never — the closed read is a boolean, a datum.
    Re-run: deterministic over the same verdicts.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    return "constrained" in verdicts


def _row(
    probe: str,
    form: str,
    request: dict[str, Any],
    status: int | None,
    raw: str,
    verdict_class: str,
) -> dict[str, Any]:
    """Composes one receipt row — the six fields.

    Purpose: the receipt's shape — probe, form, request, status, raw
    (the served envelope/body verbatim), verdict_class.
    Refuses when: never — a pure composition.
    Re-run: deterministic over the same inputs.
    Touches: nothing — a pure function.
    Provenance: packet waves-build, 2026-12-20.
    """
    return {
        "probe": probe,
        "form": form,
        "request": request,
        "status": status,
        "raw": raw,
        "verdict_class": verdict_class,
    }


def receipts(run: str, row: dict[str, Any]) -> None:
    """Receipts one fired ask — the row appended live at the run's home.

    Purpose: the receipt writer — one row per fired ask, appended at
    dist/probe-receipts/{run}.jsonl as it lands.
    Refuses when: never — the parent made, the row appended.
    Re-run: the run id names the file; each append is a new line.
    Touches: dist/probe-receipts/{run}.jsonl.
    Provenance: packet waves-build, 2026-12-20.
    """
    RECEIPTS.mkdir(parents=True, exist_ok=True)
    with (RECEIPTS / f"{run}.jsonl").open("a", encoding="utf-8") as log:
        log.write(json.dumps(row, sort_keys=True) + "\n")


def _post(endpoint: str, body: dict[str, Any]) -> tuple[int | None, str]:
    """Fires one POST at the ruled serve — stdlib urllib only.

    Purpose: the default transport — the endpoint at the env-driven
    base, the bearer key, SERVE_TIMEOUT honored; the transport death
    returned as (None, str) — a datum, never a raise; the HTTP error's
    body carried verbatim (the 400's own word).
    Refuses when: LLAMACPP_BASE_URL or LLAMACPP_API_KEY is absent —
    RuntimeError, the Expected / Found / Next-action message naming
    the ruled serve.
    Re-run: the ask deterministic (temperature 0, seed 0); the serve
    honors the seed when it can.
    Touches: reads the environment and the network, writes nothing.
    Provenance: packet waves-build, 2026-12-20 — serves.py's pattern.
    """
    missing = [
        name
        for name in ("LLAMACPP_BASE_URL", "LLAMACPP_API_KEY")
        if not os.environ.get(name)
    ]
    if missing:
        raise RuntimeError(
            "REFUSED — Expected: LLAMACPP_BASE_URL and LLAMACPP_API_KEY "
            "in the environment (the ruled serve: the qwen4 at "
            "llamacpp.kepric.io, grammars and thinking enabled)\n"
            f"Found: {', '.join(missing)} absent\n"
            "Next-action: export the two vars at the firing shell, then "
            "re-run — the serve is never hardcoded"
        )
    url = os.environ["LLAMACPP_BASE_URL"].rstrip("/") + endpoint
    request = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + os.environ["LLAMACPP_API_KEY"],
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=SERVE_TIMEOUT) as served:
            return 200, served.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as error:
        try:
            raw = error.read().decode("utf-8", errors="replace")
        except OSError:
            raw = str(error)
        return error.code, raw
    except OSError as error:
        return None, str(error)


def _get(endpoint: str) -> tuple[int | None, str]:
    """Fires one GET at the ruled serve — stdlib urllib only.

    Purpose: the P11 default transport — the endpoint at the
    env-driven base, the bearer key, SERVE_TIMEOUT honored; the
    transport death returned as (None, str) — a datum, never a
    raise; the HTTP error's body (a 404 among them) carried verbatim
    — the props read's refusal the honest record, never retried.
    Refuses when: LLAMACPP_BASE_URL or LLAMACPP_API_KEY is absent —
    RuntimeError, the Expected / Found / Next-action message naming
    the ruled serve.
    Re-run: the read deterministic — the props the serve's own word.
    Touches: reads the environment and the network, writes nothing.
    Provenance: packet probe-serve, 2026-12-21 — _post's pattern.
    """
    missing = [
        name
        for name in ("LLAMACPP_BASE_URL", "LLAMACPP_API_KEY")
        if not os.environ.get(name)
    ]
    if missing:
        raise RuntimeError(
            "REFUSED — Expected: LLAMACPP_BASE_URL and LLAMACPP_API_KEY "
            "in the environment (the ruled serve: the qwen4 at "
            "llamacpp.kepric.io, grammars and thinking enabled)\n"
            f"Found: {', '.join(missing)} absent\n"
            "Next-action: export the two vars at the firing shell, then "
            "re-run — the serve is never hardcoded"
        )
    url = os.environ["LLAMACPP_BASE_URL"].rstrip("/") + endpoint
    request = urllib.request.Request(
        url,
        headers={"Authorization": "Bearer " + os.environ["LLAMACPP_API_KEY"]},
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=SERVE_TIMEOUT) as served:
            return 200, served.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as error:
        try:
            raw = error.read().decode("utf-8", errors="replace")
        except OSError:
            raw = str(error)
        return error.code, raw
    except OSError as error:
        return None, str(error)


def p9(fire: Fire, run: str) -> tuple[dict[str, Any], ...]:
    """P9 tokenizes the twelve candidate verbs — zero generation cost.

    Purpose: one tokenize ask per verb at the served tokenizer surface,
    the token IDs counted per verb, every ask receipted and printed.
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic asks; the counts the serve's own word.
    Touches: fires /tokenize, appends the receipts at the run's home.
    Provenance: packet waves-build, 2026-12-20.
    """
    rows: list[dict[str, Any]] = []
    for verb in VERBS:
        body = _p9_body(verb)
        status, raw = fire("/tokenize", body)
        count = _token_count(raw)
        verdict = _verdict_of(status, raw, count is not None)
        row = _row("P9", verb, body, status, raw, verdict)
        receipts(run, row)
        rows.append(row)
        print(f"P9 {verb} count={count} verdict={verdict}", flush=True)
    return tuple(rows)


def p1(fire: Fire, run: str) -> dict[str, Any]:
    """P1 carries the grammar field to the native /completion endpoint.

    Purpose: the P1 ask — the exact body fired, the verdict mapped
    (constrained / refused-naming-field / other), the row receipted.
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic ask; the raw the serve's own word.
    Touches: fires /completion, appends the receipt.
    Provenance: packet waves-build, 2026-12-20.
    """
    body = _p1_body()
    status, raw = fire("/completion", body)
    verdict = _verdict_of(status, raw, _completion_legal(raw))
    row = _row("P1", "completion-grammar", body, status, raw, verdict)
    receipts(run, row)
    print(f"P1 completion-grammar status={status} verdict={verdict}", flush=True)
    return row


def p2a(fire: Fire, run: str) -> dict[str, Any]:
    """P2a pins the grammar as the chat endpoint's top-level field.

    Purpose: the P2a ask — the normal chat body plus "grammar", fired
    and receipted with the mapped verdict.
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic ask; the raw the serve's own word.
    Touches: fires the chat endpoint, appends the receipt.
    Provenance: packet waves-build, 2026-12-20.
    """
    body = _p2a_body()
    status, raw = fire(CHAT_ENDPOINT, body)
    verdict = _verdict_of(status, raw, _chat_legal(raw))
    row = _row("P2a", "chat-grammar", body, status, raw, verdict)
    receipts(run, row)
    print(f"P2a chat-grammar status={status} verdict={verdict}", flush=True)
    return row


def p2b(fire: Fire, run: str) -> dict[str, Any]:
    """P2b pins the grammar as the chat endpoint's response_format form.

    Purpose: the P2b ask — the normal chat body plus response_format,
    fired and receipted with the mapped verdict.
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic ask; the raw the serve's own word.
    Touches: fires the chat endpoint, appends the receipt.
    Provenance: packet waves-build, 2026-12-20.
    """
    body = _p2b_body()
    status, raw = fire(CHAT_ENDPOINT, body)
    verdict = _verdict_of(status, raw, _chat_legal(raw))
    row = _row("P2b", "chat-response-format", body, status, raw, verdict)
    receipts(run, row)
    print(f"P2b chat-response-format status={status} verdict={verdict}", flush=True)
    return row


def p2c(fire: Fire, run: str) -> dict[str, Any]:
    """P2c proves the chat-raw lane's enforcement.

    Purpose: the free-form-inviting prompt (the sky ask) at the
    top-level grammar, thinking off; the verdict mapped: constrained
    when a 200 returns grammar-legal content (the model wanted a
    sentence, the mask held it to yes/no — enforcement proven),
    other when a 200 returns free-form content (the field silently
    ignored, P6's dangerous class — the content riding raw
    verbatim), the death classes (refused-naming-field / transport /
    envelope) as ever.
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic ask; the raw the serve's own word.
    Touches: fires the chat endpoint, appends the receipt.
    Provenance: packet waves-fix, 2026-12-20.
    """
    body = _p2c_body()
    status, raw = fire(CHAT_ENDPOINT, body)
    verdict = _verdict_of(status, raw, _chat_legal(raw))
    row = _row("P2c", "chat-enforcement", body, status, raw, verdict)
    receipts(run, row)
    print(f"P2c chat-enforcement status={status} verdict={verdict}", flush=True)
    return row


def _p3(fire: Fire, run: str) -> dict[str, Any]:
    """P3 fires the reasoning-split probe — the raw pin, thinking on.

    Purpose: the P3 ask — PROBE_TEXT at the top-level grammar
    pin, enable_thinking true; the receipt records whether
    reasoning_content and content both return and whether the content
    is grammar-legal (the raw carried verbatim, the split its own
    word); constrained when both return and the content is legal.
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic ask; the raw the serve's own word.
    Touches: fires the chat endpoint, appends the receipt.
    Provenance: packet waves-build, 2026-12-20.
    """
    body = _p3_body()
    status, raw = fire(CHAT_ENDPOINT, body)
    message = _chat_message(raw)
    reasoning = bool(message and message.get("reasoning_content"))
    content = message.get("content") if message else None
    both = reasoning and isinstance(content, str) and bool(content)
    legal = isinstance(content, str) and content.strip() in ("yes", "no")
    verdict = _verdict_of(status, raw, both and legal)
    row = _row("P3", "chat-reasoning-split", body, status, raw, verdict)
    receipts(run, row)
    print(
        f"P3 chat-reasoning-split reasoning={reasoning} "
        f"both={both} legal={legal} verdict={verdict}",
        flush=True,
    )
    return row


def p4(fire: Fire, run: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """P4 receipts the serve's own refusal on a malformed grammar.

    Purpose: the invalid-grammar surface — ONE POST carrying the
    deliberately truncated rule at the ruled lane, its status and the
    400 body carried VERBATIM in raw (the refusal class: per-request
    4xx vs per-serve), then ONE valid ask (the p2a shape) confirming
    the serve survived.
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic asks; the refusal the serve's own word.
    Touches: fires the chat endpoint, appends the two receipts.
    Provenance: packet probe-contracts, 2026-12-20.
    """
    broken = _p4_body()
    status, raw = fire(CHAT_ENDPOINT, broken)
    verdict = _verdict_of(status, raw, False)
    broken_row = _row("P4", "chat-invalid-grammar", broken, status, raw, verdict)
    receipts(run, broken_row)
    print(f"P4 chat-invalid-grammar status={status} verdict={verdict}", flush=True)
    survival = _p2a_body()
    status, raw = fire(CHAT_ENDPOINT, survival)
    verdict = _verdict_of(status, raw, _chat_legal(raw))
    survival_row = _row("P4", "chat-survival", survival, status, raw, verdict)
    receipts(run, survival_row)
    print(f"P4 chat-survival status={status} verdict={verdict}", flush=True)
    return broken_row, survival_row


def p5(fire: Fire, run: str) -> dict[str, Any]:
    """P5 receipts the counted-repetition answer — the {n} dialect.

    Purpose: ONE POST at the ruled lane with the counted grammar
    (root ::= "n=" [0-9]{3}); the receipt records acceptance (200
    + the content matching the counted form — constrained) vs the
    refusal classes (the 400, not supported; the transport death).
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic ask; the raw the serve's own word.
    Touches: fires the chat endpoint, appends the receipt.
    Provenance: packet probe-contracts, 2026-12-20.
    """
    body = _p5_body()
    status, raw = fire(CHAT_ENDPOINT, body)
    verdict = _verdict_of(status, raw, _counted_legal(raw))
    row = _row("P5", "chat-counted", body, status, raw, verdict)
    receipts(run, row)
    print(f"P5 chat-counted status={status} verdict={verdict}", flush=True)
    return row


def p6(fire: Fire, run: str) -> tuple[dict[str, Any], ...]:
    """P6 receipts the schema-construct battery — the fallback lane.

    Purpose: one pinned ask per construct at the json_schema lane
    (response_format {"type": "json_schema", ...}), the free-form-
    inviting sky prompt, enable_thinking false, temperature 0 seed
    0; per construct the receipt records constrained (200 with
    JSON-object content — clean), refused-naming-field (the 400),
    other (200 with free-form content — the dangerous
    silently-unconstrained class, the content riding raw verbatim).
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic asks; the raw the serve's own word.
    Touches: fires the chat endpoint, appends the nine receipts.
    Provenance: packet probe-contracts, 2026-12-20 — the operator
    card's schema disciplines the prior expectations (plain
    schemas; anchored patterns).
    """
    rows: list[dict[str, Any]] = []
    for construct, schema in SCHEMA_CONSTRUCTS.items():
        body = _schema_body(construct, schema)
        status, raw = fire(CHAT_ENDPOINT, body)
        verdict = _verdict_of(status, raw, _json_legal(raw))
        row = _row("P6", f"json-schema-{construct}", body, status, raw, verdict)
        receipts(run, row)
        rows.append(row)
        print(f"P6 {construct} status={status} verdict={verdict}", flush=True)
    return tuple(rows)


def p7(fire: Fire, run: str) -> tuple[dict[str, Any], ...]:
    """P7 receipts the compile-tax signature — identical vs alternating.

    Purpose: six asks at the fixed tiny prompt (the p2a shape) —
    three identical-grammar asks (the same GRAMMAR), then three
    alternating-grammar asks (three different trivial grammars:
    yes/no, a/b, one/two); every ask receipted with its timings
    (the served body's own timings carried verbatim in raw) — the
    diff analysis the scorer's read (B7/B8), p7 fires and
    receipts.
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic asks; the timings the serve's own cost.
    Touches: fires the chat endpoint, appends the six receipts.
    Provenance: packet probe-contracts, 2026-12-20.
    """
    rows: list[dict[str, Any]] = []
    grammars = (GRAMMAR, GRAMMAR, GRAMMAR, GRAMMAR, *ALT_GRAMMARS)
    for index, grammar in enumerate(grammars):
        body = _p7_body(grammar)
        status, raw = fire(CHAT_ENDPOINT, body)
        verdict = _verdict_of(status, raw, _grammar_legal(raw, grammar))
        form = "chat-identical" if index < 3 else "chat-alternating"
        row = _row("P7", form, body, status, raw, verdict)
        receipts(run, row)
        rows.append(row)
        print(f"P7 {form} status={status} verdict={verdict}", flush=True)
    return tuple(rows)


def p8(fire: Fire, run: str) -> dict[str, Any]:
    """P8 receipts the serve's default generation bound — the long ask.

    Purpose: ONE chat ask — the standard chat body (thinking-off,
    temperature 0, seed 0) with NO max_tokens/n_predict key (the
    absent key is the probe) at the long user turn; the receipt
    records the finish_reason (length vs stop) and the usage totals
    (completion_tokens names the bound when finish_reason is
    length); a transport death is data — receipted honestly, never
    retried (the death itself answers: the default bound exceeds
    the timeout's reach).
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic ask; the raw the serve's own word.
    Touches: fires the chat endpoint, appends the receipt.
    Provenance: packet probe-serve, 2026-12-21.
    """
    body = _p8_body()
    status, raw = fire(CHAT_ENDPOINT, body)
    finish, usage = _p8_facts(raw)
    verdict = _verdict_of(status, raw, finish is not None)
    row = _row("P8", "chat-default-bound", body, status, raw, verdict)
    receipts(run, row)
    completion = usage.get("completion_tokens") if usage else None
    print(
        f"P8 chat-default-bound finish_reason={finish} "
        f"completion_tokens={completion} verdict={verdict}",
        flush=True,
    )
    return row


def p10(fire: Fire, run: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """P10 receipts the byte-determinism datum — the pinned ask twice.

    Purpose: the p2a shape (the top-level grammar, thinking-off,
    the CHAT_TEXT, temperature 0 seed 0) fired TWICE — two receipt
    rows (forms chat-determinism-a / chat-determinism-b), both raws
    riding whole; the run prints one summary line: identical or
    differing (+ the first divergence position when differing).
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic asks; the contents the serve's own word.
    Touches: fires the chat endpoint, appends the two receipts.
    Provenance: packet probe-serve, 2026-12-21.
    """
    body = _p2a_body()
    rows: list[dict[str, Any]] = []
    contents: list[str] = []
    for form in ("chat-determinism-a", "chat-determinism-b"):
        status, raw = fire(CHAT_ENDPOINT, body)
        verdict = _verdict_of(status, raw, _chat_legal(raw))
        row = _row("P10", form, body, status, raw, verdict)
        receipts(run, row)
        rows.append(row)
        message = _chat_message(raw)
        content = message.get("content") if message else None
        contents.append(content if isinstance(content, str) else "")
        print(f"P10 {form} status={status} verdict={verdict}", flush=True)
    divergence = _first_divergence(contents[0], contents[1])
    if divergence is None:
        print("P10 chat-determinism identical", flush=True)
    else:
        print(
            f"P10 chat-determinism differing first_divergence={divergence}",
            flush=True,
        )
    return rows[0], rows[1]


def p11(get: GetFire, run: str) -> dict[str, Any]:
    """P11 receipts the served window — the props read.

    Purpose: ONE GET at the serve's /props (the llama-server
    root-level props endpoint, the same URL root the /completion
    and /tokenize probes use); the receipt records the status and
    the raw whole (the props JSON — n_ctx or its equivalent
    wherever it rides); a 404 is data: receipted, never retried
    (the props read's refusal the honest record; the long-context
    fallback a later ruling, never this build's).
    Refuses when: never — a death is a receipted row.
    Re-run: deterministic read; the props the serve's own word.
    Touches: fires the GET, appends the receipt.
    Provenance: packet probe-serve, 2026-12-21.
    """
    status, raw = get("/props")
    try:
        parsed = json.loads(raw)
    except ValueError:
        parsed = None
    verdict = _verdict_of(status, raw, isinstance(parsed, dict))
    row = _row("P11", "props", {}, status, raw, verdict)
    receipts(run, row)
    print(f"P11 props status={status} verdict={verdict}", flush=True)
    return row


def waves(
    fire: Fire | None = None,
    run: str | None = None,
    get: GetFire | None = None,
) -> tuple[dict[str, Any], ...]:
    """Waves the lane probes in route order — every ask receipted.

    Purpose: P9 first, then P1, P2a, P2b, P2c, then P3 auto-gated on a
    lane's admission, then P4, P5, P6, P7 (the contract probes), then
    P8, P10, P11 (the serve-fact probes); every fired ask one
    receipt row, appended live; the run id the UTC timestamp (the
    house form); every receipt returned.
    Refuses when: the default transport's env absence (the ruled serve
    named). Nothing else: a death is a receipted row.
    Re-run: a run-time instrument — the receipts the serve's own word.
    Touches: fires the served endpoints, writes the receipts at the
    run's home.
    Provenance: packets waves-build + probe-contracts + probe-serve,
    2026-12-20/21.
    """
    fired = _post if fire is None else fire
    the_get = _get if get is None else get
    the_run = run or datetime.now(timezone.utc).isoformat()
    rows: list[dict[str, Any]] = []
    rows.extend(p9(fired, the_run))
    rows.append(p1(fired, the_run))
    rows.append(p2a(fired, the_run))
    rows.append(p2b(fired, the_run))
    rows.append(p2c(fired, the_run))
    if _admitted(tuple(row["verdict_class"] for row in rows[-4:])):
        rows.append(_p3(fired, the_run))
    rows.extend(p4(fired, the_run))
    rows.append(p5(fired, the_run))
    rows.extend(p6(fired, the_run))
    rows.extend(p7(fired, the_run))
    rows.append(p8(fired, the_run))
    rows.extend(p10(fired, the_run))
    rows.append(p11(the_get, the_run))
    return tuple(rows)


def main() -> int:
    """Fires the wave and prints the run's map — the entry idiom.

    Purpose: the run id minted (the house form), the wave fired, the
    receipts home and every row's verdict printed (the grade's read).
    Refuses when: the env absence — the refusal printed, exit 1,
    never a traceback.
    Re-run: the run id names the receipts home.
    Touches: fires the wave, writes the receipts, prints to stdout.
    Provenance: packet waves-build, 2026-12-20.
    """
    run = datetime.now(timezone.utc).isoformat()
    try:
        rows = waves(run=run)
    except RuntimeError as refused:
        print(refused)
        return 1
    print(f"run: {run}")
    print(f"receipts: {RECEIPTS / (run + '.jsonl')}")
    for row in rows:
        print(f"{row['probe']} {row['form']} {row['verdict_class']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
