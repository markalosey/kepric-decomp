"""Probes the live serve's thinking mode at the pinned ask.

Purpose:
    The probe carries both thinking forms (Q-harness-serve's
    capability rider): the ON form the new lane (the serve runs
    grammars and thinking simultaneously — the exercise), the
    disabled form the fallback. One pinned ask per form at a
    tiny deterministic probe text; the split read from the raw
    (the reasoning_content and the content); the verdict named
    per form (clean when the content is the pin's JSON, derailed
    when the mask corrupted the stream, death when the serve
    died); the chosen form named by rule, never judgment: ON
    clean → thinking-on; else → disabled (the third outcome —
    a death or a derailed ON defaults to the disabled form, the
    battery never blocked). The probe re-fires at every battery
    (the mutable serve — the form re-earned, never assumed).

Refuses when:
    The environment's absence — serve_ask's own refusal (the
    two vars named). Nothing else: a dead serve is a death
    verdict, never a crash.

Re-run:
    The probe fires the live serve — a run-time instrument, its
    receipt the serve's own word; both forms' raw carried
    verbatim for the audit.

Touches:
    src/kepric_decomp/harness/probe.py alone at the composition;
    reads strategy-ask.md (the system turn), fires the serve
    through serve_ask, writes nothing.

Provenance:
    jikko (execute), packet harness/probe, effort
    kepric-decomp-strategies, 2026-12-18 — the one-item law's
    seventh sized ask (amendment 64); the composition the
    convenor's (Q-harness-ruling's probe rulings: both forms,
    the third outcome, the per-battery re-fire).
"""

import json
import pathlib
from dataclasses import dataclass

from kepric_decomp.harness.serves import Measured, serve_ask

ASK_PATH = pathlib.Path(__file__).parent / "strategy-ask.md"

PROBE_TEXT = (
    "Ship the release notes for the package. For the version "
    "number, either 0.3.0 or 0.2.2 — your design choice, with "
    "its reason. Update the changelog section."
)


@dataclass(frozen=True)
class ProbeResult:
    """ProbeResult carries the probe's receipt — both forms'
    verdicts (clean / derailed / death), the reasoning presence
    at the ON form, the chosen form (the rule's word, never
    judgment), and both raws verbatim."""

    on_verdict: str
    off_verdict: str
    on_reasoning: bool
    chosen: str
    raw_on: str
    raw_off: str


def _split_of(measured: Measured) -> tuple[str, bool]:
    """One form's verdict and reasoning presence — the raw parsed
    (the reasoning_content and the content), the legality the
    pin's own shape (the JSON carrying the strategy key)."""
    if measured.death is not None:
        return "death", False
    try:
        envelope = json.loads(measured.raw)
        message = envelope["choices"][0]["message"]
    except (ValueError, KeyError, IndexError, TypeError):
        return "derailed", False
    reasoning = message.get("reasoning_content")
    content = message.get("content")
    legal = False
    if isinstance(content, str) and content:
        try:
            parsed = json.loads(content)
        except ValueError:
            parsed = None
        legal = isinstance(parsed, dict) and "strategy" in parsed
    if not legal:
        return "derailed", bool(reasoning)
    return "clean", bool(reasoning)


def probe() -> ProbeResult:
    """Probes both forms at the live serve — the rule's choice
    named (ON clean → thinking-on; a death or a derailed ON →
    the disabled form, the third outcome; the battery never
    blocked on the probe)."""
    system = ASK_PATH.read_text(encoding="utf-8")
    messages = (("system", system), ("user", PROBE_TEXT))
    on = serve_ask(messages, pinned=True, enable_thinking=True)
    off = serve_ask(messages, pinned=True, enable_thinking=False)
    on_verdict, on_reasoning = _split_of(on)
    off_verdict, _ = _split_of(off)
    chosen = "thinking-on" if on_verdict == "clean" else "disabled"
    return ProbeResult(
        on_verdict=on_verdict,
        off_verdict=off_verdict,
        on_reasoning=on_reasoning,
        chosen=chosen,
        raw_on=on.raw,
        raw_off=off.raw,
    )


def main() -> int:
    """Fires the probe and prints the receipt — the exit 0 whole (a
    derailed or dead form is the probe's finding, priced at the
    chosen form, never the probe's failure)."""
    result = probe()
    print(
        f"probe: on={result.on_verdict} "
        f"(reasoning={'present' if result.on_reasoning else 'absent'}), "
        f"off={result.off_verdict}, chosen={result.chosen}"
    )
    print(f"raw on: {result.raw_on}")
    print(f"raw off: {result.raw_off}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
