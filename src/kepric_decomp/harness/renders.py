"""Renders the ratified registry into one static GBNF string per arm.

Purpose:
    The grammar as derived state: renders(arm) selects the registry's
    ratified entries per the ruled arm sets (B: GET, CHECK, MAKE, FIX
    · C: EXTRACT, VERIFY, DIFF, TRANSFORM · D: BISECT, FALSIFY,
    CORROBORATE — the loads.py roster precedent, the module's ruled
    data) and emits ONE static GBNF string per arm — deterministic
    given the registry bytes (the same registry renders the same
    grammar bytes; the grammar_hash the provenance habit), the
    structural self-check fired at every render (the client-side
    compile-check at compose time — the serve does not reliably
    refuse a malformed render, P4's law; load-bearing never
    optional), and no verb entering the grammar except through
    ratification — the registry the single mutation surface, the
    grammar never (regenerated, never hand-edited).

Refuses when:
    An unknown arm (the three ruled arms named); an arm's verb missing
    its ratification (a staged or absent entry refuses loudly, naming
    the ratification lane); the structural self-check's breaches (an
    undefined or orphaned nonterminal, an empty verb-op alternation,
    an unbalanced literal, a malformed rule line, a duplicate rule)
    — each the three-line Expected/Found/Next-action form, never a
    silent null.

Re-run:
    Deterministic given the registry's bytes — the same registry
    renders byte-identical grammars (hashable; the grammar_hash
    stable); the module writes nothing (the grammar as derived
    state, never a tree file).

Touches:
    src/kepric_decomp/harness/renders.py alone; reads the registry
    through validates (the ratified entries alone served), writes
    nothing.

Provenance:
    jikko (execute), packet build/b2-b3, effort qwen-grammar-eval,
    2026-12-21 — the B2 build per amendment 61's naming and the
    envelope ruling (Q-grammar-ablation's 10th) with the valency
    ruling (the 7th); the byte-exact layout the build's draft, pinned
    by the hash and judged at the validate-render gate.
    jikko (execute), packet build/b5-b7, effort qwen-grammar-eval,
    2026-12-21 — the B5 plan parameter (amendment 66's naming, the
    fire-design ruling): the plan block a framing constant of the
    same grammar (plan ::= "\n<plan>\n" payload "\n</plan>", exactly
    one, before the dispatches), the grammar_hash pinning each
    (arm, plan) pair; ARM_SETS unchanged (the plan is not a verb).
"""

import hashlib
import pathlib
import re

from kepric_decomp.harness.validates import REGISTRY_PATH, Entry, validates

ARM_SETS: dict[str, tuple[str, ...]] = {
    "B": ("GET", "CHECK", "MAKE", "FIX"),
    "C": ("EXTRACT", "VERIFY", "DIFF", "TRANSFORM"),
    "D": ("BISECT", "FALSIFY", "CORROBORATE"),
}
ARMS: tuple[str, ...] = ("B", "C", "D")


def _refusal(expected: str, found: str, next_action: str) -> ValueError:
    """Purpose:
        One refusal's envelope built — Expected, Found, Next-action,
        the three lines (the doctrine shape, never a silent null);
        the caller raises it.
    Refuses when:
        Nothing — the builder; the raise at the caller is the
        refusal.
    Re-run:
        Deterministic — the same three inputs build the same message
        bytes.
    Touches:
        Nothing — a pure builder.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the validates.py refusal
        precedent's shape, one builder for the render's refusal
        classes.
    """
    return ValueError(
        f"REFUSED — Expected: {expected}\n"
        f"Found: {found}\n"
        f"Next-action: {next_action}"
    )


def grammar_hash(grammar: str) -> str:
    """Purpose:
        The grammar's provenance hash — sha256 over the grammar's
        bytes, the first 12 hex (the provenance habit): the same
        registry bytes pin the same hash, the render's identity
        receipted without restating the grammar.
    Refuses when:
        Nothing — a pure derivation over the string given.
    Re-run:
        Deterministic — the same grammar string hashes to the same
        12 hex.
    Touches:
        Nothing — a pure derivation.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the validate-render gate's
        hash-equality condition served (the grammar_hash provenance
        habit, CL R21).
    """
    return hashlib.sha256(grammar.encode("utf-8")).hexdigest()[:12]


def _rule_id(verb: str) -> str:
    """Purpose:
        One verb's op-rule id — "op-" plus the verb lowercased
        (op-get, op-check, ...), the ruled envelope's naming.
    Refuses when:
        Nothing — a pure derivation over the verb given.
    Re-run:
        Deterministic — the same verb derives the same id.
    Touches:
        Nothing — a pure derivation.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the envelope ruling's
        op-rule naming (verb-op's alternatives).
    """
    return "op-" + verb.lower()


