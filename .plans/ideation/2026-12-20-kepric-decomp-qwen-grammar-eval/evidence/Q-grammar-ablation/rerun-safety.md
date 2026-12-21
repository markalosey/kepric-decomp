# The re-run safety question — verified at the bytes (packet rerun-safety, tansa)

- Packet: rerun-safety (dispatched 2026-12-21, member: tansa); the collaborator's practical question before the overnight arm fire.
- Landed 2026-12-21 by shinko — the member's read whole in the ledger (projected at reports/rerun-safety.md); the answers here.

## The answers (each cited in the ledger's report)

1. **THE ARCHIVE — preserved untouched, by construction**: the run id minted fresh at every default fire (the UTC timestamp); the archive `{run}.jsonl` opened append per attempt; a new run id = a new file; the cut-off run's partial archive never opened again by any later fire (the docstring's own law: "the archive preserved per run, never overwritten by a later fire").
2. **THE CANONICAL — the sharper truth**: the canonical is written ONLY at the close — a cut-off's partial never reached it at all; after a cut-off the canonical holds the PREVIOUS complete fire's bytes (or is absent); on the re-run's close it is rewritten whole from the new run's receipts. It never appends to a partial, never accumulates across runs. THE GUARD NAMED: every receipt carries its run field — check it before trusting a post-cut-off summary (a referees run on the stale canonical would silently grade the previous fire).
3. **RESUME OR RE-FIRE — RE-FIRE, the whole battery from the top**: no skip-completed lane exists anywhere in the 572 lines (the archive touched at exactly two sites — mkdir and the live append; no read of any prior run's receipts); a re-run re-asks every (cell, ordinal) pair; the only idempotency is per-run isolation. Cost: the full ~950 asks again, ≈7-8 hours. No cheaper resume exists.
4. **THE RUNS LOG — appended across runs; the partial stands** (mode "a" everywhere, never truncated, never rotated).
5. **THE SUMMARY — close-only; the referee reads the canonical ALONE** (no argv anywhere in referees.py — it cannot take an archive path); a cut-off means the close never runs (KeyboardInterrupt propagates — not in the entry's catch tuple); the absent-canonical refusal self-describes the whole procedure (the Next-action names the fire command — the tool carries its own runbook). A partial summary of the cut-off run is derivable only at the hand (the archive byte-identical in format to a canonical — the homes pin proves it; landing its bytes at the canonical path, or importing referees() over the parsed rows).
6. **THE ONE FOOTGUN**: arms(run="<same-id>") with the same string would append into an existing archive (duplicate five-tuple keys, masked not flagged by the referee's last-attempt read); the CLI default (the fresh timestamp) cannot hit it — never hand-invoke the run parameter.
7. **THE PRE-FLIGHT SEQUENCE** (the probe re-earn NOT in arms.py — the route composition's own step, the mutable-serve law's cheap form): waves first (the 39 rows, minutes — P9's tokenizer asks zero-generation; P8 the one long ask; P11 the props read), then arms. Neither touches the other's home.

## The surprise

**The dist home is clean — the arm fire has never started in this tree** (the runs log, canonical, and summary all absent — the runs log the first artifact any fire writes; its absence means no fire has begun). The re-run question is entirely prospective; there is no partial to preserve yet. Also named: the route-composition doc predates the fork ruling on thinking (composition says thinking-on; the built code fires thinking-off per the ruling — the code the truth at the bytes).

## The safe re-run procedure (the command sequence)

```
# A cut-off happened. Nothing to clean, nothing lost:
#   dist/arm-receipts/{run}.jsonl  — the partial archive, STANDS AS DATA
#   dist/arm-runs.log             — the partial log, STANDS
#   dist/arm-receipts.jsonl       — the previous fire's bytes (or absent); rewritten at the new close
#   dist/arm-summary.json         — absent/stale until a fire closes
uv run python -m kepric_decomp.harness.arms      # re-fire whole: fresh run id, new archive, full battery (~7-8h)
uv run python -m kepric_decomp.harness.referees   # any time after a close: re-derive the summary from the canonical
```

