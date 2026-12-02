<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — battery/cure

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T16:05:33Z |
| 2 | report | jikko | 2026-12-02T16:07:50Z |
## Reported by jikko — 2026-12-02T16:07:50Z

# jikko report — packet battery/cure: THE RULED ONE-LINE CURE APPLIED, THE STRUCTURAL CLASS GONE

## The exact line, before and after (quoted from disk, first-hand)

BEFORE (tests/test_golden_battery.py:119, the ruled defect — the bare-dict isinstance narrow producing dict[Unknown, Unknown] against the declared dict[str, object]):

    return verdict

AFTER (the cure, an annotation — behavior-identical, one line added, the return carrying the annotated name; no new import, no cast, no suppression):

    mapping: dict[str, object] = verdict
    return mapping

The lines around the cure, untouched and quoted: line 118 `        assert key in verdict, f"the verdict body must carry {key!r}"` stands as born; the helper's signature (:114 `def _assert_doctrine(verdict: object) -> dict[str, object]:`), the isinstance assert (:116), and the DOCTRINE_KEYS loop (:117-118) all byte-identical — the cure touches the narrowed view's return alone. The runtime behavior is identical: the same dict object returns (the annotation is inert at runtime), the same assert fires on non-mappings, every call site unchanged. The file: 520 → 521 lines, exactly the one inserted line.

## The read-back's four legs (all first-hand at this seat's own instruments)

(a) PYRIGHT (the lint wrapper's typecheck op — `uvx pyright` over the tree): the structural class GONE — the :119 reportUnknownVariableType error is absent; the count 9 → 8, the 8 remaining ALL the pytest-environment class (the import at :50:8 + MonkeyPatch/delenv/setenv/raises Unknowns at :281/:284/:287/:288/:289/:319 — their line numbers shifted +1, exactly the inserted line's prediction), their class riding repack's dev legs exactly as the ruling composes; NEVER a suppression. The engine's share over src/: ZERO errors (no src/ error in the output at all).

(b) RUFF (`uv run ruff check .` via the wrapper's check op): `All checks passed!` — zero findings, zero suppressions (no type: ignore, no noqa — the annotation is a declared type, never a suppression).

(c) THE PINS' LITERAL COMPARISONS UNTOUCHED (grep over the battery, 26 matches, every one compared against the authored bytes): the doctrine constants byte-identical at their authored lines above the cure — EXPECTED_CEILING_TWO :96, FOUND_EMPTY :99, NEXT_ACTION_PASS :101, NEXT_ACTION_REFUSE_TWO :104, NEXT_ACTION_PROMPT_LANE :109; the found-line inline literals byte-identical below the cure, each at its authored line +1 (the inserted line's exact shift) — "2 work items counted from numbered lines: " :137, "3 work items counted from numbered lines: " :155 and :410 (the check's), "3 work items counted from inline markers: " :210, "6 work items counted from the apply-all declaration: " :232, the store-forms literal :359; all fifteen test functions present by name (pins 1/2/3/4/7/8/9/10/11, the four pin-12 tests, the lane test :499, the determinism test :518) — the ten pins and every expected shape untouched, the battery still THE composed spec.

(d) THE LINE BEFORE AND AFTER: quoted above (the cure at :119-120; :118 before and :121 the blank line after — both as born).

## The one finding, named

The patch channel's own pyright leg still fails to spawn (`Failed to spawn: pyright` — the [project]-less tree's known shape, FR-MEM-0002's class, the repack rider's cure); the type verdict's real instrument fired green through the wrapper's typecheck op, and the channel's findings rode every application's output honestly. No other finding: one patch, applied clean, one hunk, zero refusals this packet.

## Left open (honestly)

- The 8 pytest-environment errors remain exactly as ruled — their class rides repack's dev legs (the one-act's named riders), never this cure.
- The battery's green RUN remains the gate's act (kensho's instrument at the engine-gate; pytest absent at this tree until the dev legs land).
- Zero store writes beyond this report event; zero git; the old package read never — the cure is one authored annotation, zero bytes from kepric-clarity.
