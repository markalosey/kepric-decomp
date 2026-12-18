<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — renderer/engine-read

**Route:** strategies (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T23:55:27Z |
| 2 | report | tansa | 2026-12-17T23:59:16Z |
## Reported by tansa — 2026-12-17T23:59:16Z

# THE RENDERER ENGINE-READ (packet renderer/engine-read, 2026-12-17)

[Filed by the convenor from the member's verbatim return — shinko. The return's first pass carried the named windows but cut one return short (the verdict-assembly window ended at the ceiling's close :181 — the OK return and the resolve()/run_decomp() head unp suplied); the member re-fired from the same session and returned both missing spans — both pieces carried. Read-back verified: measure.py 323 / judge.py 190 lines (matching rikai's mechanism read and the tree census); every named checkpoint confirmed at its cited line (Inventory fields :107-112, fork ints :289-290, cues gate :292, construction :316-323, advisory attach :145, fork ints :146-147, veto :158, ceiling :168-181, OK return :182-190); the windows are the engine diff's anchors — the composition surface whole.]

THE RETURN VERBATIM (first pass — measure.py whole, judge.py W1-W3):

**packet renderer/engine-read — the composition windows (tansa, read-only; both files read whole, nothing written)**

## measure.py — total 323 lines (LF; read whole :1-323)

**W1 — module docstring, first 30 lines (:1-30)**
```
  1  """Measure the work items a dispatch text bundles — the grammar.
  2
  3  Purpose:
  4      Measure the list dialects a text carries, counting ITEMS never
  5      prose shards: numbered lines and PATCH N — / TASK-N / LEG N —
  6      headers counted cuelessly; inline (1)(2)(3) markers and
  7      apply-all-N declarations counted only under the dispatch cues.
  8      No synthetic floors — the apply-all declaration floors the
  9      count at its named N (a measured declaration, never a padded
 10      statement); prose with no list dialect grounds to the empty
 11      inventory (semicolon clauses are prose, never shards).
 12      Under the cues, the unresolved choice counts: an either-or
 13      cluster with its partner in the same sentence, one decision
 14      item per cluster, the five measured exclusions honored; the
 15      resolution rule demotes forks resolved in text and the render
 16      names the offload phrases as the unresolved witnesses.
 17
 18  Refuses when:
 19      Nothing — a pure measurer; the empty inventory is a measurement,
 20      never an error.
 21
 22  Re-run:
 23      Deterministic: the same text and config produce the same
 24      inventory every time — no clock, no randomness, no environment
 25      read.
 26
 27  Touches:
 28      src/kepric_decomp/measure.py alone.
 29
 30  Provenance:
```

**W2 — the Inventory dataclass block whole (:102-112)**
```
102  @dataclass(frozen=True)
103  class Inventory:
104      """Inventory carries a measurement — the count, its dialects,
105      and the choice state the resolution rule determined."""
106
107      count: int
108      dialects: tuple[tuple[str, tuple[str, ...]], ...]
109      offload: tuple[str, ...] = ()
110      resolved: str | None = None
111      offloaded_forks: int = 0
112      resolved_forks: int = 0
```

**W3 — measure()'s cueless window (:260-300)**
```
260  def measure(text: str, config: DecompConfig) -> Inventory:
261      """Measure the text's work items — the dialects recognized as
262      lists, the cue-gated pair counted only under the dispatch cues,
263      the apply-all declaration flooring the count at its named N;
264      the unresolved choices counted under the cues, the resolution
265      rule demoting the resolved forks and naming the offloads."""
266      dialects: list[tuple[str, tuple[str, ...]]] = []
267      total = 0
268      claimed: list[tuple[int, int]] = []
269
270      numbered_matches = tuple(_NUMBERED.finditer(text))
271      claimed.extend(match.span() for match in numbered_matches)
272      numbered = tuple(match.group(1) for match in numbered_matches)
273      if numbered:
274          dialects.append(("numbered lines", numbered))
275          total += len(numbered)
276
277      header_matches = tuple(_HEADERS.finditer(text))
278      claimed.extend(match.span() for match in header_matches)
279      headers = tuple(
280          (match.group(1).strip() or match.group(0).strip())
281          for match in header_matches
282      )
283      if headers:
284          dialects.append(("patch/task/leg headers", headers))
285          total += len(headers)
286
287      floor = 0
288      forks = _find_forks(text, tuple(claimed))
289      offloaded_forks = sum(1 for fork in forks if fork[2])
290      resolved_forks = sum(1 for fork in forks if fork[3])
291      offload: tuple[str, ...] = ()
292      if config.dispatch_cues:
293          offload = tuple(fork[2] for fork in forks if fork[2])
294          inline_matches = tuple(_INLINE.finditer(text))
295          claimed.extend(match.span() for match in inline_matches)
296          inline = tuple(match.group(2) for match in inline_matches)
297          if inline:
298              dialects.append(("inline markers", inline))
299              total += len(inline)
300          for match in _APPLY_ALL.finditer(text):
```

**W4 — the Inventory construction site (:314-323)**
```
314      resolutions = [fork[3] for fork in forks if fork[3]]
315      resolved = resolutions[0] if resolutions else None
316      return Inventory(
317          count=total,
318          dialects=tuple(dialects),
319          offload=offload,
320          resolved=resolved,
321          offloaded_forks=offloaded_forks,
322          resolved_forks=resolved_forks,
323      )
```

## judge.py — total 190 lines (LF; read whole :1-190)

**W1 — module docstring, first 30 lines (:1-30)**
```
  1  """Judge the measured inventory against the frozen ceiling — the verdict.
  2
  3  Purpose:
  4      Judge the density of a dispatch text: run_decomp(text, config,
  5      **overrides) measures the text — the kwarg > config > preset
  6      precedence — and returns the verdict mapping, the four consumed
  7      fields (expected / found / next_action / exit_code) plus the
  8      lane field, ok, and the advisory report (the choice-language
  9      density, lane-indexed, threshold-free). The task lane refuses
 10      doctrine-shaped on two ruled classes — fat dispatches and,
 11      under the cues, offloaded choices (exit 1); the prompt tier
 12      measures and never refuses (exit 0 — a veto is the
 13      consumer's policy).
 14
 15  Refuses when:
 16      The task lane's measured count exceeds the ceiling — exit 1, the
 17      Found line carrying the measured count + the dialects that
 18      produced it + the true items (the found-line law); an unknown or
 19      wrongly-typed override raises TypeError.
 20      Under the cues, the second refusal class: an offloaded choice
 21      (a live fork plus an offload phrase in its sentence — the
 22      purity law), exit 1 with the class split as the next action.
 23
 24  Re-run:
 25      Deterministic: the same inputs produce the same verdict every
 26      time — no clock, no randomness, no environment read.
 27
 28  Touches:
 29      src/kepric_decomp/judge.py alone; the measurement imported from
 30      measure, the config from configure.
```

**W2 — _advisory whole (:88-105)**
```
 88  def _advisory(text: str) -> dict[str, int]:
 89      """The three-class choice-language density — advisory, never
 90      items, never vetoes (Q-release-verbs' ruling: the signal
 91      separates lanes and styles, never fat from thin)."""
 92      lowered = text.lower()
 93      leads = _SENTENCE_LEAD.findall(lowered)
 94      words = _WORD.findall(lowered)
 95      return {
 96          "imperative_initial": sum(
 97              1 for lead in leads if lead in _IMPERATIVE_INITIAL
 98          ),
 99          "choice_verbs": sum(
100              1 for word in words if word in _CHOICE_VERBS
101          ),
102          "decision_nouns": sum(
103              1 for word in words if word in _DECISION_NOUNS
104          ),
105      }
```

**W3 — the verdict assembly (:140-181)**
```
140      expected = (
141          f"at most {resolved.max_p} work items per dispatch "
142          f"(the policy ceiling, max_p={resolved.max_p})"
143      )
144      found = inventory.render()
145      advisory = _advisory(text)
146      advisory["offloaded_forks"] = inventory.offloaded_forks
147      advisory["resolved_forks"] = inventory.resolved_forks
148      if resolved.lane == "prompt":
149          return {
150              "expected": expected,
151              "found": found,
152              "next_action": _NEXT_ACTION_PROMPT,
153              "exit_code": 0,
154              "ok": True,
155              "lane": "prompt",
156              "advisory": advisory,
157          }
158      if inventory.offload:
159          return {
160              "expected": _EXPECTED_PURITY,
161              "found": found,
162              "next_action": _NEXT_ACTION_CLASS_SPLIT,
163              "exit_code": 1,
164              "ok": False,
165              "lane": "task",
166              "advisory": advisory,
167          }
168      if inventory.count > resolved.max_p:
169          return {
170              "expected": expected,
171              "found": found,
172              "next_action": (
173                  "decompose the dispatch into separate dispatches of one "
174                  "work item each, one at a time (the ceiling, "
175                  f"max_p={resolved.max_p}, is policy)"
176              ),
177              "exit_code": 1,
178              "ok": False,
179              "lane": "task",
180              "advisory": advisory,
181          }
```

**Read-back, verified:** measure.py 323 lines, judge.py 190 lines; every named checkpoint confirmed at its cited line. Nothing written or created on disk.

THE RETURN VERBATIM (the resumed completion — judge.py's two remaining spans):

**judge.py — :106-139**
```
106
107
108  def resolve(
109      config: DecompConfig | None, overrides: dict[str, object]
110  ) -> DecompConfig:
111      """Resolve the effective config — kwarg over config over preset;
112      an unknown override key or a wrongly-typed value raises
113      TypeError, the preset never mutated."""
114      base = config if config is not None else DecompConfig()
115      for key, value in overrides.items():
116          if key not in ("max_p", "dispatch_cues", "lane"):
117              raise TypeError(f"unknown override {key!r}")
118          if key == "max_p" and (
119              isinstance(value, bool) or not isinstance(value, int)
120          ):
121              raise TypeError("max_p must be an int")
122          if key == "dispatch_cues" and not isinstance(value, bool):
123              raise TypeError("dispatch_cues must be a bool")
124          if key == "lane" and value not in ("task", "prompt"):
125              raise TypeError("lane must be 'task' or 'prompt'")
126      return dataclasses.replace(base, **overrides)
127
128
129  def run_decomp(
130      text: str,
131      config: DecompConfig | None = None,
132      **overrides: object,
133  ) -> dict[str, object]:
134      """Run the decomposition gate over the text — measure the work
135      items it bundles, refuse the fat ones doctrine-shaped, return
136      the verdict mapping (expected / found / next_action / exit_code
137      / lane / ok)."""
138      resolved = resolve(config, overrides)
139      inventory = measure(text, resolved)
```

**judge.py — :182-190**
```
182      return {
183          "expected": expected,
184          "found": found,
185          "next_action": _NEXT_ACTION_PASS,
186          "exit_code": 0,
187          "ok": True,
188          "lane": "task",
189          "advisory": advisory,
190      }
```

**Read-back, verified:** :106-107 blank; resolve() whole :108-126; :127-128 blank pair; run_decomp signature + docstring + head :129-139; the fourth verdict dict (OK/passing) :182-190, the file's last line :190 the closing `}`. Envelope unchanged (190 lines, LF, mtime 1797015007). Nothing written or created on disk.
