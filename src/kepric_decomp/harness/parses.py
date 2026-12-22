"""Parses the served dispatch stream above the mask — the loud parse.

Purpose:
    The per-dispatch read validating what the rendered grammar
    guaranteed — the full schema, never the root shape alone: the
    wrapper pairs, the verb inside the arm's ratified set, the
    slots per the ruled valency in their ruled order, the payload
    alphabet's </-prefix exclusion, the safe-line discipline —
    every residual refused loudly in the three-line
    Expected/Found/Next-action form (the third failure class,
    shape violations, receipted once as its own class, never a
    blind retry, never a silent null). The expectations derive
    from the SAME registry data the renderer consumes (validates'
    served entries) — never a duplicated rule set (the corpus's
    grammar-vs-parser disagreement the cautionary shape).
    The measured head at the stream's start tolerated in both
    forms (the head cure): the serve strips the completion's
    leading newline — 172/172 of the first fire's completions;
    the parse tolerates the stripped head at byte 0 (the first
    dispatch's opener on a no-plan arm, the plan block's on a
    plan arm — each with OR without its leading newline), the
    mid-stream separators exact.

Refuses when:
    The arm unknown or a verb unratted (the valency read's own
    refusals, the same lane the render names); the content empty
    (dispatch+ pins the minimum one — the honest-zero case a
    countable disagreement datum, never a silent empty); the
    stream that never opens; the trailing residue after the
    last </dispatch>; the dangling wrapper (a <dispatch> without
    its </dispatch>); the verb outside the arm's ratified set; a
    slot missing, extra, or out of the ruled order; the payload
    alphabet's </-prefix breach (the pin's silent failure, the
    refusal the proof); a newline inside a directive — each the
    three-line Expected/Found/Next-action form (the message
    always the envelope, never a traceback).

Re-run:
    Deterministic given the registry's bytes and the content —
    the same inputs parse to the same dispatch list or the same
    refusal; writes nothing.

Touches:
    src/kepric_decomp/harness/parses.py alone; reads the registry
    through validates (the same served entries the renderer
    consumes), writes nothing.

Provenance:
    jikko (execute), packet build/b2-b3, effort qwen-grammar-eval,
    2026-12-21 — the B3 build per amendment 61's naming; the
    parse derives its expectations from the registry data (the
    grammar/parse agreement, the dispatch's ruled law).
    jikko (execute), packet build/b5-b7, effort qwen-grammar-eval,
    2026-12-21 — the B5 plan parameter mirrored (the agreement
    law at the signature grain): at plan=True the stream must
    open with the ruled block (missing or </-breached → the
    three-line refusal), the text validated, then CONSUMED AS
    FRAMING (the product stays the dispatch list, arm-invariant);
    at plan=False a plan block refuses loudly (the grammar
    guaranteed none).
    jikko (execute), packet cure-a, effort qwen-grammar-eval,
    2026-12-22 — the head cure (the first-fire evidence's
    named gap 1, the parse side of the co-design law): the
    serve strips the completion's leading newline — 172/172
    of the first fire's completions; the parse tolerates the
    stripped head at byte 0, the mid-stream separators
    exact.
"""

import pathlib
import sys
from dataclasses import dataclass

from kepric_decomp.harness.renders import ARM_SETS
from kepric_decomp.harness.validates import REGISTRY_PATH, Entry, validates

DEMO_ARM = "B"
DEMO_STREAM = (
    "\n<dispatch>\n"
    "<verb>GET</verb>\n"
    "<target>the served context window</target>\n"
    "<source_slice>\n"
    "the /props read of the serve\n"
    "</source_slice>"
    "\n</dispatch>"
    "\n<dispatch>\n"
    "<verb>CHECK</verb>\n"
    "<condition>the parse refuses the residual whole</condition>\n"
    "<subject_slice>\n"
    "the offline check lane's demo stream\n"
    "</subject_slice>"
    "\n</dispatch>"
)


@dataclass(frozen=True)
class Dispatch:
    """Dispatch carries one parsed dispatch — the verb inside the
    arm's ratified set, its satellites' texts in the ruled order
    (the (name, text) pairs, the valency's own names)."""

    verb: str
    satellites: tuple[tuple[str, str], ...]


