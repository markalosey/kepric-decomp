<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — release/shell-read

**Route:** kepric-decomp-release (composed) | **Events:** 5 | **Reports:** 4

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-02T13:43:44Z |
| 2 | report | tansa | 2026-12-02T13:44:34Z |
| 3 | report | tansa | 2026-12-02T13:47:09Z |
| 4 | report | tansa | 2026-12-02T13:49:31Z |
| 5 | report | tansa | 2026-12-02T13:54:05Z |
## Reported by tansa — 2026-12-02T13:44:34Z

tansa (discover) — THE SHELL READ, one ask, one session, one dispatch. File: /Users/marklosey/projects/kepric/kepric-decomp/.plans/ideation/2026-12-02-kepric-decomp-release/.junro/junro.json — read whole (161 lines, under the read instrument's 2000-line default, no slice); the gates region targeted and grep-verified. Read-only by design: no writes, no git, no shell.

(1) TOTAL LINE COUNT: 161. The file's last line is 161 (the root object's closing brace); the read instrument reports "(End of file — total 161 lines)". Every line seen, none truncated in the region of interest.

(2) THE "gates" REGION — VERBATIM WITH LINE NUMBERS, LEADING SPACES INCLUDED. The file's single "gates" key sits at LINE 8 (grep-verified: exactly one "gates" key in the file — line 8; the other "gates" matches at lines 3, 33, 92, 116, 124, 126, 156, 157 are the word "gates" inside string values, never a key). The region = 4 lines before (lines 4–7), the gates line itself (line 8), 4 lines after (lines 9–12):

  4:   "status": "composed",
  5:   "instance": 1,
  6:   "worktree": "kepric-decomp",
  7:   "stages": [],
  8:   "gates": [],
  9:   "checkpoints": [],
 10:   "open_questions": [
 11:     {
 12:       "id": "Q-release-first",

Byte-exact notes (every byte matters, leading spaces included): lines 4–10 each begin with exactly two spaces (0x20 0x20); line 11 begins with four spaces; line 12 begins with six spaces. Line 8's exact content is the byte sequence: 0x20 0x20 "gates" 0x3A 0x20 0x5B 0x5D 0x2C — two spaces, the quoted key, colon, one space, the empty list, trailing comma.

(3) THE VALUE CONFIRMED: YES — the value on line 8 is exactly [] (the empty JSON list), immediately followed by the trailing comma. It is NOT an object/map ({}), not null, not a spaced variant: `  "gates": [],`.

The region anchors the repair patch: the malformed gates container is line 8, surrounded by "stages": [] at line 7 and "checkpoints": [] at line 9. The add-gate refusal recorded at this store (the amendment at line 124, FR-MEM-0010) priced it: "Expected: an object at the route's gates (the gates map) / Found: list". The read is the evidence; the patch is shinko's.
## Reported by tansa — 2026-12-02T13:47:09Z

tansa (discover) — FOLLOW-UP on packet release/shell-read, same session: THE STAGES CONTRADICTION RESOLVED FIRST-HAND. Instruments: the whole-file read (161 lines, in context since the first ask — every grep line number below matches it, the file unchanged), four greps, two directory listings. Read-only: no writes, no git, no shell. Priced honestly: tansa's junro grant is packet report only — query status was NOT run from this seat; the rendering source is priced from the file's own evidence, named as such below.

(1) TOP-LEVEL KEYS IN ORDER (root object: `{` at line 1, `}` at line 161):
1. `id` — line 2 — span 2 — scalar string
2. `title` — line 3 — span 3 — scalar string
3. `status` — line 4 — span 4 — scalar string ("composed")
4. `instance` — line 5 — span 5 — scalar number (1)
5. `worktree` — line 6 — span 6 — scalar string
6. `stages` — line 7 — span 7 — EMPTY LIST, verbatim `  "stages": [],`
7. `gates` — line 8 — span 8 — EMPTY LIST, verbatim `  "gates": [],` (the repair patch's anchor, unchanged)
8. `checkpoints` — line 9 — span 9 — EMPTY LIST, verbatim `  "checkpoints": [],`
9. `open_questions` — line 10 — span 10–36 — list container (`[` line 10, `],` line 36), 5 question objects
10. `amendments` — line 37 — span 37–128 — list container (`[` line 37, `],` line 128), 12 amendment objects
11. `structure` — line 129 — span 129–160 — list container (`[` line 129, `]` line 160), 5 STAGE objects

The structure container's five stage objects, each with keys id/purpose/entry_condition/increments: battery 130–135 (increments empty, line 134), engine 136–141 (line 140), repack 142–147 (line 146), public 148–153 (line 152), publish 154–159 (line 158).

(2) THE GREPS — every match, line number, classification (KEY / VALUE inside a container / prose inside a string):

"battery" — 19 matches: 3, 13, 39, 47, 60, 68, 76, 84, 92, 124, 126, 131, 132, 138, 139, 144, 145, 150, 156.
- KEY: NONE — no line anywhere carries "battery" as a JSON key.
- VALUE inside a container: line 131 `      "id": "battery",` — the id string of the battery stage object inside the structure container.
- PROSE inside strings: all the rest — line 3 (title), 13 (question text, open_questions), 39/47/60/68/76/84/92/124 (amendment "what" strings), 126 (amendment "why"), 132/138/144/150/156 (purpose strings inside structure), 139/145 (entry_condition strings inside structure).

"repack" — 10 matches: 22, 60, 76, 84, 100, 124, 133, 143, 144, 151.
- KEY: NONE.
- VALUE inside a container: line 22 `      "id": "Q-release-repack",` (question id, open_questions); line 143 `      "id": "repack",` (stage id, structure).
- PROSE inside strings: 60/76/84/100/124 (amendment "what"), 133 (entry_condition inside structure — "Q-release-repack's one-act width"), 144 (purpose inside structure), 151 (entry_condition inside structure — "refire-gate + repack-gate green").

"THE GOLDEN BATTERY" — 2 matches: line 60 (amendment "what", the compose-stage provenance stamp inside amendments), line 132 (the battery stage's purpose string inside structure). Both prose inside strings.

"THE ENGINE" — 2 matches: line 68 (amendment "what", the compose-stage engine stamp inside amendments), line 138 (the engine stage's purpose string inside structure). Both prose inside strings.

So the five stages appear in the file TWICE each — once as provenance (the compose-stage argument stamps inside amendments, lines 60/68/76/84/92) and once as structured records (the five objects inside structure, lines 130–159).

(3) THE .junro/ DIRECTORY — 4 entries (my read instrument returns names; sizes not given):
- `.junro.json.lock`
- `.packets.jsonl.lock`
- `junro.json`
- `packets.jsonl`
Files besides junro.json and packets.jsonl: TWO, and BOTH ARE LOCKS — `.junro.json.lock` and `.packets.jsonl.lock`, one lock per data file. No other data files, no hidden state files. (The store root, additionally listed, holds `.junro/` and `reports/` — the reports directory being the projection home of the packet reports.)

(4) THE VERDICT: the five composed stages LIVE IN junro.json ITSELF — in the "structure" container (lines 129–160), NOT in the "stages" container, NOT in another file, NOT nowhere-on-disk. Line 7 is verbatim `  "stages": [],` AND the five stages with full purposes are on disk — both reads are the whole truth. The born shell (amendment at line 47: "the shell (.junro/junro.json — id, title, status composed, instance 1, worktree, the empty containers)") came up with stages/gates/checkpoints empty; compose-stage wrote its five stage objects into "structure" and its provenance stamps into "amendments", leaving the born containers untouched. The engine's query status renders the five stages from the structure container — priced from file-first evidence, since this seat cannot run query status: (a) keikaku's own composition record (amendment at line 124) says verbatim "FIVE STAGES LANDED (battery → engine → repack → public → publish — their purposes + entry conditions at the structure)"; (b) the structure container's objects carry exactly a composed stage's fields (id/purpose/entry_condition/increments), matching a "five stages with full purposes" rendering; (c) no other file in .junro/ carries them. The dispatcher's assumption — that query status renders the "stages" key — is the contradiction's seed; the rendering rides "structure".

REPAIR-PATCH RIDER (unchanged from the first report, now with the stages fact): the patch's anchor remains line 8 (`  "gates": [],` — the list where the engine expects its gates map, FR-MEM-0010, "Expected: an object at the route's gates (the gates map) / Found: list"); the empty "stages" container at line 7 is the born shell's untouched form, not the recorded blocker — whether it too must become a map is shinko's ruling to make, priced here as a finding only. The increments inside every structure stage object are empty (lines 134/140/146/152/158), consistent with the blocked mint recorded at line 124.
## Reported by tansa — 2026-12-02T13:49:31Z

tansa (discover) — THIRD REPORT on packet release/shell-read, same session: THE POST-EDIT RE-READ. The collaborator ruled and reports making the one-line shell repair (line 8, the gates container's type fix: [] → {}) at their editor (the bypass channel). tansa re-read the file WHOLE and FRESH (the stale context discarded by law — a post-edit read must come from the disk, and the read instrument returned the file's current bytes, 161 lines, no slice of the region), plus a corroborating grep for the five stage ids. Read-only: no writes, no git, no shell.

(1) LINE 8's EXACT CURRENT BYTES: STILL `  "gates": [],` — THE EMPTY LIST, NOT `  "gates": {},`. The fresh read returns line 8 verbatim as two spaces, the quoted key, colon, one space, the empty list, trailing comma — byte sequence 0x20 0x20 + "gates" + 0x3A + 0x20 + 0x5B + 0x5D + 0x2C. The single gates key sits at line 8 as before (the file's layout unchanged: line 7 stages, line 8 gates, line 9 checkpoints).

(2) LINES 7 AND 9: UNCHANGED, AS BORN — line 7 verbatim `  "stages": [],`, line 9 verbatim `  "checkpoints": [],` (each two leading spaces, the same byte form as the first read).

(3) TOTAL LINE COUNT: 161 — UNCHANGED. The read instrument reports "(End of file — total 161 lines)", the root object's closing brace at line 161. A one-line type fix would have left the count at 161 either way; the count alone does not distinguish — the bytes at line 8 do, and they are the list.

(4) THE FIVE STAGE IDS: ALL PRESENT, THE ENGINE'S RECORDS UNTOUCHED. The grep `"id": "(battery|engine|repack|public|publish)"` returns exactly 5 matches: line 131 `      "id": "battery",`, line 137 `      "id": "engine",`, line 143 `      "id": "repack",`, line 149 `      "id": "public",`, line 155 `      "id": "publish",` — the structure container (lines 129–160) intact, every purpose/entry_condition/increments line as first read.

THE VERDICT (the finding, priced honestly): THE EDIT IS NOT ON DISK — the gates container at line 8 remains the malformed list; the collaborator's one-line repair did not reach this file. The fresh whole-file read is byte-comparable line by line against the first read and NOTHING differs — not line 8, not any line (the two truncated-to-2000-chars display lines, 68 and 124, truncate at the same content in both reads; the region of interest was never truncated). Possible causes priced from tansa's seat, all hypotheses named as such: the editor's buffer never saved; the edit landed in a different file or a different copy of the store; the repair was made but reverted. The disk is the truth: the blocker (FR-MEM-0010 — "Expected: an object at the route's gates (the gates map) / Found: list") STANDS; the eight gates' mint remains blocked; the re-earn (add-gate × 8) still waits on line 8 becoming `  "gates": {},`. The repair patch itself is unchanged from the first report: line 8, the two bracket bytes swapped to braces, every other byte of the file untouched.
## Reported by tansa — 2026-12-02T13:54:05Z

tansa (discover) — FOURTH REPORT on packet release/shell-read, same session: THE POST-REPAIR VERIFICATION, BYTE-TRUE FROM DISK. The collaborator says the repair has landed; tansa re-read the file WHOLE and FRESH (stale context discarded by law, the disk the truth) plus the corroborating id grep. Read-only: no writes, no git, no shell.

(1) LINE 8's EXACT CURRENT BYTES: `  "gates": {},` — THE EMPTY JSON OBJECT. THE REPAIR LANDED. Byte sequence: 0x20 0x20 + "gates" + 0x3A + 0x20 + 0x7B + 0x7D + 0x2C — two leading spaces, the quoted key, colon, one space, the two braces, trailing comma. The malformed list is gone; the container is now the map form the engine expects.

(2) LINES 7 AND 9: UNCHANGED, AS BORN — line 7 verbatim `  "stages": [],`, line 9 verbatim `  "checkpoints": [],` (two leading spaces each, the born shell's form).

(3) TOTAL LINE COUNT: 161 — UNCHANGED ("(End of file — total 161 lines)", the root object's closing brace at line 161). The one-line type fix changed nothing else about the count.

(4) THE FIVE STAGE IDS PRESENT, THE FILE OTHERWISE BYTE-IDENTICAL TO THE PRIOR READS: the grep `"id": "(battery|engine|repack|public|publish)"` returns exactly 5 matches — line 131 "battery", line 137 "engine", line 143 "repack", line 149 "public", line 155 "publish" — the structure container (lines 129–160) intact, every purpose/entry_condition/increments line as prior read (increments all empty: lines 134/140/146/152/158). The fresh read compared line by line against the prior reads: EXACTLY ONE DIFFERENCE — line 8, the two bracket bytes swapped to braces. Lines 1–7 identical; lines 9–161 identical (the same layout, the same 12 amendments, the same 5 open questions, the same 5 stage objects; the two display-truncated lines 68 and 124 truncate at the same content in every read). A repair that touches more than line 8 would be a finding — NO such finding: the patch landed clean, one line, two bytes.

THE VERDICT: THE SHELL REPAIR IS VERIFIED BYTE-TRUE. The born blocker (FR-MEM-0010 — "Expected: an object at the route's gates (the gates map) / Found: list") is dissolved at its root: the gates container now carries the map form. The eight composed gates' mint (add-gate × 8 — battery-gate, engine-gate, refire-gate, repack-gate, docs-gate, walk-gate, publish-gate + the composition's eighth, per keikaku's record at line 124) can proceed against a shell the engine will accept. From tansa's seat the read closes here; the re-earn is keikaku's sitting.
