# jikko report — packet profile/fire-battery, the firing's outcome

### The firing — GREEN, twice

The introspected etl battery op **does admit the worktree-rooted form** (`project=` + `tests=` the escape hatch, host-side) — no gap to report. Fired at the worktree form, running from the worktree's own venv (`rootdir: …/.worktrees/tool-ambiguity-reduction`, engine at the worktree venv's site-packages), the corpus fully visible — the two-worlds skip never fired, no sandbox refusal on the `.scratch/` write (no `DECOMP_PROFILE_OUTPUT` pin needed).

Verbatim tail (the standing run, post-lint-fix re-fire):
```
============================== 5 passed in 4.25s ==============================
[etl] battery custom: 1 file(s), timeout=600s
[etl] battery custom: GREEN (1 file(s), 5.3s)
```
collected 5 / **5 passed / 0 failed / 0 skipped** (identical on the first fire: 5 passed in 4.34s).

### The JSON at the designed path

`/Users/marklosey/projects/kepric/hikari/.worktrees/tool-ambiguity-reduction/.scratch/decomp-corpus-profile.json` — exists, **2,156,428 B (2.1 MB)**, 27,556 lines. Header's **engine.version = "0.2.0"** (package kepric-decomp, module_path = the worktree venv's `site-packages/kepric_decomp`, config `DecompConfig.junro() (explicit, env-proof)`; battery_sha256 `2d725903…` — the landed post-fix bytes, coherent with the tree).

### The lint verdict + the fix delta

My lint at the repo's own gate **fired the same I001** — the rode-along's finding adjudicated as correct at the repo gate, not a harness-lint classification artifact. The lint tool applied its own fix form in place: `Found 1 error (1 fixed, 0 remaining) … All checks passed!`

The exact delta (753 → 749 lines): (1) **The I001 fix** — the import block at lines 95-97: the split `import kepric_decomp` / `import pytest` blocks merged into ONE block (`kepric_decomp`, `pytest`, then `from kepric_decomp import …`), one line removed. The repo's ruff config carries no `known-first-party` and `src = ["src"]`, so `kepric_decomp` resolves as third-party — the block split that read canonical against the family precedent (`hikari.*` IS first-party there) is what the gate refused at this tree. (2) **A ruff-format pass (no semantic change)** — whitespace/reflow only: `first[len("gitdir:") :].strip()` (slice spacing), and the elif-condition paren reflow at the false-thin ladder check.

### Surprises — none material

- **Corpus-walk gap: none** — `drift_cases: []` (0). Walk: 2 roots (worktree + main), 56 stores with packets / 56 walked, dedup_keys 1664; 1664 task events + 1542 prompt events measured. `.plans/completed`/`.plans/state` named as outside the union, per design.
- One sequencing note, resolved: the lint fix landed after the first fire, so the first JSON's battery_sha256 named pre-fix bytes; I re-fired once — the standing artifact is the post-fix run, 5-passed GREEN. Measurements identical across both runs (only the designed varying fields differ: generated_at, the latency measurements).

Nothing else touched: no store writes, no pin moves, no src/ bytes — the battery's only write is the scratch JSON (atomic tmp+replace), and `wrote_store` stayed False at every wired row. Green for shindan's phase B re-attach.
