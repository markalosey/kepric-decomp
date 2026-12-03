<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — public/walk

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-03T00:57:58Z |
| 2 | report | moho | 2026-12-03T01:01:11Z |
## Reported by moho — 2026-12-03T01:01:11Z

THE BLIND WALK'S SCRIPT — moho (the stranger), 2026-12-02

Read: README.md at the tree root, and nothing else — never the store, never the fixtures' manifest, never the engine's source, never the reports. Every ask below is composed from the README alone. Every prediction is stated BEFORE any output exists: the ruling party fires the asks at the installed CLI at /tmp/kepric-decomp-walk and the outputs return for my stranger's reading. No ask touches a real store — the only store any ask fires at is the throwaway under /tmp/kepric-decomp-walk.

SETUP — THE THROWAWAY GROUND (the ruling party's shell, before any ask)

    mkdir -p /tmp/kepric-decomp-walk/throwaway-effort/.junro
    mkdir -p /tmp/kepric-decomp-walk/empty-dir

Write /tmp/kepric-decomp-walk/throwaway-effort/.junro/junro.json — my stranger's guess at a record (the README names the format — "a plan's stages, increments, questions, and rulings" — but publishes no schema; the guess is the walk's honest data):

    {
      "plan": {
        "stages": [
          {"id": "draft", "increments": [{"id": "gate"}]}
        ]
      }
    }

ASK 1 — THE QUICKSTART'S COMMAND (both forms the README teaches)

The thin text of my composing (one simple ask; no numbered lines, no PATCH/TASK/LEG headers, no inline markers — I see no list dialect in it):

    prune the dead links from the readme before the tag

1a — the console script:

    kepric-decomp "prune the dead links from the readme before the tag"

1b — the module form (the README: "The module form does the same"):

    python -m kepric_decomp "prune the dead links from the readme before the tag"

PREDICTION (before any output): both fires print the pass verdict — Expected: at most 2 work items per dispatch (the policy ceiling, max_p=2); Found: 0 work items counted (no list dialects counted); Next-action: proceed with the dispatch (one sized ask); Exit: 0. The two fires print identical bytes — "the same inputs return the same output bytes, every time".

ASK 2 — THE FAT ASK (three numbered items, over the ceiling)

The text of my composing — the numbered-lines dialect, which the README's table marks "always" counted:

    Batch the release chores in one sitting:
    1. regenerate the gallery from the manifest
    2. bump the version constant in the module
    3. write the changelog entry for the tag

The command (the multi-line quote, composed as the README's own refusal example composes it):

    kepric-decomp "Batch the release chores in one sitting:
    1. regenerate the gallery from the manifest
    2. bump the version constant in the module
    3. write the changelog entry for the tag"

PREDICTION: 3 work items counted from numbered lines; 3 is over the ceiling (max_p=2); a refusal — exit 1, doctrine-shaped: Expected names the law (the ceiling), Found carries the evidence (the measured count 3, the dialect "numbered lines", the three items cited verbatim), Next-action teaches the fix (decompose the dispatch into separate dispatches of one work item each, one at a time). I predict the refusal matches the README's verbatim example in shape, with my three items in the Found line.

ASK 3 — THE STORE CHECK (the three accept branches, one throwaway store)

The task text of my composing (thin):

    record the sizing verdict in the effort's notes

3a — the effort directory, accept branch 1 (the directory carrying .junro/):

    kepric-decomp --store /tmp/kepric-decomp-walk/throwaway-effort "record the sizing verdict in the effort's notes"

3b — the .junro/ directory itself, accept branch 2:

    kepric-decomp --store /tmp/kepric-decomp-walk/throwaway-effort/.junro "record the sizing verdict in the effort's notes"

3c — the junro.json file, accept branch 3:

    kepric-decomp --store /tmp/kepric-decomp-walk/throwaway-effort/.junro/junro.json "record the sizing verdict in the effort's notes"

PREDICTION: no wrong-form refusal on any of the three — each is one of the record's three named forms, so all three are accepted; and the three print the same verdict bytes (the same store, the same task — determinism). The text side is thin: a pass, exit 0. The record side is honestly forked — my junro.json is a schema guess, and the README publishes no schema, so I cannot know the record's true shape from it alone:
- branch (i): the engine reads my guess as a record and sees the plan — the verdict also carries proposals, the plan's increments as compose/<id> pointers (I expect compose/gate); exit 0.
- branch (ii): my guess is unreadable — exit 2, the operational lane (an unparseable record), doctrine-shaped, the gate failing loudly.
Either way I predict the store's bytes stand untouched after the check — the gate "reads the effort record but never writes a byte of it".

ASK 4 — THE CONFUSION HUNT (the stumbles, honestly composed)

4a — the hyphen stumble (the package is kepric-decomp; the module is kepric_decomp; a stranger types the hyphen):

    python -m kepric-decomp "prune the dead links from the readme before the tag"

PREDICTION: Python itself complains — No module named 'kepric-decomp' — and the gate never loads; the failure is Python's own, not the gate's doctrine; exit nonzero (I expect 1). The README taught the underscore; the stumble is mine, and it is the walk's data.

4b — the flag-form stumble (the CLI takes --max-p; the Python kwarg is max_p; a stranger types the underscore at the CLI):

    kepric-decomp --max_p 3 "prune the dead links from the readme before the tag"

PREDICTION: a malformed command line — exit 1, doctrine-shaped (Expected / Found / Next-action), never argparse's prose. The README says so verbatim ("Usage errors exit 1 doctrine-shaped — never argparse's prose"); this stumble tests the claim where a stranger would trip it.

4c — the unreadable file:

    kepric-decomp --file /tmp/kepric-decomp-walk/does-not-exist.txt

PREDICTION: exit 2 — the check's own operational failure (an unreadable file), doctrine-shaped, "the gate fails loudly, never silently".

4d — the wrong-form store (a fresh empty directory is not a record — no .junro/ heart):

    kepric-decomp --store /tmp/kepric-decomp-walk/empty-dir "record the sizing verdict in the effort's notes"

PREDICTION: refused doctrine-shaped — exit 1, the wrong form named ("Any other form is refused doctrine-shaped — exit 1, the wrong form named").

4e — the cue misunderstanding (inline markers: without the cues, then with). The text is the README's own inline-marker example:

    (1) survey the pins (2) draft the shape (3) record the map

    kepric-decomp "(1) survey the pins (2) draft the shape (3) record the map"
    kepric-decomp --cues "(1) survey the pins (2) draft the shape (3) record the map"

PREDICTION: first fire — 0 work items counted, a pass, exit 0 (the inline markers count "only under the dispatch cues", and cues are off by default). Second fire — 3 work items counted from the inline markers, over the ceiling, a refusal, exit 1. The two fires differ only by the flag — the count turns on the cue switch exactly as the README's table promises.

4f — the apply-all floor under the cues:

    kepric-decomp --cues "apply all eight items"

PREDICTION: the declaration floors the count at the named N — 8 work items counted — over the ceiling, a refusal, exit 1, the Found line carrying the 8. (Without --cues the same text would count 0 and pass — the declaration counts "only under the cues".)

THE WALK'S HONEST LIMITS: I have read the README and nothing else. The predictions above are what the README led me to expect; where the README does not publish a fact (the record's schema, the exact dialect names in a Found line beyond "numbered lines"), I say so and fork the prediction rather than guess silently. The outputs will return for my stranger's reading; the deltas between prediction and output are the walk's yield.
