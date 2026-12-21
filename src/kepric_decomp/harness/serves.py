"""Serve the asks at the ruled serve, stdlib urllib only — the client.

Purpose:
    One function composes and fires every ask at the ruled serve: the
    endpoint and key read from the environment (LLAMACPP_BASE_URL /
    LLAMACPP_API_KEY) at run time, never hardcoded; the bearer auth; the
    per-request pin (response_format, the strategy grammar's json_schema)
    toggled by the ask's lane; the thinking mode carried by the
    request's chat_template_kwargs (the probe's both-forms lane);
    the raw-GBNF grammar carried as the top-level "grammar" field
    (the P2a/P2c-proven form, the arms' chat-raw lane) — pinned XOR
    grammar refused loudly at ONE enforcement site (the operator
    card's law: never mix response_format and the grammar field in
    one request); grammar=None the default: the standing path
    byte-identical;
    temperature 0 and seed 0 pinned on every request (the determinism
    law — the batteries comparable). The serve's
    death is a MEASURED empty, never a crash: the transport classes
    (HTTP error, connection, timeout, malformed envelope) are caught,
    named, and returned as data — the raw body carried verbatim; only
    the environment's absence refuses (doctrine-shaped).

Refuses when:
    LLAMACPP_BASE_URL or LLAMACPP_API_KEY is absent from the environment —
    RuntimeError, the Expected / Found / Next-action message naming the
    missing var and the ruled serve. Nothing else refuses: a dead serve
    is a measured empty, the death class named in the return.

Re-run:
    Deterministic at the request's composition (temperature 0, seed 0);
    the serve honors the seed when it can — the receipt carries the raw
    verbatim either way.

Touches:
    src/kepric_decomp/harness/serves.py alone; reads the environment and
    the network, writes nothing.

Provenance:
    jikko (execute), packet harness/serves, effort
    kepric-decomp-strategies, 2026-12-18 — the one-item law's third
    sized ask (amendment 64); the composition the convenor's
    (Q-harness-ruling's shape, the brief's unit (b) carried).
    The thinking lane added 2026-12-18 (the probe's rider — the
    enable_thinking parameter, the both-forms law carried).
    jikko (execute), packet build/b5-b7, effort qwen-grammar-eval,
    2026-12-21 — the grammar parameter (the fire-design ruling's
    client extension; the 581-receipt path byte-identical at
    grammar=None — the operator card's don't-mix law enforced at
    one site).
"""

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass

SERVE_TIMEOUT = 300.0

STRATEGY_JSON_SCHEMA: dict[str, object] = {
    "type": "json_schema",
    "json_schema": {
        "name": "strategy",
        "schema": {
            "type": "object",
            "properties": {
                "strategy": {
                    "type": "string",
                    "enum": [
                        "class-split",
                        "per-decision-split",
                        "per-item-split",
                        "staging-discipline",
                    ],
                },
                "items": {
                    "type": "array",
                    "items": {"type": "string"},
                },
                "reason": {"type": "string"},
            },
            "required": ["strategy", "items", "reason"],
            "additionalProperties": False,
        },
    },
}


@dataclass(frozen=True)
class Measured:
    """Measured carries one ask's return — the content the parse consumes,
    the finish reason, the transport-death class when the serve died,
    and the raw body verbatim."""

    content: str | None
    finish: str
    death: str | None
    raw: str


def serve_ask(
    messages: tuple[tuple[str, str], ...],
    pinned: bool,
    enable_thinking: bool = True,
    grammar: str | None = None,
) -> Measured:
    """Serve one ask at the ruled serve — the pin toggling the
    response_format, the thinking mode toggled by the caller (the
    probe's both-forms lane), the death classes measured, never
    raised. The grammar parameter carries the raw-GBNF form as
    the top-level "grammar" field (the arms' chat-raw lane);
    pinned XOR grammar refused loudly (the operator card's law,
    one enforcement site — never mix response_format and the
    grammar field in one request)."""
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
    if pinned and grammar is not None:
        raise ValueError(
            "REFUSED — Expected: pinned XOR grammar, never both "
            "(the operator card's law: never mix response_format "
            "and the grammar field in one request)\n"
            "Found: pinned=True with a grammar given\n"
            "Next-action: send the json_schema pin alone "
            "(pinned=True, grammar=None) or the raw-GBNF grammar "
            "alone (pinned=False, grammar=<the rendered grammar>)"
        )
    body: dict[str, object] = {
        "messages": [
            {"role": role, "content": content}
            for role, content in messages
        ],
        "temperature": 0,
        "seed": 0,
    }
    if pinned:
        body["response_format"] = STRATEGY_JSON_SCHEMA
    if grammar is not None:
        body["grammar"] = grammar
    body["chat_template_kwargs"] = {"enable_thinking": enable_thinking}
    url = (
        os.environ["LLAMACPP_BASE_URL"].rstrip("/")
        + "/v1/chat/completions"
    )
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
            raw = served.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as error:
        return Measured(
            content=None,
            finish="error",
            death=f"http-{error.code}",
            raw=str(error),
        )
    except OSError as error:
        return Measured(
            content=None,
            finish="error",
            death="transport",
            raw=str(error),
        )
    try:
        envelope = json.loads(raw)
        choice = envelope["choices"][0]
        content = choice["message"]["content"]
        finish = str(choice.get("finish_reason") or "unknown")
    except (ValueError, KeyError, IndexError, TypeError):
        return Measured(
            content=None,
            finish="error",
            death="envelope",
            raw=raw,
        )
    return Measured(
        content=content if isinstance(content, str) else None,
        finish=finish,
        death=None,
        raw=raw,
    )
