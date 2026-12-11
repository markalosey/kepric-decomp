# The kepric-decomp fixtures corpus

Thirty texts — nine task-tier, twenty-one prompt-tier — plus the
manifest that names them and the runner that re-fires them: a small,
dense, hand-authored teaching gallery for the decomposition gate.
Six of the nine task-tier texts are the signal series, added at 0.2.0
with the purity law: `task-s1` the labeled offloaded fork (the one
row the gate refuses, exit 1), and `task-s2` through `task-s6` the
healthy choice styles (priced, pre-adjudicated, granted, fenced) —
the must-not-fire classes, all passing.

## The named approximation

This corpus is a NAMED APPROXIMATION, never a sample. The texts were
authored at-tree by dialect-preserving abstraction: the measured count
pairs are the envelope; the within-band shapes — lengths, dialect
frequencies, register texture — are authored. Every deviation the corpus
carries against the measured baseline is named, entry by entry, in the
manifest's ten-entry curation table (`manifest.json`, the "curation"
array). Read that table before quoting any share this corpus appears to
teach.

## The house style, disclosed

The family that ships this corpus warns its contributors that style is a
fingerprint — and the warning applies to itself first. The register here
is one house style (ALL-CAPS heads, semicolon chains, parenthetical
glosses, em-dashes), the authors' own working voice, published by
informed choice; the voice is transplanted, the content never: no text
carries a real path, name, project, or ruling.

## What the corpus teaches (scoped)

The teaching claim is scoped to DENSITY AND DIALECT SHAPE — what a
numbered list looks like when it fires, what an inline marker costs
under the cues, what a semicolon chain is worth (nothing, and why). It
is NEVER "real dispatches look like this": the subjects are generic,
the register is one house, and the allocation is a curation, not a
census.

## Try your own

The corpus is a calibration gallery for your own texts. With the
package installed, run the density ask either way — the text form:

    python -m kepric_decomp "add the release note and publish the wheel" --lane task

or the file form (every manifest row carries its own copy-paste
command; this is the boundary pair's):

    python -m kepric_decomp --file fixtures/prompt-10-boundary-numbered.txt --lane prompt

The prompt lane measures and never refuses; the would-bounce is your
policy, never the tool's.

## The corpus's law: the local fire

Every row's expected verdict is verifiable by a stranger in one
command, no trust asked — the fire is local:

    python fixtures/run_gallery.py

The runner walks the manifest, fires the engine over all thirty
texts, and prints one line per fixture — PASS or FLIP — exiting 0
whole and 1 at any flip. The CI gate never touches this corpus (a
stale fixture is a miscalibrated teacher, priced at the release); the
runner is both the acceptance instrument and the release-time re-fire
instrument: run it at every release, and read any FLIP as drift to be
graded, never hidden.