def refuses(expected: str, found: str, next_action: str) -> ValueError:
    """Purpose:
        The PUBLIC three-line refusal builder — Expected, Found,
        Next-action (the doctrine shape; the message always the
        envelope, never a traceback); every violation class routed
        through it — the third class's receipts mint here (the
        member-judgment surface at the assess-refusal-texts gate).
    Refuses when:
        Nothing — the builder; the raise at the caller is the
        refusal.
    Re-run:
        Deterministic — the same three inputs build the same
        message bytes.
    Touches:
        Nothing — a pure builder.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — PUBLIC per amendment 61
        (refuses(expected, found, next_action) — the refusal
        texts the member-judgment surface; the validates.py
        builder precedent's shape, made public).
    """
    return ValueError(
        f"REFUSED — Expected: {expected}\n"
        f"Found: {found}\n"
        f"Next-action: {next_action}"
    )


def _valency_of(arm: str, path: pathlib.Path | None) -> dict[str, Entry]:
    """Purpose:
        The arm's ratified valencies — the registry read once
        through validates (the SAME data the render consumes —
        the grammar/parse agreement, never a duplicated rule
        set), the arm's verbs mapped to their entries; an arm
        verb without ratification refusing loudly (the parse's
        expectations cannot derive from a verb the grammar never
        carried).
    Refuses when:
        The arm not one of the ruled arms; an arm verb lacking a
        ratified registry entry — each the three-line form,
        naming the same lane the render names.
    Re-run:
        Deterministic given the registry's bytes — the same
        registry serves the same valencies; writes nothing.
    Touches:
        The registry data file at the path given (the default
        REGISTRY_PATH), read alone through validates; never a
        write.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the agreement lane (a
        tmp registry change flows to both sides — the render's
        and the parse's).
    """
    if arm not in ARM_SETS:
        raise refuses(
            f"an arm among {' | '.join(ARM_SETS)}",
            repr(arm),
            "the arm sets are ruled data (renders.ARM_SETS) — "
            "parse a ruled arm",
        )
    served = validates(path if path is not None else REGISTRY_PATH)
    by_verb = {entry.verb: entry for entry in served}
    missing = [verb for verb in ARM_SETS[arm] if verb not in by_verb]
    if missing:
        raise refuses(
            f"the arm {arm!r}'s verbs {ARM_SETS[arm]} "
            "ratified",
            f"{missing} without ratification",
            "no verb enters the parse except through "
            "ratification — route the staged entries through "
            "the ratification lane (the ruling party ratifies, "
            "the build never self-ratifies)",
        )
    return {verb: by_verb[verb] for verb in ARM_SETS[arm]}


def _closed(
    content: str, index: int, closer: str, what: str
) -> tuple[str, int]:
    """Purpose:
        One token's extent — the closer hunted from the index,
        the enclosed text and the past-the-closer index
        returned; the closer absent refusing (the dangling
        form).
    Refuses when:
        The closer absent from the index on — the three-line
        form naming the dangling token.
    Re-run:
        Deterministic given the content and the index.
    Touches:
        Nothing — a pure scan over the content given.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the wrapper-pair law's
        scanner (each <dispatch> paired with its
        </dispatch>, each slot paired with its closing tag).
    """
    found = content.find(closer, index)
    if found < 0:
        raise refuses(
            f"the {what} closed by {closer!r}",
            f"unclosed from index {index} on (the dangling "
            "form)",
            "the pin guarantees the pair — an unclosed token "
            "is the pin's failure: receipt it, never a blind "
            "retry",
        )
    return content[index:found], found + len(closer)


def _slot_of(name: str, text: str, is_payload: bool) -> str:
    """Purpose:
        One slot's text validated — the payload alphabet
        honored (no </ inside a payload — the </-prefix
        exclusion; if it fires the pin silently failed and the
        refusal the proof), the safe-line discipline held (a
        directive a nonempty single line — no newline, no
        '<') — the text returned.
    Refuses when:
        A </ inside a payload (the exclusion's breach); an
        empty directive, a newline, or a '<' inside a
        directive (the safe-line breach) — each the
        three-line form.
    Re-run:
        Deterministic given the slot's text.
    Touches:
        Nothing — a pure check over the text given.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the payload-class
        ruling's law (tag_delimited; the </-prefix exclusion,
        the valency ruling's third class) and the envelope's
        safe-line class.
    """
    if is_payload:
        if "</" in text:
            raise refuses(
                f"the payload <{name}> under the </-prefix "
                "exclusion (the payload alphabet)",
                f"the excluded sequence </ inside the payload "
                f"({text!r})",
                "the grammar's mask excludes </ inside "
                "payloads — if this fired, the pin silently "
                "failed; receipt the third class once, never "
                "a blind retry, never a silent null",
            )
    elif not text or "\n" in text or "<" in text:
        breach = (
            "the empty read"
            if not text
            else ("a newline" if "\n" in text else "a '<'")
        )
        raise refuses(
            f"the directive <{name}> a single-line safe-line "
            "read (nonempty, no newline, no '<')",
            f"{breach} inside the directive ({text!r})",
            "the grammar pins the safe-line class — the "
            "breach is the pin's failure: receipt it once, "
            "never a blind retry",
        )
    return text


