"""Pin the waves module's deterministic surfaces — the offline probes.

Purpose:
    The waves module's deterministic pins, NO network: the request-body
    composition per probe (the exact bodies); the verdict-class mapping
    (constrained / refused-naming-field / transport / envelope /
    other); p9's token-count parse; the P3 auto-gate logic (fires only
    on admission); the receipt row's shape and its live-appended home;
    the wave's route order (P9 before P1/P2a/P2b/P2c before the gated
    P3, then P4/P5/P6/P7 — the contract probes) and the P3 split
    receipt; the P4 broken-grammar body + the survival ask, P5's
    counted body + both verdict classes, P6's per-construct schemas +
    the three classes, P7's six-ask order + the identical/alternating
    grammars, P8's unpinned body + the finish/usage facts, P10's
    double-fire + both summary lines, P11's GET shape + the 404 as
    data, the census 39 fired / 38 gated-off — every fixture offline,
    the env vars absent never mattering (the fake transport injected,
    the default fire never reached at the firing tests).

Refuses when:
    A pin fails — the assertion names the surface and the expectation.

Re-run:
    uv run pytest tests/test_waves.py — deterministic, no network, no
    serve; the fake transport's canned bodies the fixtures.

Touches:
    tests/test_waves.py alone; reads the waves module and probe.py's
    PROBE_TEXT.

Provenance:
    jikko (execute), packet waves-build, effort qwen-grammar-eval,
    2026-12-20 — the build's verification, test_harness.py's pattern;
    grown packet probe-contracts, 2026-12-20 (the contract probes).
    Grown packet probe-serve, 2026-12-21 (the serve-fact probes).
"""

import json
import sys
from pathlib import Path
from typing import Any

import pytest

import kepric_decomp.harness.waves as waves_module
from kepric_decomp.harness.probe import PROBE_TEXT
from kepric_decomp.harness.waves import (
    ALT_GRAMMARS,
    BROKEN_GRAMMAR,
    CHAT_ENDPOINT,
    CHAT_TEXT,
    COMPLETION_TEXT,
    COUNTED_GRAMMAR,
    GRAMMAR,
    LONG_TEXT,
    ROW_FIELDS,
    SCHEMA_CONSTRUCTS,
    SKY_TEXT,
    VERBS,
    p1,
    p2a,
    p2b,
    p2c,
    p4,
    p5,
    p6,
    p7,
    p8,
    p9,
    p10,
    p11,
    waves,
)


class FakeFire:
    """The offline transport — the canned answers, the calls recorded."""

    def __init__(
        self,
        completion: tuple[int | None, Any] = (200, {"content": "yes"}),
        chat: tuple[int | None, Any] = (
            200,
            {"choices": [{"message": {"content": "yes"}}]},
        ),
    ) -> None:
        self.completion = completion
        self.chat = chat
        self.calls: list[tuple[str, dict[str, Any]]] = []

    def __call__(self, endpoint: str, body: dict[str, Any]) -> tuple[int | None, str]:
        self.calls.append((endpoint, body))
        if endpoint == "/tokenize":
            return 200, json.dumps({"tokens": [1, 2, 3]})
        canned = self.completion if endpoint == "/completion" else self.chat
        status, payload = canned
        raw = payload if isinstance(payload, str) else json.dumps(payload)
        return status, raw


class SeqFire:
    """The sequenced transport — one canned answer per call, recorded."""

    def __init__(self, canned: list[tuple[int | None, Any]]) -> None:
        self.canned = list(canned)
        self.calls: list[tuple[str, dict[str, Any]]] = []

    def __call__(self, endpoint: str, body: dict[str, Any]) -> tuple[int | None, str]:
        self.calls.append((endpoint, body))
        status, payload = self.canned.pop(0)
        raw = payload if isinstance(payload, str) else json.dumps(payload)
        return status, raw


