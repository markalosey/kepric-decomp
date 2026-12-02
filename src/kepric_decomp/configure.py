"""Configure the gate's presets — the frozen ceiling, the cue split.

Purpose:
    Configure the checking policy: DecompConfig, a frozen dataclass
    (a mutation attempt refuses with FrozenInstanceError) whose bare
    constructor IS the plain preset (cues off), plain() naming it
    and cued() turning the dispatch cues on — the ceiling max_p
    frozen at 2, the lane task by default. The explicit config is
    the only source: no environment variable is ever read
    (env-proof).

Refuses when:
    A mutation attempt on a preset refuses (the frozen-dataclass
    law); every other refusal belongs to the judging verbs, never
    here.

Re-run:
    Construct freely — the presets are pure values; the same call
    returns the same value every time.

Touches:
    src/kepric_decomp/configure.py alone.

Provenance:
    jikko (execute), packet engine/build, 2026-12-02 — the plain
    rename per the naming law: "Plain configures the single-ask
    checking preset — no dispatch cues, the recognized list dialects
    alone decide, the frozen ceiling unchanged."
"""

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class DecompConfig:
    """Configure the checking policy — the frozen preset pair.

    Fields:
        max_p: the policy ceiling, 2 frozen by composition.
        dispatch_cues: whether the cue-gated dialects count.
        lane: the verdict's lane, task or prompt.
    """

    max_p: int = 2
    dispatch_cues: bool = False
    lane: Literal["task", "prompt"] = "task"

    @classmethod
    def plain(cls) -> "DecompConfig":
        """Plain configures the single-ask checking preset — no dispatch cues, the recognized list dialects alone decide, the frozen ceiling unchanged."""
        return cls()

    @classmethod
    def cued(cls) -> "DecompConfig":
        """Cued configures the dispatch-cue preset — the cue-gated dialects on, the frozen ceiling unchanged."""
        return cls(dispatch_cues=True)