def _tag_at(body: str, cursor: int) -> str | None:
    """Purpose:
        The opening tag's name at the cursor — the bytes from
        '<' to the first '>' — or None when the bytes there are
        not a tag (the slot classifier's reader).
    Refuses when:
        Nothing — a pure read; the None the classifier's
        input.
    Re-run:
        Deterministic given the body and the cursor.
    Touches:
        Nothing — a pure read.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the slot classifier's
        tag reader (the missing / extra / order classes'
        input).
    """
    if not body.startswith("<", cursor):
        return None
    end = body.find(">", cursor)
    if end < 0:
        return None
    return body[cursor + 1 : end]


def _slot_refusal(
    body: str, cursor: int, entry: Entry, name: str
) -> ValueError:
    """Purpose:
        The slot-step refusal built — the breach at an expected
        slot's position classified: the body's end (the slot
        missing); a ruled satellite of the same verb arriving
        early (the slot out of order, or the expected slot
        missing when it never arrives); a foreign tag (an
        extra slot); any other bytes (a malformed read) — the
        three-line envelope naming the verb's ruled order.
    Refuses when:
        Nothing — the builder; the raise at the caller is the
        refusal.
    Re-run:
        Deterministic given the bytes — the same breach builds
        the same message.
    Touches:
        Nothing — a pure builder.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the fixture's three
        slot classes (missing, extra, order) routed through
        one classifier (the loud parse's per-class reads).
    """
    order = ", ".join(entry.satellites)
    if cursor >= len(body):
        return refuses(
            f"the verb {entry.verb}'s slot <{name}> (the "
            f"ruled order: {order})",
            "the body ended (the slot missing)",
            "the valency is ruled — a missing slot is the "
            "pin's failure: receipt it once, never a blind "
            "retry",
        )
    tag = _tag_at(body, cursor)
    if tag is not None and tag in entry.satellites:
        if f"<{name}>" in body[cursor:]:
            return refuses(
                f"the verb {entry.verb}'s slot <{name}> first "
                f"(the ruled order: {order})",
                f"the slot <{tag}> out of order",
                "the valency's order is ruled — an "
                "out-of-order slot is the pin's failure: "
                "receipt it once, never a blind retry",
            )
        return refuses(
            f"the verb {entry.verb}'s slot <{name}> (the "
            f"ruled order: {order})",
            f"the slot <{tag}> — <{name}> missing",
            "the valency is ruled — a missing slot is the "
            "pin's failure: receipt it once, never a blind "
            "retry",
        )
    if tag is not None:
        return refuses(
            f"the verb {entry.verb}'s slot <{name}> (the "
            f"ruled order: {order})",
            f"the extra slot <{tag}>",
            "the valency is closed — a foreign tag is an "
            "extra slot, the pin's failure: receipt it once, "
            "never a blind retry",
        )
    return refuses(
        f"the verb {entry.verb}'s slot <{name}> (the "
        f"ruled order: {order})",
        f"the malformed read {body[cursor : cursor + 24]!r}",
        "the grammar pins the slot's frame — a malformed "
        "read is the pin's failure: receipt it once, never "
        "a blind retry",
    )


