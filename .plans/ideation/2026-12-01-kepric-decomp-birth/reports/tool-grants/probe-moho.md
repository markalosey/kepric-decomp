<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — tool-grants/probe-moho

**Route:** kepric-decomp-birth (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T05:46:51Z |
| 2 | report | moho | 2026-12-02T05:49:55Z |
## Reported by moho — 2026-12-02T05:49:55Z

# moho's blind walk — the born surface, walked cold (tool-grants/probe-moho)

Walked 2026-12-02, unguided. Not opened, by the walk's own law: the store's records (not the stranger's path), the working note, AGENTS.md (the guide), .env/.envrc (untracked locals a fresh clone will not carry). The stranger's path: README.md, then CONTINUATION.md, then the root's shape (LICENSE, pyproject.toml, Makefile, .gitignore, uv.lock), then the live probes.

## 1. README.md — the promise

What it promises (line 3, verbatim): "To keep every dispatch one-sized: a zero-dependency decomposition gate that counts the work items a text bundles, refuses the fat ones doctrine-shaped — Expected, Found, Next-action, the measured count and the list dialects that produced it named as evidence — reads the effort record but never writes a byte of it, and returns the same output for the same inputs, every time."

The intent is graspable: a deterministic gate over dispatch text. The refusal doctrine (Expected/Found/Next-action), the determinism law ("No LLM, no network, no clock in the verdict path"), and the read-only guarantee ("reads the effort record; it never writes a byte of it") are named in checkable language. This is a real spec, not marketing.

The stranger's unanswerable questions, as they arose:

- **"Where is the code?"** The README is present tense — "kepric-decomp measures the work density of a piece of dispatch text" (line 7), "A thin ask passes. A fat one is refused" — but the tree carries zero Python: glob `*.py` at the root found none; glob `{src,tests,kepric_decomp}/**/*.py` found none. pyproject's include set is `["src", "tests"]` and neither directory exists. No status section, no "under construction", no "not yet released". Every capability sentence is unbacked by a byte of code. THE GAP: the README never says the gate is not built yet — CONTINUATION does ("foundations/ground — IN FLIGHT"; the package is the release effort's act), but a README-only reader is misled by omission.
- **"How do I install or run anything?"** grep `install|quickstart|getting started|Usage|example` over README.md and CONTINUATION.md: no hits. No install line, no usage, no API, no quickstart. The refusal doctrine is described but never SHOWN — no example refusal, no sample output, anywhere at the born surface.
- **"What is the threshold?"** "A thin ask passes. A fat one is refused" — no number, no rule, nowhere. Which count is fat? The "list dialects" are named in passing ("the numbered lists, the inline items, the list-dialect headers") but none is defined. A stranger cannot predict the first verdict: the judge's law is unpublished.
- **"What is 'the effort record'?"** The gate "reads the effort record" — the README never says what that record is, its format, or where it lives. The README never mentions `.plans/` at all; a README-only reader cannot connect the gate to the store CONTINUATION names (`.plans/ideation/2026-12-01-kepric-decomp-birth/`).
- **"Who is this written for?"** "dispatch", "one-sized", "doctrine-shaped" — the README assumes a family vocabulary. No glossary.

## 2. CONTINUATION.md — where the project stands

What works: it genuinely answers the standing question. The state is named ("foundations/ground — IN FLIGHT", "foundations/land — NEXT"), the next acts are ordered one through seven ending "THE BIRTH DONE.", and the after-birth shape (the release effort at its own store, then the inversion) is laid out. As a continuation document the structure is exactly right.

What breaks: the vocabulary. Sixteen proper nouns appear with no introduction — jikko, shinko, kensho, hyoka, hikari, tane, keisan, tansa, rikai, togo, shindan, suisen, hansei, moho, kepric-meikai, clarity-core (measured by hand; see the tool-grants section for why the count op produced no trace). Plus "the brief's §9", "Candidate A", "the H6 lane scoping", "the no-poisoning law", "the calculate arc", "the τ arithmetic", "the three-form store contract" — none defined at the born surface. Who is shinko? Where is the brief? Where is kepric-clarity (named "the old package" — not in this tree)? The stranger reads minutes from a meeting they did not attend. The gap is not honesty — the document is candid — it is addressability: nothing maps the names to roles, and nothing at the born surface can.

## 3. The root's shape — as the clone sees it

The working tree shows 17 entries, but four are gitignored locals a fresh clone will NOT carry (.env, .envrc, .ruff_cache, .venv). The stranger's clone: .git, .githooks, .gitignore, .opencode, .plans, AGENTS.md, CONTINUATION.md, LICENSE, Makefile, opencode.json, pyproject.toml, README.md, uv.lock — thirteen things. The born surface explains README, CONTINUATION, LICENSE, pyproject, Makefile, .gitignore. It does NOT explain: .githooks/ (never mentioned; whether it is wired is unanswerable at the born surface), .opencode/ and opencode.json (agent tooling nothing introduces), AGENTS.md (a third root markdown; this seat's law forbids reading the guides, so the walk names its presence only), and .plans/ (CONTINUATION names it "the efforts' record home" and the Makefile's guard-plans target guards it as "tracked-never-ignored" — but the README never mentions it; the Makefile machinery is the only public evidence it is intentional).

## 4. The config surfaces — cross-checked

- LICENSE: MIT, "Copyright (c) 2026 Mark A Losey". CONTINUATION says "the LICENSE standing (MIT)" — true. (Gap: the README never states the license; it lives only in the LICENSE file.)
- pyproject.toml: NO [project] table — CONTINUATION says exactly this ("NO [project] table — the release effort's act") — true. But its comments cite what the tree cannot resolve: "the tool legs of the 0/0/0 bar, §5(b)1", "the calculate arc's law", "the emission's generated patch.py carries an I001 today" — §5(b)1 is a section of a brief not in this tree; patch.py is not in this tree. The Makefile cites "§5(b)1" too. A stranger cannot check a single ruling citation: the citations point outside the clone.
- .gitignore: the stock template, kept whole — including the broad generics lib/, lib64/, parts/, var/, target/, env/, venv/ that the Makefile's guard-plans exists specifically to police. No real path is swallowed today (none of those names exists at the root), but the stranger notices: the template was never trimmed; a standing guard patches over it instead.
- uv.lock: three lines — version = 1, revision = 3, requires-python = ">=3.13". Nothing pinned. The Python floor is discoverable ONLY here (pyproject declares no requires-python; the README says nothing) — and every uv-based invocation warns about it live: "No `requires-python` value found in the workspace. Defaulting to `>=3.13`."

## 5. The live probes — verbatim run-logs (what breaks, as it happened)

- **test (the tree's test engine): refused.** Verbatim: `warning: No `requires-python` value found in the workspace. Defaulting to `>=3.13`.` (twice), then `error: Failed to spawn: `pytest`` / `Caused by: No such file or directory (os error 2)`. The tree declares no test dependency anywhere (no [project] table, no dependency groups, an empty lock) — a stranger gets no path to run a single test.
- **calculate (my own grant): refused, twice, identically** — first a count over 16 names, then the minimal add 1 1. Verbatim: the same requires-python warning, then `/Users/marklosey/projects/kepric/kepric-decomp/.venv/bin/python3: No module named kepric_calculate`. No trace line returned. The tree's .venv backs none of the spawn-backed tools; the failure is deterministic, not a cold start.
- **make check / make typecheck (claimed runnable at the tree): not executable by this seat** (no shell — the walk's law), but the shape is already visible from the probes: the lint leg is `uv run ruff check .` and ruff is declared nowhere (the lock pins nothing); the typecheck leg dodges the same problem deliberately with `uvx pyright`, commented "not a project dep at the birth". The two legs are inconsistent: one avoids the missing-dependency cliff, the other assumes ruff materializes. A .ruff_cache/ exists at the working tree, proving some ruff ran here once — but no documented path gets a fresh clone one. CONTINUATION's claim that "`make check` and `make typecheck` run at the tree" is not reproducible from what the born surface declares.

## What the surfaces get right (the walk is honest, not hostile)

- The goal line is a real, testable promise — count work items, refuse fat ones doctrine-shaped, deterministic, read-only. Clear intent, quotable as spec.
- The refusal doctrine is named and shaped (Expected/Found/Next-action): a stranger knows what a refusal will carry even without seeing one.
- The determinism law is explicit and checkable: "No LLM, no network, no clock in the verdict path."
- The read-only guarantee is stated plainly.
- CONTINUATION genuinely answers "where do we stand / what's next" — in-flight state, seven ordered acts, the release shape, the inversion after. Right structure; the failure is vocabulary, not candor.
- The surfaces AGREE where they overlap: LICENSE is MIT as CONTINUATION says; pyproject has no [project] table as CONTINUATION says; the Makefile carries check/typecheck/guard-plans as CONTINUATION says; the README carries the ruled goal line as CONTINUATION says; the .plans/ tracked-never-ignored law is real machinery (guard-plans), not just prose.
- Zero-dependency: nothing contradicts it (the lock is empty) — though nothing can PROVE it yet either (no [project] table exists; the claim is unfalsifiable at this tree, the same class of gap as the missing code).

## The gap, named once

What a stranger cannot find at the born surface: a single runnable artifact; an example refusal; the fat/thin threshold; the dialect grammar; what "the effort record" is or where it lives; the identities behind sixteen names; the §5(b)1 brief; kepric-clarity; when any of this ships. The surface promises a judge whose law is unpublished and whose bench is empty — and never says "not built yet".

## Tool-grants proven live — the probe's own record

- read — worked: seven files, verbatim quotes above.
- glob — worked: root, `*.py` ×2, `*.md`; the "no code" and "three markdowns" findings ride on it.
- grep — worked: `install|quickstart|getting started|Usage|example` over README.md + CONTINUATION.md returned no hits; the empty trace is the evidence for the no-onboarding finding.
- test — REFUSED: pytest absent from the empty environment (verbatim stderr above).
- calculate — REFUSED, deterministically (two probes, identical failure): the backing module absent from the tree's .venv (verbatim stderr above). The 16-name opacity count was measured by hand as a result.
- junro packet report — this filing itself; the outcome rides the packet's ledger.

— moho, walked cold, nobody helped.