class FakeGet:
    """The offline GET transport — the canned props, the calls recorded."""

    def __init__(
        self,
        props: tuple[int | None, Any] = (
            200,
            {"default_generation_settings": {"n_ctx": 4096}},
        ),
    ) -> None:
        self.props = props
        self.calls: list[str] = []

    def __call__(self, endpoint: str) -> tuple[int | None, str]:
        self.calls.append(endpoint)
        status, payload = self.props
        raw = payload if isinstance(payload, str) else json.dumps(payload)
        return status, raw


def test_the_request_bodies_per_probe(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The body-composition pin — every probe's exact ask, P9's roster."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    fire = FakeFire()
    p9(fire, "bodies-run")
    assert fire.calls == [
        ("/tokenize", {"content": verb}) for verb in VERBS
    ]
    p1(fire, "bodies-run")
    assert fire.calls[-1] == (
        "/completion",
        {
            "prompt": COMPLETION_TEXT,
            "grammar": GRAMMAR,
            "n_predict": 32,
            "temperature": 0,
            "seed": 0,
        },
    )
    p2a(fire, "bodies-run")
    assert fire.calls[-1] == (
        CHAT_ENDPOINT,
        {
            "messages": [{"role": "user", "content": CHAT_TEXT}],
            "temperature": 0,
            "seed": 0,
            "chat_template_kwargs": {"enable_thinking": False},
            "grammar": GRAMMAR,
        },
    )
    p2b(fire, "bodies-run")
    assert fire.calls[-1] == (
        CHAT_ENDPOINT,
        {
            "messages": [{"role": "user", "content": CHAT_TEXT}],
            "temperature": 0,
            "seed": 0,
            "chat_template_kwargs": {"enable_thinking": False},
            "response_format": {"type": "grammar", "grammar": GRAMMAR},
        },
    )
    p2c(fire, "bodies-run")
    assert fire.calls[-1] == (
        CHAT_ENDPOINT,
        {
            "messages": [{"role": "user", "content": SKY_TEXT}],
            "temperature": 0,
            "seed": 0,
            "grammar": GRAMMAR,
            "chat_template_kwargs": {"enable_thinking": False},
        },
    )
    gated = FakeFire()
    waves(fire=gated, run="p3-body-run", get=FakeGet())
    assert gated.calls[16] == (
        CHAT_ENDPOINT,
        {
            "messages": [{"role": "user", "content": PROBE_TEXT}],
            "temperature": 0,
            "seed": 0,
            "grammar": GRAMMAR,
            "chat_template_kwargs": {"enable_thinking": True},
        },
    )


def test_the_verdict_class_mapping(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The verdict-class pin — constrained, refused-naming-field,
    transport, envelope, the other data (the mapping read through the
    public row)."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    cases = (
        ((200, {"content": "yes"}), "constrained"),
        ((400, "unknown field: grammar not allowed"), "refused-naming-field"),
        ((None, "connection refused"), "transport"),
        ((200, "never-json"), "envelope"),
        ((500, "the serve's word"), "other"),
        ((400, "a refusal never naming the field"), "other"),
        ((200, {"content": "maybe"}), "other"),
    )
    for canned, expected in cases:
        fire = FakeFire(completion=canned)
        row = p1(fire, "verdict-run")
        assert row["verdict_class"] == expected, canned


def test_p9_the_token_count_parse(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The P9 parse pin — the tokens list counted, the rest None (the
    private parse reached through sys.modules — strict pyright's
    private-usage law honored, zero suppressions); the count printed
    and the verdict constrained at the public roundtrip."""
    module = sys.modules["kepric_decomp.harness.waves"]
    assert module._token_count(json.dumps({"tokens": [1, 2, 3]})) == 3
    assert module._token_count(json.dumps({"tokens": []})) == 0
    assert module._token_count(json.dumps({"ids": [1]})) is None
    assert module._token_count(json.dumps({"tokens": "no list"})) is None
    assert module._token_count("never-json") is None
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    fire = FakeFire()
    rows = p9(fire, "count-run")
    assert len(rows) == 12
    assert all(row["verdict_class"] == "constrained" for row in rows)
    assert "P9 GET count=3" in capsys.readouterr().out


def test_the_p3_auto_gate_fires_only_on_admission(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The gate pin — no admission, no P3; the first admission fires
    it once (the private predicate reached through sys.modules)."""
    module = sys.modules["kepric_decomp.harness.waves"]
    assert module._admitted(("transport", "other")) is False
    assert module._admitted(("transport", "constrained")) is True
    assert module._admitted(("other", "refused-naming-field")) is False
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    dead = FakeFire(completion=(None, "boom"), chat=(None, "boom"))
    rows = waves(fire=dead, run="gate-dead-run", get=FakeGet())
    assert [row["probe"] for row in rows] == (
        ["P9"] * 12
        + ["P1", "P2a", "P2b", "P2c"]
        + ["P4", "P4", "P5"]
        + ["P6"] * 9
        + ["P7"] * 6
        + ["P8", "P10", "P10", "P11"]
    )
    admitted = FakeFire()
    rows = waves(fire=admitted, run="gate-live-run", get=FakeGet())
    assert [row["probe"] for row in rows][12:17] == (
        ["P1", "P2a", "P2b", "P2c", "P3"]
    )


def test_the_receipt_row_shape_and_live_home(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The receipt pin — the six fields, the row appended live at the
    run's home, one line per fired ask."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    fire = FakeFire(
        chat=(
            200,
            {"choices": [{"message": {"content": "yes", "reasoning_content": "hmm"}}]},
        )
    )
    rows = waves(fire=fire, run="shape-run", get=FakeGet())
    assert len(rows) == 39
    for row in rows:
        assert tuple(sorted(row)) == tuple(sorted(ROW_FIELDS))
        assert row["status"] == 200
    home = tmp_path / "probe-receipts" / "shape-run.jsonl"
    lines = home.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 39
    assert json.loads(lines[0])["probe"] == "P9"
    assert json.loads(lines[16])["probe"] == "P3"
    assert json.loads(lines[16])["verdict_class"] == "constrained"
    assert json.loads(lines[-1])["probe"] == "P11"


def test_the_wave_route_order_and_request_pins(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The route-order pin — P9's twelve, then the three lanes, then
    the gated P3, then the lane-contract probes (P4's two asks, P5,
    P6's nine, P7's six); temperature 0 seed 0 on every generation
    ask, the P3 ask thinking-on at PROBE_TEXT, P6's asks the sky
    text under json_schema, P7's grammars identical then alternating."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    fire = FakeFire()
    waves(fire=fire, run="order-run", get=FakeGet())
    endpoints = [endpoint for endpoint, _ in fire.calls]
    assert endpoints[:12] == ["/tokenize"] * 12
    assert endpoints[12] == "/completion"
    assert endpoints[13:] == [CHAT_ENDPOINT] * 25
    bodies = [body for _, body in fire.calls]
    assert [body["content"] for body in bodies[:12]] == list(VERBS)
    for body in bodies[12:]:
        assert body["temperature"] == 0
        assert body["seed"] == 0
    assert bodies[15]["messages"] == [{"role": "user", "content": SKY_TEXT}]
    assert bodies[15]["chat_template_kwargs"] == {"enable_thinking": False}
    assert bodies[16]["messages"] == [{"role": "user", "content": PROBE_TEXT}]
    assert bodies[16]["chat_template_kwargs"] == {"enable_thinking": True}
    assert bodies[17]["grammar"] == BROKEN_GRAMMAR
    assert bodies[18]["grammar"] == GRAMMAR
    assert bodies[19]["grammar"] == COUNTED_GRAMMAR
    for body in bodies[20:29]:
        assert body["messages"] == [{"role": "user", "content": SKY_TEXT}]
        assert body["response_format"]["type"] == "json_schema"
        assert body["chat_template_kwargs"] == {"enable_thinking": False}
    assert [body["grammar"] for body in bodies[29:32]] == [GRAMMAR] * 3
    assert [body["grammar"] for body in bodies[32:35]] == [GRAMMAR, *ALT_GRAMMARS]
    assert bodies[35]["messages"] == [{"role": "user", "content": LONG_TEXT}]
    assert "max_tokens" not in bodies[35]
    assert "n_predict" not in bodies[35]
    assert bodies[35]["chat_template_kwargs"] == {"enable_thinking": False}
    assert bodies[36]["grammar"] == GRAMMAR
    assert bodies[37]["grammar"] == GRAMMAR
    assert bodies[36]["messages"] == [{"role": "user", "content": CHAT_TEXT}]
    assert bodies[37]["messages"] == [{"role": "user", "content": CHAT_TEXT}]


def test_the_p3_split_receipt(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The P3 receipt pin — the split recorded in the raw, the
    constrained verdict at both-returns-legal, the other at the
    reasoning-absent and the illegal-content answers."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    split = FakeFire(
        chat=(
            200,
            {"choices": [{"message": {"content": "no", "reasoning_content": "thinking"}}]},
        )
    )
    rows = waves(fire=split, run="split-run", get=FakeGet())
    p3_row = rows[16]
    assert p3_row["probe"] == "P3"
    assert p3_row["verdict_class"] == "constrained"
    message = json.loads(p3_row["raw"])["choices"][0]["message"]
    assert message["reasoning_content"] == "thinking"
    assert message["content"] == "no"
    absent = FakeFire()
    rows = waves(fire=absent, run="absent-run", get=FakeGet())
    assert rows[16]["probe"] == "P3"
    assert rows[16]["verdict_class"] == "other"
    illegal = FakeFire(
        chat=(
            200,
            {"choices": [{"message": {"content": "maybe", "reasoning_content": "thinking"}}]},
        )
    )
    rows = waves(fire=illegal, run="illegal-run", get=FakeGet())
    assert rows[16]["probe"] == "P3"
    assert rows[16]["verdict_class"] == "other"


def test_p2c_the_enforcement_verdicts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The P2c pin — constrained on legal content, other on free-form
    content (the field silently ignored, P6's dangerous class — the
    content riding raw verbatim), the death classes as ever."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    legal = FakeFire()
    rows = waves(fire=legal, run="p2c-legal-run", get=FakeGet())
    assert rows[15]["probe"] == "P2c"
    assert rows[15]["verdict_class"] == "constrained"
    free = FakeFire(
        chat=(
            200,
            {"choices": [{"message": {"content": "The sky is blue and vast."}}]},
        )
    )
    rows = waves(fire=free, run="p2c-free-run", get=FakeGet())
    p2c_row = rows[15]
    assert p2c_row["verdict_class"] == "other"
    assert "The sky is blue and vast." in p2c_row["raw"]
    dead = FakeFire(chat=(None, "boom"))
    rows = waves(fire=dead, run="p2c-dead-run", get=FakeGet())
    assert rows[15]["verdict_class"] == "transport"
    refused = FakeFire(chat=(400, "unknown field: grammar not allowed"))
    rows = waves(fire=refused, run="p2c-refused-run", get=FakeGet())
    assert rows[15]["verdict_class"] == "refused-naming-field"


def test_p4_the_invalid_grammar_surface(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The P4 pin — the broken body (the truncated rule), the 400's own
    word verbatim in raw, then the survival ask (the p2a shape): the
    per-request refusal proven by the second ask's constrained
    verdict."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    fire = SeqFire(
        [
            (400, "failed to parse grammar: unexpected end of rule"),
            (200, {"choices": [{"message": {"content": "yes"}}]}),
        ]
    )
    broken_row, survival_row = p4(fire, "p4-run")
    assert fire.calls[0] == (
        CHAT_ENDPOINT,
        {
            "messages": [{"role": "user", "content": CHAT_TEXT}],
            "temperature": 0,
            "seed": 0,
            "chat_template_kwargs": {"enable_thinking": False},
            "grammar": BROKEN_GRAMMAR,
        },
    )
    assert broken_row["status"] == 400
    assert "failed to parse grammar" in broken_row["raw"]
    assert broken_row["verdict_class"] == "refused-naming-field"
    assert fire.calls[1] == (
        CHAT_ENDPOINT,
        {
            "messages": [{"role": "user", "content": CHAT_TEXT}],
            "temperature": 0,
            "seed": 0,
            "chat_template_kwargs": {"enable_thinking": False},
            "grammar": GRAMMAR,
        },
    )
    assert survival_row["verdict_class"] == "constrained"


def test_p5_the_counted_repetition_verdicts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The P5 pin — the counted body (root ::= "n=" [0-9]{3}), the
    counted legality parse, both verdict classes: acceptance (200
    with the content n=DDD → constrained) and the refusal (the 400
    naming grammar → refused-naming-field)."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    module = sys.modules["kepric_decomp.harness.waves"]
    assert module._counted_legal(
        json.dumps({"choices": [{"message": {"content": "n=042"}}]})
    )
    assert not module._counted_legal(
        json.dumps({"choices": [{"message": {"content": "n=42"}}]})
    )
    assert not module._counted_legal(
        json.dumps({"choices": [{"message": {"content": "yes"}}]})
    )
    assert not module._counted_legal("never-json")
    accepted = FakeFire(
        chat=(200, {"choices": [{"message": {"content": "n=042"}}]})
    )
    row = p5(accepted, "p5-accept-run")
    assert row["verdict_class"] == "constrained"
    refused = FakeFire(
        chat=(400, "failed to parse grammar: counted repetition not supported")
    )
    row = p5(refused, "p5-refuse-run")
    assert row["verdict_class"] == "refused-naming-field"
    assert refused.calls[0] == (
        CHAT_ENDPOINT,
        {
            "messages": [{"role": "user", "content": CHAT_TEXT}],
            "temperature": 0,
            "seed": 0,
            "chat_template_kwargs": {"enable_thinking": False},
            "grammar": COUNTED_GRAMMAR,
        },
    )
    assert COUNTED_GRAMMAR == 'root ::= "n=" [0-9]{3}'


def test_p6_the_schema_construct_battery(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The P6 pin — the nine constructs' minimal one-field schemas (the
    plain-schemas and anchored-pattern disciplines), each ask the sky
    text under the json_schema pin, and the three classes: clean
    (constrained), the 400 (refused-naming-field), free-form content
    (other — the dangerous silently-unconstrained class)."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    module = sys.modules["kepric_decomp.harness.waves"]
    assert module._json_legal(
        json.dumps({"choices": [{"message": {"content": '{"answer": "yes"}'}}]})
    )
    assert not module._json_legal(
        json.dumps({"choices": [{"message": {"content": "The sky is blue."}}]})
    )
    assert not module._json_legal("never-json")
    assert tuple(SCHEMA_CONSTRUCTS) == (
        "enum",
        "additionalProperties-false",
        "nested-object",
        "array-of-strings",
        "required",
        "oneOf",
        "anyOf",
        "pattern",
        "minItems",
    )
    assert (
        SCHEMA_CONSTRUCTS["pattern"]["properties"]["number"]["pattern"]
        == "^[0-9]+$"
    )
    clean = {"choices": [{"message": {"content": '{"answer": "yes"}'}}]}
    fire = FakeFire(chat=(200, clean))
    rows = p6(fire, "p6-clean-run")
    assert len(rows) == 9
    assert all(row["verdict_class"] == "constrained" for row in rows)
    for index, (construct, schema) in enumerate(SCHEMA_CONSTRUCTS.items()):
        endpoint, body = fire.calls[index]
        assert endpoint == CHAT_ENDPOINT
        assert body["messages"] == [{"role": "user", "content": SKY_TEXT}]
        assert body["chat_template_kwargs"] == {"enable_thinking": False}
        assert body["response_format"] == {
            "type": "json_schema",
            "json_schema": {"name": construct, "schema": schema},
        }
    free = FakeFire(
        chat=(200, {"choices": [{"message": {"content": "The sky is blue."}}]})
    )
    rows = p6(free, "p6-free-run")
    assert all(row["verdict_class"] == "other" for row in rows)
    assert "The sky is blue." in rows[0]["raw"]
    refused = FakeFire(
        chat=(400, "failed to convert grammar from json_schema")
    )
    rows = p6(refused, "p6-refused-run")
    assert all(row["verdict_class"] == "refused-naming-field" for row in rows)


def test_p7_the_compile_tax_signature(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The P7 pin — six asks at the fixed tiny prompt (the p2a
    shape): three identical (the same GRAMMAR), then three
    alternating (the three trivial grammars in order); every ask's
    row carries the grammar-aware verdict, the timings riding the
    raw verbatim, the diff the scorer's read."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    module = sys.modules["kepric_decomp.harness.waves"]
    assert module._grammar_legal(
        json.dumps({"choices": [{"message": {"content": "a"}}]}),
        'root ::= "a" | "b"',
    )
    assert not module._grammar_legal(
        json.dumps({"choices": [{"message": {"content": "yes"}}]}),
        'root ::= "a" | "b"',
    )
    assert ALT_GRAMMARS == ('root ::= "a" | "b"', 'root ::= "one" | "two"')
    fire = SeqFire(
        [
            (200, {"choices": [{"message": {"content": "yes"}}]}),
            (200, {"choices": [{"message": {"content": "no"}}]}),
            (200, {"choices": [{"message": {"content": "yes"}}]}),
            (200, {"choices": [{"message": {"content": "yes"}}]}),
            (200, {"choices": [{"message": {"content": "a"}}]}),
            (200, {"choices": [{"message": {"content": "two"}}]}),
        ]
    )
    rows = p7(fire, "p7-run")
    assert len(rows) == 6
    assert [row["form"] for row in rows] == ["chat-identical"] * 3 + [
        "chat-alternating"
    ] * 3
    grammars = [body["grammar"] for _, body in fire.calls]
    assert grammars == [GRAMMAR] * 4 + list(ALT_GRAMMARS)
    for row in rows:
        assert row["request"]["messages"] == [
            {"role": "user", "content": CHAT_TEXT}
        ]
        assert row["request"]["chat_template_kwargs"] == {"enable_thinking": False}
        assert row["verdict_class"] == "constrained"


def test_p8_the_default_generation_bound(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The P8 pin — the unpinned body (the absent max_tokens/
    n_predict key at the long ask), the finish_reason and usage
    totals read from the raw, the transport death receipted as
    data."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    length = FakeFire(
        chat=(
            200,
            {
                "choices": [
                    {
                        "message": {"content": "1. The abacus"},
                        "finish_reason": "length",
                    }
                ],
                "usage": {"completion_tokens": 4096, "total_tokens": 4100},
            },
        )
    )
    row = p8(length, "p8-length-run")
    assert row["probe"] == "P8"
    assert row["form"] == "chat-default-bound"
    assert row["verdict_class"] == "constrained"
    assert json.loads(row["raw"])["choices"][0]["finish_reason"] == "length"
    assert json.loads(row["raw"])["usage"]["completion_tokens"] == 4096
    endpoint, body = length.calls[0]
    assert endpoint == CHAT_ENDPOINT
    assert body["messages"] == [{"role": "user", "content": LONG_TEXT}]
    assert "max_tokens" not in body
    assert "n_predict" not in body
    assert body["temperature"] == 0
    assert body["seed"] == 0
    assert body["chat_template_kwargs"] == {"enable_thinking": False}
    out = capsys.readouterr().out
    assert "finish_reason=length completion_tokens=4096" in out
    stop = FakeFire(
        chat=(
            200,
            {
                "choices": [
                    {"message": {"content": "yes"}, "finish_reason": "stop"}
                ],
                "usage": {"completion_tokens": 1, "total_tokens": 5},
            },
        )
    )
    row = p8(stop, "p8-stop-run")
    assert row["verdict_class"] == "constrained"
    assert "finish_reason=stop" in capsys.readouterr().out
    dead = FakeFire(chat=(None, "timed out"))
    row = p8(dead, "p8-dead-run")
    assert row["verdict_class"] == "transport"
    assert row["status"] is None
    assert "finish_reason=None" in capsys.readouterr().out


def test_p10_the_byte_determinism_datum(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The P10 pin — the p2a shape fired twice, two rows (the a/b
    forms) with both raws riding whole, the identical case printing
    identical, the differing case printing the divergence."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    identical = SeqFire(
        [
            (200, {"choices": [{"message": {"content": "yes"}}]}),
            (200, {"choices": [{"message": {"content": "yes"}}]}),
        ]
    )
    row_a, row_b = p10(identical, "p10-identical-run")
    assert row_a["probe"] == "P10"
    assert [row_a["form"], row_b["form"]] == [
        "chat-determinism-a",
        "chat-determinism-b",
    ]
    assert row_a["raw"] == row_b["raw"]
    assert len(identical.calls) == 2
    for _, body in identical.calls:
        assert body["messages"] == [{"role": "user", "content": CHAT_TEXT}]
        assert body["grammar"] == GRAMMAR
        assert body["temperature"] == 0
        assert body["seed"] == 0
        assert body["chat_template_kwargs"] == {"enable_thinking": False}
    assert "P10 chat-determinism identical" in capsys.readouterr().out
    differing = SeqFire(
        [
            (200, {"choices": [{"message": {"content": "yes"}}]}),
            (200, {"choices": [{"message": {"content": "no"}}]}),
        ]
    )
    row_a, row_b = p10(differing, "p10-differing-run")
    assert row_a["raw"] != row_b["raw"]
    assert (
        "P10 chat-determinism differing first_divergence=0"
        in capsys.readouterr().out
    )


def test_p11_the_props_read(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The P11 pin — ONE GET at /props through the fake transport,
    the status and raw whole receipted (the props JSON's n_ctx), the
    404 receipted as data (never retried), the transport death as
    ever."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    get = FakeGet()
    row = p11(get, "p11-run")
    assert get.calls == ["/props"]
    assert row["probe"] == "P11"
    assert row["form"] == "props"
    assert row["request"] == {}
    assert row["status"] == 200
    assert row["verdict_class"] == "constrained"
    assert json.loads(row["raw"])["default_generation_settings"]["n_ctx"] == 4096
    assert "P11 props status=200" in capsys.readouterr().out
    missing = FakeGet(props=(404, '{"error": "not found"}'))
    row = p11(missing, "p11-404-run")
    assert missing.calls == ["/props"]
    assert row["status"] == 404
    assert row["raw"] == '{"error": "not found"}'
    assert row["verdict_class"] == "other"
    dead = FakeGet(props=(None, "boom"))
    row = p11(dead, "p11-dead-run")
    assert row["verdict_class"] == "transport"
    assert len(dead.calls) == 1


def test_the_default_fire_refuses_without_the_env(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The env-absence pin — the default transport's refusal, the
    ruled serve named, never a traceback (the only test the default
    fire reaches)."""
    monkeypatch.delenv("LLAMACPP_BASE_URL", raising=False)
    monkeypatch.delenv("LLAMACPP_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="REFUSED"):
        waves(run="env-run")