def _dispatch_of(body: str, valency: dict[str, Entry]) -> Dispatch:
    """Purpose:
        One dispatch body parsed — the <verb> line read and
        the verb checked against the arm's ratified set, the
        satellite slots read per the verb's ruled valency
        EXACTLY (present, in order, no extras; the payload's
        multi-line framing, the directive's single line),
        each slot's text validated (_slot_of) — the Dispatch
        built (the verb, the satellites' (name, text) pairs
        in order).
    Refuses when:
        The body not opening with the verb tag; the verb text
        outside the arm's ratified set; a slot missing,
        extra, out of order, or unclosed; the verb line or a
        slot unterminated; the body not consumed whole by
        the valency — each the three-line form.
    Re-run:
        Deterministic given the body and the valency.
    Touches:
        Nothing — a pure scan over the body given.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the full-schema law
        (never the root shape alone; the valency in its
        ruled order — the envelope ruling's 1:1 tags).
    """
    verb_text, cursor = _closed(body, 0, "</verb>", "verb tag")
    if not verb_text.startswith("<verb>"):
        raise refuses(
            "the dispatch body opening with the verb tag "
            "'<verb>'",
            f"{body[:24]!r}",
            "the ruled envelope opens each verb-op with the "
            "verb tag — a different opening is the pin's "
            "failure: receipt it once, never a blind retry",
        )
    verb = verb_text[len("<verb>") :]
    if body[cursor : cursor + 1] != "\n":
        raise refuses(
            "the verb line terminated by a newline",
            f"{body[cursor : cursor + 16]!r}",
            "the ruled envelope terminates the verb line "
            "with a newline — a different termination is "
            "the pin's failure: receipt it once",
        )
    cursor += 1
    if verb not in valency:
        raise refuses(
            "the verb inside the arm's ratified set "
            f"({', '.join(valency)})",
            repr(verb),
            "the rendered grammar admits the arm's ratified "
            "verbs alone — an outside verb is the pin's "
            "failure: receipt it once, never a blind retry",
        )
    entry = valency[verb]
    slots: list[tuple[str, str]] = []
    for index, name in enumerate(entry.satellites):
        last = index == len(entry.satellites) - 1
        is_payload = name.endswith("_slice") or name.startswith("slice_")
        open_tag = f"<{name}>\n" if is_payload else f"<{name}>"
        if not body.startswith(open_tag, cursor):
            raise _slot_refusal(body, cursor, entry, name)
        cursor += len(open_tag)
        closer = f"\n</{name}>" if is_payload else f"</{name}>"
        text, cursor = _closed(
            body, cursor, closer, f"slot {name!r}"
        )
        if not last:
            if body[cursor : cursor + 1] != "\n":
                raise refuses(
                    f"the slot <{name}> terminated by a "
                    "newline before the next slot",
                    f"{body[cursor : cursor + 16]!r}",
                    "the ruled envelope separates the slots "
                    "with newlines — a different separation "
                    "is the pin's failure: receipt it once",
                )
            cursor += 1
        slots.append((name, _slot_of(name, text, is_payload)))
    if cursor != len(body):
        tag = _tag_at(body, cursor)
        found = (
            f"the extra slot <{tag}>"
            if tag is not None
            else repr(body[cursor : cursor + 24])
        )
        raise refuses(
            "the dispatch body consumed whole by the verb's "
            "ruled valency",
            found,
            "no extra slot rides outside the verb's valency "
            "— an extra is the pin's failure: receipt it "
            "once, never a blind retry",
        )
    return Dispatch(verb=verb, satellites=tuple(slots))


def _opener_at(content: str, cursor: int, stream_start: bool) -> str | None:
    """Purpose:
        The dispatch opener at the cursor — the stream's start
        alone carrying the head's two forms (the full opener
        OR the stripped one: the serve strips the completion's
        leading newline, 172/172 of the first fire's
        completions), the full opener alone beyond it (the
        mid-stream separators exact) — the matched opener
        returned, or None when the bytes there open no dispatch
        (the caller's refusal).
    Refuses when:
        Nothing — a pure read; the None the caller's refusal
        input.
    Re-run:
        Deterministic given the content and the cursor.
    Touches:
        Nothing — a pure read.
    Provenance:
        jikko (execute), packet cure-a, effort
        qwen-grammar-eval, 2026-12-22 — the head cure's reader
        (the first-fire evidence's named gap 1, the parse
        side): the bare head tolerated at the stream's start,
        the separation newlines beyond it standing exact.
    """
    if stream_start and cursor == 0 and content.startswith("<dispatch>\n"):
        return "<dispatch>\n"
    if content.startswith("\n<dispatch>\n", cursor):
        return "\n<dispatch>\n"
    return None