def _op_rule(entry: Entry) -> str:
    """Purpose:
        One verb's op rule — the <verb> literal, then the entry's
        satellites in the ruled order: the bare role-words as
        single-line safe-line directives, the slice-bearing names
        (the _slice suffix or the slice_ prefix) as multi-line
        payloads under the </-prefix exclusion (DIFF's slice_a
        before slice_b honored); the rule's last piece unterminated
        (the dispatch rule's close literal supplies the newline —
        the byte-exact layout the build's draft per §a).
    Refuses when:
        Nothing — the composition is pure; the structural check
        judges the composed grammar at the render.
    Re-run:
        Deterministic given the entry's fields — the same entry
        derives the same rule bytes.
    Touches:
        Nothing — a pure derivation over the entry given.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the envelope ruling's
        per-op shape (the satellites-design.md valency table).
    """
    parts = [f'"<verb>{entry.verb}</verb>\\n"']
    for position, name in enumerate(entry.satellites):
        last = position == len(entry.satellites) - 1
        if name.endswith("_slice") or name.startswith("slice_"):
            parts.append(f'"<{name}>\\n"')
            parts.append("payload")
            parts.append(
                f'"\\n</{name}>\\n"' if not last else f'"\\n</{name}>"'
            )
        else:
            parts.append(f'"<{name}>"')
            parts.append("safe-line")
            parts.append(
                f'"</{name}>\\n"' if not last else f'"</{name}>"'
            )
    return f"{_rule_id(entry.verb)} ::= " + " ".join(parts)


def _grammar_of(entries: tuple[Entry, ...], plan: bool) -> str:
    """Purpose:
        The arm's grammar composed — root ::= dispatch+ (minimum
        one, unbounded), the wrapper rule, the verb-op alternation
        (the arm's entries in the arm-set order), each entry's op
        rule, and the two content classes (safe-line, payload) —
        ONE static GBNF string.
        The plan parameter toggles the plan block: at plan=True
        root ::= plan dispatch+ and the plan rule composed (the
        plan block FIRST, exactly one, before the dispatches —
        plan-then-work the semantic claim, never optional); at
        plan=False the standing form — the grammar_hash pinning
        each (arm, plan) pair.
    Refuses when:
        Nothing here — the composition is pure; the structural
        check judges the composed bytes at the render.
    Re-run:
        Deterministic given the entries — the same entries in the
        same order compose the same grammar bytes.
    Touches:
        Nothing — a pure derivation over the entries given.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the ruled envelope's shape
        (renderer-design.md's wrapper and cardinality sections);
        the byte-exact layout the build's draft, pinned by the
        hash.
        The plan parameter per the fire-design ruling (packet
        build/b5-b7, 2026-12-21 — the plan rule rides the
        plan=True form alone; the standing bytes unchanged).
    """
    lines = [
        "root ::= plan dispatch+" if plan else "root ::= dispatch+",
    ]
    if plan:
        lines.append('plan ::= "\\n<plan>\\n" payload "\\n</plan>"')
    lines.extend(
        [
            'dispatch ::= "\\n<dispatch>\\n" verb-op "\\n</dispatch>"',
            "verb-op ::= "
            + " | ".join(_rule_id(entry.verb) for entry in entries),
        ]
    )
    lines.extend(_op_rule(entry) for entry in entries)
    lines.append("safe-line ::= [^<\\n]+")
    lines.append('payload ::= ([^<] | "<" [^/])*')
    return "\n".join(lines) + "\n"


def _checked_structure(grammar: str) -> None:
    """Purpose:
        The structural self-check — the renderer's own validation
        that the render is well-formed: every rule line carrying
        its ::= separator, no rule name twice, root and verb-op
        defined, the verb-op alternation nonempty and complete
        (every defined rule save root referenced), every quoted
        literal paired, and every referenced nonterminal
        resolving to a defined rule — a bad render refuses
        loudly at the compose, never passes silently (P4's law:
        the serve does not reliably refuse a malformed render).
    Refuses when:
        A line without the ::= separator; a duplicate rule name;
        root or verb-op absent; an empty verb-op alternation; an
        orphaned rule (never referenced); an odd quote count on a
        rule's right side; a referenced nonterminal with no
        defining rule — each the three-line
        Expected/Found/Next-action form.
    Re-run:
        Deterministic given the grammar string — the same bytes
        check to the same verdict; writes nothing.
    Touches:
        Nothing — a pure check over the string given.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the validate-render gate's
        load-bearing condition (the client-side compile-check at
        compose time, stdlib-only).
    """
    rules: dict[str, str] = {}
    for line in grammar.strip("\n").split("\n"):
        name, separator, rest = line.partition(" ::= ")
        if not separator:
            raise _refusal(
                "every grammar line a rule carrying ' ::= '",
                f"{line!r}",
                "the renderer composes rule lines only — a "
                "malformed line is a renderer defect, never a "
                "serve problem",
            )
        if name in rules:
            raise _refusal(
                "each rule name once",
                f"{name!r} again",
                "the renderer composes one rule per name — a "
                "duplicate is a renderer defect",
            )
        rules[name] = rest
    for required in ("root", "verb-op"):
        if required not in rules:
            raise _refusal(
                f"the grammar defining {required!r}",
                "absent",
                "the ruled envelope defines root and verb-op — a "
                "missing rule is a renderer defect",
            )
    if not any(alt.strip() for alt in rules["verb-op"].split("|")):
        raise _refusal(
            "the verb-op alternation carrying at least one "
            "nonempty alternative",
            f"{rules['verb-op']!r}",
            "an arm renders at least one ratified verb — an "
            "empty alternation means the arm's set resolved "
            "to nothing",
        )
    referenced: set[str] = set()
    for name, rest in rules.items():
        if rest.count('"') % 2:
            raise _refusal(
                f"the rule {name!r}'s literals balanced (paired "
                "quotes)",
                f"{rest!r}",
                "an unbalanced literal is a renderer defect — "
                "the serve cannot be trusted to refuse it",
            )
        bare = re.sub(
            r"\[[^\]]*\]", " ", re.sub(r'"[^"]*"', " ", rest)
        )
        for reference in re.findall(r"[a-z][a-z0-9-]*", bare):
            if reference not in rules:
                raise _refusal(
                    f"the rule {name!r}'s nonterminal "
                    f"{reference!r} resolving to a defined rule",
                    f"{reference!r} undefined",
                    "every referenced nonterminal must be defined "
                    "— an undefined reference is a renderer "
                    "defect",
                )
            referenced.add(reference)
    orphaned = set(rules) - referenced - {"root"}
    if orphaned:
        raise _refusal(
            "every defined rule save root referenced by another "
            "(the alternation complete)",
            f"the orphaned {sorted(orphaned)}",
            "the verb-op alternation carries every op rule — an "
            "orphaned rule is a renderer defect",
        )


