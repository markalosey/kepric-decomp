<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — public/walk-extract

**Route:** kepric-decomp-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-03T01:01:37Z |
| 2 | report | tansa | 2026-12-03T01:03:35Z |
## Reported by tansa — 2026-12-03T01:03:35Z

THE BLIND WALK'S COMMAND BLOCK — verbatim extraction (tansa, public/walk-extract)

SOURCE (the only read): /Users/marklosey/projects/kepric/kepric-decomp/.plans/ideation/2026-12-02-kepric-decomp-release/reports/public/walk.md — moho's blind walk script (lines 18-129). Every command line below is moho's byte, verbatim, in firing order; the bracketed walk.md line citations are the provenance.

INVENTORY: 15 command invocations + 1 file birth, ordered — SETUP (2 mkdirs, walk.md lines 20-21; the junro.json birth, line 23 names the path, lines 25-31 the JSON), ASK 1 (1a line 41, 1b line 45), ASK 2 (one multi-line command, lines 60-63), ASK 3 (3a line 75, 3b line 79, 3c line 83), ASK 4's six stumbles (4a line 94, 4b line 100, 4c line 106, 4d line 112, 4e lines 120-121 fired twice, 4f line 127).

EQUIVALENCE (the ask texts): each ask's standalone composed text — walk.md line 37 (ASK 1), lines 53-56 (ASK 2), line 71 (ASK 3), line 118 (ASK 4e) — is byte-identical to the text quoted inside its command; the commands carry the ask texts verbatim.

FRAMING NOTE: the `#` ask-number comments and the heredoc wrapper birthing junro.json are this extraction's firing frame (the dispatch demands ONE numbered, fireable block); the command lines and the JSON between the heredoc fences are moho's own bytes, unaltered — nothing recomposed.

THE COMMAND BLOCK:

# ── SETUP — THE THROWAWAY GROUND (walk.md lines 20-21) ──
mkdir -p /tmp/kepric-decomp-walk/throwaway-effort/.junro
mkdir -p /tmp/kepric-decomp-walk/empty-dir

# the throwaway record's birth (walk.md line 23 names the path; lines 25-31 the JSON, verbatim)
cat > /tmp/kepric-decomp-walk/throwaway-effort/.junro/junro.json <<'EOF'
{
  "plan": {
    "stages": [
      {"id": "draft", "increments": [{"id": "gate"}]}
    ]
  }
}
EOF

# ── ASK 1a — the console script (walk.md line 41) ──
kepric-decomp "prune the dead links from the readme before the tag"

# ── ASK 1b — the module form (walk.md line 45) ──
python -m kepric_decomp "prune the dead links from the readme before the tag"

# ── ASK 2 — the fat ask, the multi-line quote (walk.md lines 60-63) ──
kepric-decomp "Batch the release chores in one sitting:
1. regenerate the gallery from the manifest
2. bump the version constant in the module
3. write the changelog entry for the tag"

# ── ASK 3a — accept branch 1, the effort directory (walk.md line 75) ──
kepric-decomp --store /tmp/kepric-decomp-walk/throwaway-effort "record the sizing verdict in the effort's notes"

# ── ASK 3b — accept branch 2, the .junro/ directory itself (walk.md line 79) ──
kepric-decomp --store /tmp/kepric-decomp-walk/throwaway-effort/.junro "record the sizing verdict in the effort's notes"

# ── ASK 3c — accept branch 3, the junro.json file (walk.md line 83) ──
kepric-decomp --store /tmp/kepric-decomp-walk/throwaway-effort/.junro/junro.json "record the sizing verdict in the effort's notes"

# ── ASK 4a — stumble 1, the hyphen (walk.md line 94) ──
python -m kepric-decomp "prune the dead links from the readme before the tag"

# ── ASK 4b — stumble 2, the flag form (walk.md line 100) ──
kepric-decomp --max_p 3 "prune the dead links from the readme before the tag"

# ── ASK 4c — stumble 3, the unreadable file (walk.md line 106) ──
kepric-decomp --file /tmp/kepric-decomp-walk/does-not-exist.txt

# ── ASK 4d — stumble 4, the wrong-form store (walk.md line 112) ──
kepric-decomp --store /tmp/kepric-decomp-walk/empty-dir "record the sizing verdict in the effort's notes"

# ── ASK 4e — stumble 5, the cue misunderstanding; first fire, cues off (walk.md line 120) ──
kepric-decomp "(1) survey the pins (2) draft the shape (3) record the map"
# ── ASK 4e — second fire, cues on (walk.md line 121) ──
kepric-decomp --cues "(1) survey the pins (2) draft the shape (3) record the map"

# ── ASK 4f — stumble 6, the apply-all floor under the cues (walk.md line 127) ──
kepric-decomp --cues "apply all eight items"

END OF THE COMMAND BLOCK — 15 invocations + 1 birth, whole, verbatim, ordered; ready for the ruling party's firing.