def parses(
    arm: str,
    content: str,
    path: pathlib.Path | None = None,
    plan: bool = False,
) -> tuple[Dispatch, ...]:
    """Purpose:
        The public parse — the served content string read
        whole: the content's emptiness refused (dispatch+
        pins the minimum one), each <dispatch> paired with
        its </dispatch> (the blocks contiguous — no residue
        between them, none after the last), each body parsed
        per the registry's valency (the full schema, the
        arm's ratified set, the payload alphabet, the
        safe-line discipline) — the dispatch list returned
        (each: the verb, the satellites' texts in order) or
        the loud refusal.
        The plan parameter mirrored (B5): at plan=True the
        stream must open with the ruled plan block — the
        block's text validated under the </-prefix exclusion,
        then CONSUMED AS FRAMING (the product stays the
        dispatch list, arm-invariant — the referee's join
        identical across cells); at plan=False a plan block
        in the stream refuses loudly (the grammar guaranteed
        none).
        The measured head at the stream's start tolerated in
        both forms (the head cure): the serve strips the
        completion's leading newline — 172/172 of the first
        fire's completions; the parse tolerates the stripped
        head at byte 0 (the first dispatch's opener on a
        no-plan arm, the plan block's on a plan arm — each
        with OR without its leading newline), the mid-stream
        separators exact (dispatch N+1 demands its leading
        newline).
    Refuses when:
        The content empty; the stream that never opens (neither
        head form at the stream's start); the trailing residue
        (between dispatches or after the last); a <dispatch>
        without its </dispatch>; the verb outside the arm's
        ratified set; a slot missing, extra, or out of order; a
        </ inside a payload; a newline inside a directive; the
        arm unknown or a verb unratted (the valency read's own
        refusals) — every refusal the three-line Expected/
        Found/Next-action form, never a silent null.
        At plan=True: the stream never opening with the ruled
        plan block (either head form); a </ inside the plan
        payload; the stream carrying no dispatch after the plan
        block. At plan=False: a plan block in the stream
        (either head form).
    Re-run:
        Deterministic given the registry's bytes and the
        content given — the same inputs parse to the same
        list or the same refusal; writes nothing.
    Touches:
        The registry data file at the path given (the
        default REGISTRY_PATH), read alone through
        validates; never a write.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the B3 public
        surface per amendment 61 (parses(arm, content); the
        loud parse, the route's own named concept).
        jikko (execute), packet build/b5-b7, effort
        qwen-grammar-eval, 2026-12-21 — the plan parameter
        mirrored (the fire-design ruling's B5 parse side: NOT
        extraction — no ruled signal reads a parsed plan
        field; NOT a silent skip — loud on breach).
        jikko (execute), packet cure-a, effort
        qwen-grammar-eval, 2026-12-22 — the head cure: the
        serve strips the completion's leading newline
        (172/172 of the first fire's completions); the parse
        tolerates the stripped head at byte 0 (the first
        dispatch on a no-plan arm, the plan block on a plan
        arm), the mid-stream separators exact.
    """
    valency = _valency_of(arm, path)
    if plan:
        plan_head = (
            "<plan>\n" if content.startswith("<plan>\n") else "\n<plan>\n"
        )
        if not content.startswith(plan_head):
            raise refuses(
                "the plan-arm's stream opening with the ruled "
                "plan block (exactly one, before the dispatches)",
                repr(content[:40]) if content else "an empty stream",
                "the plan grammar pins the block first — its "
                "absence is the pin's failure: receipt it once, "
                "never a blind retry, never a silent null",
            )
        plan_text, cursor = _closed(
            content, len(plan_head), "\n</plan>", "plan block"
        )
        if "</" in plan_text:
            raise refuses(
                "the plan payload <plan> under the </-prefix "
                "exclusion (the payload alphabet)",
                f"the excluded sequence </ inside the plan "
                f"payload ({plan_text!r})",
                "the grammar's mask excludes </ inside payloads "
                "— if this fired, the pin silently failed; "
                "receipt the third class once, never a blind "
                "retry, never a silent null",
            )
        content = content[cursor:]
        if not content:
            raise refuses(
                "the plan-arm's stream carrying at least one "
                "dispatch after the plan block (dispatch+ — "
                "the minimum one, unbounded)",
                "the stream consumed whole by the plan block",
                "the grammar pins the minimum one — the "
                "honest-zero case surfaces as a countable "
                "disagreement datum, receipt it, never a "
                "silent null",
            )
    elif content.startswith("\n<plan>") or content.startswith("<plan>"):
        raise refuses(
            "a stream with no plan block (root ::= dispatch+ — "
            "the standing form's grammar guarantees none)",
            "the stream opens with a plan block",
            "the arm was rendered at plan=False — a plan block "
            "is the pin's failure: receipt it once, never a "
            "blind retry, never a silent null",
        )
    if not content:
        raise refuses(
            "the served stream carrying at least one "
            "dispatch (dispatch+ — the minimum one, "
            "unbounded)",
            "an empty stream",
            "the grammar pins the minimum one — the "
            "honest-zero case surfaces as a countable "
            "disagreement datum, receipt it, never a "
            "silent null",
        )
    stream_start = not plan
    dispatches: list[Dispatch] = []
    cursor = 0
    while cursor < len(content):
        opener = _opener_at(content, cursor, stream_start)
        if opener is None:
            found = content[cursor : cursor + 40]
            if stream_start and cursor == 0:
                expected = (
                    'the stream opening with the wrapper '
                    '"\\n<dispatch>\\n" or "<dispatch>\\n" (the '
                    "head — the serve strips the completion's "
                    "leading newline, 172/172 of the first "
                    "fire's completions; the mid-stream "
                    "separators exact)"
                )
            else:
                expected = (
                    'the stream opening with the wrapper '
                    '"\\n<dispatch>\\n" (the next dispatch, or '
                    "the stream consumed whole)"
                )
            raise refuses(
                expected,
                repr(found) if found else "an empty stream",
                "the trailing residue is the third class (a "
                "shape violation above the mask) — receipt "
                "it once, never a blind retry, never a "
                "silent null",
            )
        body_start = cursor + len(opener)
        body, cursor = _closed(
            content,
            body_start,
            "\n</dispatch>",
            "dispatch wrapper",
        )
        dispatches.append(_dispatch_of(body, valency))
    return tuple(dispatches)