def renders(arm: str, path: pathlib.Path | None = None, plan: bool = False) -> str:
    """Purpose:
        The public render — the arm's verb set selecting the
        registry's ratified entries (validates' served rows, never
        a staged one), each verb's ratification required (a
        missing ratification refusing loudly), the arm's grammar
        composed and the structural self-check fired — ONE
        static GBNF string returned, deterministic given the
        registry bytes.
        The plan parameter toggles the plan block (B5): at
        plan=True the grammar composes the plan rule and
        root ::= plan dispatch+ (the plan block FIRST, exactly
        one, before the dispatches); at plan=False the standing
        form — the grammar_hash pinning each (arm, plan) pair.
    Refuses when:
        The arm outside ARM_SETS (the three ruled arms named); an
        arm verb missing its ratification (naming the
        ratification lane); the structural self-check's breaches
        (the per-breach refusals) — each the three-line
        Expected/Found/Next-action form, never a silent null.
    Re-run:
        Deterministic given the registry's bytes — the same
        registry renders the same grammar bytes at the same hash;
        writes nothing.
    Touches:
        The registry data file at the path given (the default
        REGISTRY_PATH), read alone through validates; never a
        write.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the B2 public surface per
        amendment 61 (renders(arm); the registry served through
        validates, sha256[:12] the grammar_hash carried).
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the plan parameter (the
        fire-design ruling's B5 toggle; the one composition site,
        never a second function).
    """
    if arm not in ARM_SETS:
        raise _refusal(
            f"an arm among {' | '.join(ARMS)}",
            f"{arm!r}",
            "the ruled arm sets are fixed data — an unknown arm "
            "is a caller's error, never a silent fallback",
        )
    served = validates(path if path is not None else REGISTRY_PATH)
    by_verb = {entry.verb: entry for entry in served}
    missing = [verb for verb in ARM_SETS[arm] if verb not in by_verb]
    if missing:
        raise _refusal(
            f"the arm {arm!r}'s verbs {ARM_SETS[arm]} "
            "ratified",
            f"{missing} without ratification",
            "no verb enters the grammar except through "
            "ratification — route the staged entries through "
            "the ratification lane (the ruling party ratifies, "
            "the build never self-ratifies)",
        )
    entries = tuple(by_verb[verb] for verb in ARM_SETS[arm])
    grammar = _grammar_of(entries, plan)
    _checked_structure(grammar)
    return grammar


def main() -> int:
    """Purpose:
        The compose-time read — each arm (B, C, D) rendered, the
        structural check fired per render, each arm's grammar_hash
        and verb count printed; a malformed render refuses loudly
        (the three-line form printed, exit 1), the read exit 0.
        The plan-pair hashes printed (both forms per arm — the
        (arm, plan) pairs pinned at the read).
    Refuses when:
        Nothing here refuses — the render's refusals are caught
        and printed (the exit code the refusal's price), never a
        traceback.
    Re-run:
        Deterministic given the registry's bytes — the same
        registry prints the same read (the hashes stable); writes
        nothing (stdout alone).
    Touches:
        stdout alone at the read; the registry data file at
        REGISTRY_PATH, read alone through validates.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the entry idiom (the
        validates.py / fires.py precedent): raise
        SystemExit(main()).
    """
    try:
        for arm in ARMS:
            for plan in (False, True):
                grammar = renders(arm, plan=plan)
                suffix = "" if not plan else " plan=True"
                print(
                    f"arm {arm}{suffix}: {grammar_hash(grammar)} "
                    f"({len(ARM_SETS[arm])} verbs)"
                )
    except (OSError, ValueError) as refused:
        print(refused)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
