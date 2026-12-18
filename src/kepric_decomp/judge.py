"""Judge the measured inventory against the frozen ceiling — the verdict.

Purpose:
    Judge the density of a dispatch text: run_decomp(text, config,
    **overrides) measures the text — the kwarg > config > preset
    precedence — and returns the verdict mapping, the four consumed
    fields (expected / found / next_action / exit_code) plus the
    lane field, ok, the advisory report (the choice-language
    density, lane-indexed, threshold-free), and the strategy field
    (the ruled strategy keyed to the stable mix: the per-decision
    split, the class split, the per-item split, or None — the
    healthy mix silent). The task lane refuses
    doctrine-shaped on two ruled classes — fat dispatches and,
    under the cues, offloaded choices (exit 1); the prompt tier
    measures and never refuses (exit 0 — a veto is the
    consumer's policy).

Refuses when:
    The task lane's measured count exceeds the ceiling — exit 1, the
    Found line carrying the measured count + the dialects that
    produced it + the true items (the found-line law); an unknown or
    wrongly-typed override raises TypeError.
    Under the cues, the second refusal class: an offloaded choice
    (a live fork plus an offload phrase in its sentence — the
    purity law), exit 1 with the class split as the next action.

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
    shinko (convenor), the signal-arc release, 2026-12-11 — the
    purity veto between the prompt lane and the ceiling (the
    resolution-state rule, Q-release-accumulator's ruling), the
    advisory report at every verdict (Q-release-verbs' ruling).
"""

import dataclasses
import re

from .configure import DecompConfig
from .measure import measure

_NEXT_ACTION_PASS = "proceed with the dispatch (one sized ask)"
_NEXT_ACTION_PROMPT = (
    "proceed with the dispatch (the prompt tier measures; a veto is "
    "the consumer's policy)"
)
_EXPECTED_PURITY = (
    "one kind per dispatch: a decision dispatch or an action "
    "dispatch (an offloaded choice is a decision dispatch's work "
    "inside an action dispatch - the purity law)"
)
_NEXT_ACTION_CLASS_SPLIT = (
    "decompose into the decision dispatch (route the choice to the "
    "ruling party, one ruling sought) and the action dispatches "
    "(one sized ask each)"
)

_IMPERATIVE_INITIAL = (
    "read",
    "apply",
    "file",
    "return",
    "fire",
    "compose",
    "recommend",
)
_CHOICE_VERBS = (
    "decide", "decides", "decided", "deciding",
    "choose", "chooses", "chose", "chosen", "choosing",
    "evaluate", "evaluates", "evaluated", "evaluating",
    "recommend", "recommends", "recommended", "recommending",
)
_DECISION_NOUNS = (
    "candidate", "candidates", "decision", "decisions",
    "default", "defaults", "option", "options",
    "verdict", "verdicts", "ruling", "rulings",
)
_SENTENCE_LEAD = re.compile(r"(?:^|[.!?]\s+|\n)([a-z]+)")
_WORD = re.compile(r"[a-z]+")


def _advisory(text: str) -> dict[str, int]:
    """The three-class choice-language density — advisory, never
    items, never vetoes (Q-release-verbs' ruling: the signal
    separates lanes and styles, never fat from thin)."""
    lowered = text.lower()
    leads = _SENTENCE_LEAD.findall(lowered)
    words = _WORD.findall(lowered)
    return {
        "imperative_initial": sum(
            1 for lead in leads if lead in _IMPERATIVE_INITIAL
        ),
        "choice_verbs": sum(
            1 for word in words if word in _CHOICE_VERBS
        ),
        "decision_nouns": sum(
            1 for word in words if word in _DECISION_NOUNS
        ),
    }


def _render_strategy(advisory: dict[str, int]) -> str | None:
    """Render the ruled strategy keyed to the advisory's stable mix
    (Q-renderer-design's ruling): the offload forks first — the
    per-decision split at two or more, the class split at one —
    then the counted cueless core, the per-item split at three or
    more; the healthy mix passes silent (None, never bytes; the
    staging discipline rides the refusal path, never a member)."""
    if advisory["offloaded_forks"] >= 2:
        return "per-decision-split"
    if advisory["offloaded_forks"] == 1:
        return "class-split"
    if advisory["counted_items"] >= 3:
        return "per-item-split"
    return None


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
    advisory = _advisory(text)
    advisory["offloaded_forks"] = inventory.offloaded_forks
    advisory["resolved_forks"] = inventory.resolved_forks
    advisory["counted_items"] = inventory.counted_items
    strategy = _render_strategy(advisory)
    if resolved.lane == "prompt":
        return {
            "expected": expected,
            "found": found,
            "next_action": _NEXT_ACTION_PROMPT,
            "exit_code": 0,
            "ok": True,
            "lane": "prompt",
            "strategy": strategy,
            "advisory": advisory,
        }
    if inventory.offload:
        return {
            "expected": _EXPECTED_PURITY,
            "found": found,
            "next_action": _NEXT_ACTION_CLASS_SPLIT,
            "exit_code": 1,
            "ok": False,
            "lane": "task",
            "strategy": strategy,
            "advisory": advisory,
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
            "strategy": strategy,
            "advisory": advisory,
        }
    return {
        "expected": expected,
        "found": found,
        "next_action": _NEXT_ACTION_PASS,
        "exit_code": 0,
        "ok": True,
        "lane": "task",
        "strategy": strategy,
        "advisory": advisory,
    }
