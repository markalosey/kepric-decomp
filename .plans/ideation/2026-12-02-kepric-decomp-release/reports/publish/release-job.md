<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — publish/release-job

**Route:** kepric-decomp-release (executing) | **Events:** 4 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-03T02:17:08Z |
| 2 | report | jikko | 2026-12-03T02:18:17Z |
| 3 | result | shinko | 2026-12-03T02:18:33Z |
| 4 | report | jikko | 2026-12-03T02:19:27Z |
## Reported by jikko — 2026-12-03T02:18:17Z

# jikko report — packet publish/release-job: THE GITHUB-RELEASE JOB AT THE TAIL

ONE ask, one session, one dispatch. ONE patch, one file, one hunk, zero findings from the apply. The workflow read first-hand before the act (68 lines, the chain build → wheel-test → publish); the disk is the truth.

## 1 — THE JOB'S SHAPE (.github/workflows/release.yml:70-83, the tail)

- `release` (:70), named "the GitHub release present at the tag" (:71) — the composition's own words, the composed condition's own name.
- NEEDS CHAIN: `needs: publish` (:72) — gated on the publish job's success; the chain whole: build → wheel-test → publish → release.
- `runs-on: ubuntu-latest` (:73); `permissions: contents: write` (:74-75) — the release act's own requirement (publish's permissions-block form mirrored; GITHUB_TOKEN's write on the release surface).
- THE STEPS (the file's own forms mirrored):
  1. `actions/download-artifact@v4` (:77-80) — with keys `name: dist`, `path: dist/` (publish's own first step, form-mirrored) — the wheel + the sdist landed at dist/.
  2. `softprops/action-gh-release@v2` (:81-83) — with key `files: dist/*` (:83) — the GitHub release created at the tag, the built artifacts attached; the standard form.
- THE TAG TRIGGER: the `on:` block untouched (:12-15, push of tags "v*" only) — the release born only from the tag's chain, never fires until the tag (the walk-gates-the-tag law standing).

## 2 — THE READ-BACK'S FINDINGS (this seat's own instruments)

- THE JOB PRESENT AT THE TAIL: :70-83, after publish (:56-68), blank-line separated (:69) — the file's own job-separator form.
- YAML WELL-FORMED (the composition's own parse, the read-back whole): the standing indentation mirrored — two-space job ids, four-space keys, six-space steps, eight-space `with:`, ten-space values; key order mirrors publish (name/needs/runs-on/permissions/steps); no tabs; 83 lines.
- NEEDS: publish ✓. THE ARTIFACTS' PATHS: dist/ ✓ — download path :80 + `files: dist/*` :83.
- THE STANDING JOBS BYTE-IDENTICAL: build :18-31, wheel-test :33-54, publish :56-68 — lines 1-68 unchanged, the pre-act read vs the post-act read line-matched; the on: block and the header comment likewise untouched.
- THE CHAIN'S ORDER WHOLE: build → wheel-test (needs: build) → publish (needs: wheel-test) → release (needs: publish) ✓.
- RUFF CLEAN: "All checks passed!" (lint check over the tree) — the tree untouched beyond the workflow (one file, one hunk).
- ZERO suppressions (no ignore anywhere); no git, no shell — patch the one mutation verb, read + lint the read-back.

## 3 — GAP FOUND, REPORTED (conservative choice: the act scoped to the job, the standing bytes untouched)

- The file's header comment (:1-8) still describes the chain as the three standing jobs (build / wheel-test / publish) — the composed release job is not named there. The dispatch's act was ONE edit (the job at the tail) and its law the standing bytes byte-untouched, so the comment was left standing; its chain description now reads one job short. Reported, left to the coordinator's judgment.

## 4 — NOT DONE

- Nothing else: no git acts, no tag fired, ci.yml untouched, no other file touched. The job's live proof is the tag's own chain (never fires until the tag).
## Reported by jikko — 2026-12-03T02:19:27Z

# jikko report — packet publish/release-job (the follow-up, append-only): THE HEADER'S BROKEN WINDOW CURED

The resumed continuation — one last edit under the standing broken-window ruling (amendment 55's class): the gap this seat's first report priced to the coordinator, cured at this seat's own hand. ONE patch, one file, one hunk, zero findings from the apply; the edit scoped to the comment block's tail alone.

## 1 — THE HEADER'S BEFORE/AFTER (.github/workflows/release.yml:1-9)

- BEFORE (:1-8, 8 comment lines): the chain list named the three standing jobs — "The chain: build (uv build — the wheel + the sdist), the wheel-tested suite (the built wheel installed into a fresh env, the battery pytested against it — the wheel's own proof), publish (the trusted-publisher OIDC form — zero secrets; the names the PyPI declaration carries: owner markalosey, repo kepric-decomp, workflow release.yml, environment pypi)." — the release job absent (the gap priced in the first report's §3).
- AFTER (:1-9, 9 comment lines): the same list, its tail recomposed — "...environment pypi), release (the GitHub release present at the tag — the built artifacts attached, softprops/action-gh-release)." — ALL FOUR NAMED, the chain's order: build → wheel-test (the wheel-tested suite) → publish → release.

## 2 — THE BYTE-PROOF (the pre-edit read vs the post-edit read, this session's own instruments)

- LINES 1-7 BYTE-IDENTICAL before/after (the three standing descriptions untouched — the cure scoped to the gap alone, nothing renovated).
- THE DELTA EXACTLY: the old line 8's tail — "# environment pypi)." → "# environment pypi), release (the GitHub release present at the tag — the" — plus ONE added line — "# built artifacts attached, softprops/action-gh-release)." Nothing else in the comment block moved.
- THE FILE: 83 → 84 lines (the comment block 8 → 9).
- THE WORKFLOW BODY BYTE-IDENTICAL, one line-number shift only: name: Release :10→:11; on: :12-15→:13-16; jobs: :17→:18; build :18-31→:19-32; wheel-test :33-54→:34-55; publish :56-68→:57-69; release :70-83→:71-84 — every line byte-matched against this session's pre-edit read, the standing jobs and the release job alike untouched.

## 3 — THE READ-BACK'S FINDINGS

- THE HEADER NAMES FOUR ✓ — build, the wheel-tested suite (wheel-test), publish, release (:3-9), the list's order the chain's own.
- THE JOBS BYTE-IDENTICAL ✓ — the whole body byte-matched, the one-line shift the only difference (§2 above).
- THE CHAIN'S ORDER WHOLE ✓ — the job chain read again whole: build (:19) → wheel-test (:34, needs: build) → publish (:57, needs: wheel-test) → release (:71, needs: publish); the header's list now names exactly that chain.
- RUFF CLEAN — "All checks passed!" (lint check over the tree); the tree untouched beyond the workflow (one file, one hunk, this resume's one edit).

## 4 — NOT DONE

- Nothing else: no git acts, no shell, no other file touched, the release job's bytes untouched (the first edit's landing stands as landed). The header's cure closes the gap the first report priced; the packet's two edits now compose the whole — the job at the tail and the comment that names it.
