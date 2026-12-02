"""Judge the measured inventory against the frozen ceiling — the verdict.

Purpose:
    Judge the density of a dispatch text: run_decomp(text, config,
    **overrides) measures the text — the kwarg > config > preset
    precedence — and returns the verdict mapping, the four consumed
    fields (expected / found / next_action / exit_code) plus the
    lane field and ok. The task lane refuses fat dispatches
    doctrine-shaped (exit 1); the prompt tier measures and never
    refuses (exit 0 — a veto is the consumer's policy).

Refuses when:
    The task lane's measured count exceeds the ceiling — exit 1, the
    Found line carrying the measured count + the dialects that
    produced it + the true items (the found-line law); an unknown or
    wrongly-typed override raises TypeError.

Re-run:
    Deterministic: the same inputs produce the same verdict every
    time — no clock, no randomness, no environment read.

Touches:
    src/kepric_decomp/judge.py alone; the measurement imported from
    measure, the config from configure.

Provenance:
    jikko (execute), packet engine/build, 2026-12-02 — the seam
    schema-compatible per H2 (the four consumed fields unchanged),
    the lane field per H11.
"""

import dataclasses

from .configure import DecompConfig
from .measure import measure

_NEXT_ACTION_PASS = "proceed with the dispatch (one sized ask)"
_NEXT_ACTION_PROMPT = (
    "proceed with the dispatch (the prompt tier measures; a veto is "
    "the consumer's policy)"
)


def resolve(
    config: DecompConfig | None, overrides: dict[str, object]
) -> DecompConfig:
    """Resolve the effective config — kwarg over config over preset;
    an unknown override key or a wrongly-typed value raises
    TypeError, the preset never mutated."""
    base = config if config is not None else DecompConfig()
    for key, value in overrides.items():
        if key not in ("max_p", "dispatch_cues", "lane"):
            raise TypeError(f"unknown override {key!r}")
        if key == "max_p" and (
            isinstance(value, bool) or not isinstance(value, int)
        ):
            raise TypeError("max_p must be an int")
        if key == "dispatch_cues" and not isinstance(value, bool):
            raise TypeError("dispatch_cues must be a bool")
        if key == "lane" and value not in ("task", "prompt"):
            raise TypeError("lane must be 'task' or 'prompt'")
    return dataclasses.replace(base, **overrides)


def run_decomp(
    text: str,
    config: DecompConfig | None = None,
    **overrides: object,
) -> dict[str, object]:
    """Run the decomposition gate over the text — measure the work
    items it bundles, refuse the fat ones doctrine-shaped, return
    the verdict mapping (expected / found / next_action / exit_code
    / lane / ok)."""
    resolved = resolve(config, overrides)
    inventory = measure(text, resolved)
    expected = (
        f"at most {resolved.max_p} work items per dispatch "
        f"(the policy ceiling, max_p={resolved.max_p})"
    )
    found = inventory.render()
    if resolved.lane == "prompt":
        return {
            "expected": expected,
            "found": found,
            "next_action": _NEXT_ACTION_PROMPT,
            "exit_code": 0,
            "ok": True,
            "lane": "prompt",
        }
    if inventory.count > resolved.max_p:
        return {
            "expected": expected,
            "found": found,
            "next_action": (
                "decompose the dispatch into separate dispatches of one "
                "work item each, one at a time (the ceiling, "
                f"max_p={resolved.max_p}, is policy)"
            ),
            "exit_code": 1,
            "ok": False,
            "lane": "task",
        }
    return {
        "expected": expected,
        "found": found,
        "next_action": _NEXT_ACTION_PASS,
        "exit_code": 0,
        "ok": True,
        "lane": "task",
    }
