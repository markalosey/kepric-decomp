"""Pin the waves module's deterministic surfaces — the offline probes.

Purpose:
    The waves module's deterministic pins, NO network: the request-body
    composition per probe (the exact bodies); the verdict-class mapping
    (constrained / refused-naming-field / transport / envelope /
    other); p9's token-count parse; the P3 auto-gate logic (fires only
    on admission); the receipt row's shape and its live-appended home;
    the wave's route order (P9 before P1/P2a/P2b/P2c before the gated P3)
    and the P3 split receipt — every fixture offline, the env vars
    absent never mattering (the fake transport injected, the default
    fire never reached at the firing tests).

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
    2026-12-20 — the build's verification, test_harness.py's pattern.
"""

import json
import sys
from pathlib import Path
from typing import Any

import pytest

import kepric_decomp.harness.waves as waves_module
from kepric_decomp.harness.probe import PROBE_TEXT
from kepric_decomp.harness.waves import (
    CHAT_ENDPOINT,
    CHAT_TEXT,
    COMPLETION_TEXT,
    GRAMMAR,
    ROW_FIELDS,
    SKY_TEXT,
    VERBS,
    p1,
    p2a,
    p2b,
    p2c,
    p9,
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
    waves(fire=gated, run="p3-body-run")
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
    rows = waves(fire=dead, run="gate-dead-run")
    assert [row["probe"] for row in rows] == (
        ["P9"] * 12 + ["P1", "P2a", "P2b", "P2c"]
    )
    admitted = FakeFire()
    rows = waves(fire=admitted, run="gate-live-run")
    assert [row["probe"] for row in rows][-5:] == (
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
    rows = waves(fire=fire, run="shape-run")
    assert len(rows) == 17
    for row in rows:
        assert tuple(sorted(row)) == tuple(sorted(ROW_FIELDS))
        assert row["status"] == 200
    home = tmp_path / "probe-receipts" / "shape-run.jsonl"
    lines = home.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 17
    assert json.loads(lines[0])["probe"] == "P9"
    assert json.loads(lines[-1])["probe"] == "P3"
    assert json.loads(lines[-1])["verdict_class"] == "constrained"


def test_the_wave_route_order_and_request_pins(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The route-order pin — P9's twelve, then the three lanes, then
    the gated P3; temperature 0 seed 0 on every generation ask, the
    P3 ask thinking-on at PROBE_TEXT."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    fire = FakeFire()
    waves(fire=fire, run="order-run")
    endpoints = [endpoint for endpoint, _ in fire.calls]
    assert endpoints[:12] == ["/tokenize"] * 12
    assert endpoints[12:] == [
        "/completion",
        CHAT_ENDPOINT,
        CHAT_ENDPOINT,
        CHAT_ENDPOINT,
        CHAT_ENDPOINT,
    ]
    bodies = [body for _, body in fire.calls]
    assert [body["content"] for body in bodies[:12]] == list(VERBS)
    for body in bodies[12:]:
        assert body["temperature"] == 0
        assert body["seed"] == 0
    assert bodies[15]["messages"] == [{"role": "user", "content": SKY_TEXT}]
    assert bodies[15]["chat_template_kwargs"] == {"enable_thinking": False}
    assert bodies[16]["messages"] == [{"role": "user", "content": PROBE_TEXT}]
    assert bodies[16]["chat_template_kwargs"] == {"enable_thinking": True}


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
    rows = waves(fire=split, run="split-run")
    p3_row = rows[-1]
    assert p3_row["probe"] == "P3"
    assert p3_row["verdict_class"] == "constrained"
    message = json.loads(p3_row["raw"])["choices"][0]["message"]
    assert message["reasoning_content"] == "thinking"
    assert message["content"] == "no"
    absent = FakeFire()
    rows = waves(fire=absent, run="absent-run")
    assert rows[-1]["probe"] == "P3"
    assert rows[-1]["verdict_class"] == "other"
    illegal = FakeFire(
        chat=(
            200,
            {"choices": [{"message": {"content": "maybe", "reasoning_content": "thinking"}}]},
        )
    )
    rows = waves(fire=illegal, run="illegal-run")
    assert rows[-1]["probe"] == "P3"
    assert rows[-1]["verdict_class"] == "other"


def test_p2c_the_enforcement_verdicts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The P2c pin — constrained on legal content, other on free-form
    content (the field silently ignored, P6's dangerous class — the
    content riding raw verbatim), the death classes as ever."""
    monkeypatch.setattr(waves_module, "RECEIPTS", tmp_path / "probe-receipts")
    legal = FakeFire()
    rows = waves(fire=legal, run="p2c-legal-run")
    assert rows[15]["probe"] == "P2c"
    assert rows[15]["verdict_class"] == "constrained"
    free = FakeFire(
        chat=(
            200,
            {"choices": [{"message": {"content": "The sky is blue and vast."}}]},
        )
    )
    rows = waves(fire=free, run="p2c-free-run")
    p2c_row = rows[15]
    assert p2c_row["verdict_class"] == "other"
    assert "The sky is blue and vast." in p2c_row["raw"]
    dead = FakeFire(chat=(None, "boom"))
    rows = waves(fire=dead, run="p2c-dead-run")
    assert rows[15]["verdict_class"] == "transport"
    refused = FakeFire(chat=(400, "unknown field: grammar not allowed"))
    rows = waves(fire=refused, run="p2c-refused-run")
    assert rows[15]["verdict_class"] == "refused-naming-field"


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