def _content_at(path: pathlib.Path) -> str:
    """Purpose:
        The content file read — the offline check lane's
        served-stream bytes; the absent file refusing in the
        three-line form.
    Refuses when:
        The file is absent (the three-line form naming the
        path).
    Re-run:
        Deterministic given the file's bytes — the same file
        reads the same content.
    Touches:
        The file at the path given, read alone; never a
        write.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the offline check
        lane's file read (the validates.py
        FileNotFoundError precedent's shape).
    """
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError as absent:
        raise refuses(
            f"the content file at {path}",
            "absent",
            "the offline check lane reads a served stream's "
            "bytes — point at the receipt's content file",
        ) from absent


def main(argv: list[str] | None = None) -> int:
    """Purpose:
        The offline check lane — an arm + a content path or
        the demo case: the stream parsed and the read printed
        (each dispatch: the verb and its satellites' texts);
        refusals printed three-line (the envelope always,
        never a traceback), exit 1; the parse exit 0.
    Refuses when:
        Nothing here refuses — the parse's refusals are
        caught and printed (the exit code the refusal's
        price), never a traceback.
    Re-run:
        Deterministic given the registry's bytes and the
        content given — the same inputs print the same
        read; writes nothing (stdout alone).
    Touches:
        stdout alone at the read; the registry data file at
        REGISTRY_PATH, read alone; a content path given,
        read alone.
    Provenance:
        jikko (execute), packet build/b2-b3, effort
        qwen-grammar-eval, 2026-12-21 — the entry idiom
        (the validates.py precedent): raise
        SystemExit(main()).
    """
    args = sys.argv[1:] if argv is None else argv
    try:
        if len(args) == 2:
            arm, content = args[0], _content_at(
                pathlib.Path(args[1])
            )
        elif not args:
            arm, content = DEMO_ARM, DEMO_STREAM
        else:
            print(
                "REFUSED — Expected: the offline lane as "
                "<arm> <content-path> or no arguments (the "
                "demo case)\n"
                f"Found: {len(args)} argument(s): {args}\n"
                "Next-action: re-run with one arm and one "
                "content path, or with no arguments for "
                "the demo case"
            )
            return 1
        dispatches = parses(arm, content)
    except (OSError, ValueError) as refused:
        print(refused)
        return 1
    print(f"parsed: arm {arm} — {len(dispatches)} dispatches")
    for number, one in enumerate(dispatches, 1):
        slots = "; ".join(
            f"{name}: {text}" for name, text in one.satellites
        )
        print(f"{number}. {one.verb} — {slots}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
