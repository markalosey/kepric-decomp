# kepric-decomp — the lint wrapper's targets over a packaged, zero-dependency
# Python tree. The targets, each named with its one-line truth:
#
# check: the gate's check leg: ruff + the .plans/ tracked-never-ignored guard
# lint: ruff over the tree — the zero-findings bar's lint leg
# typecheck: pyright (a dev-dep at the [project] table's extra) over the [tool.pyright] include set
# guard-plans: the .plans/ tracked-never-ignored guard — a named check, never the template's silence
# walk: the tag-gate's one command — the fresh build, then the marker-gated walk test at the installed wheel
# refire: the corpus re-fire at the release gate — the marker-gated suite over the union's dispatch texts
#
# gallery: the corpus's own local fire — the manifest's rows over the engine, the acceptance instrument
#
# Zero suppressions anywhere: a suppression is a ruling, and there is none.

.PHONY: check lint typecheck guard-plans walk refire gallery probe fire

check: lint guard-plans ## the gate's check leg: ruff + the .plans/ tracked-never-ignored guard

lint: ## ruff over the tree — the zero-findings bar's lint leg
	uv run ruff check .

typecheck: ## pyright (a dev-dep at the [project] table's extra) over the [tool.pyright] include set
	uv run pyright

guard-plans: ## the .plans/ tracked-never-ignored guard — a named check, never the template's silence
	@command -v git >/dev/null 2>&1 || { echo "guard-plans: FAIL — git is not available (the guard is a git check-ignore query)"; exit 1; }; \
	git rev-parse --git-dir >/dev/null 2>&1 || { echo "guard-plans: FAIL — the tree is not a git work tree (the guard is a git check-ignore query)"; exit 1; }; \
	status=0; \
	if [ ! -e .plans ]; then \
		echo "guard-plans: FAIL — .plans/ (the family's record home) is absent"; \
		status=1; \
	fi; \
	ignored=$$(find .plans -print 2>/dev/null | git check-ignore --no-index --stdin 2>/dev/null); \
	if [ -n "$$ignored" ]; then \
		echo "guard-plans: FAIL — git check-ignore matches .plans/ paths (the record home is tracked-never-ignored):"; \
		printf '%s\n' "$$ignored"; \
		status=1; \
	fi; \
	swallowed=$$(find . \( -name .git -o -name node_modules \) -prune -o -print 2>/dev/null | git check-ignore -v --no-index --stdin 2>/dev/null | awk -F'\t' 'BEGIN { n = split("lib/ lib64/ env/ venv/ ENV/ env.bak/ venv.bak/ parts/ var/ target/", P, " "); for (i = 1; i <= n; i++) set[P[i]] = 1 } split($$1, f, ":") >= 3 && (f[3] in set) { print "  " $$2 "  (swallowed by the stock .gitignore entry " f[3] " at " f[1] ":" f[2] ")" }'); \
	if [ -n "$$swallowed" ]; then \
		echo "guard-plans: FAIL — a broad generic .gitignore entry (lib/, env/venv/, parts/, var/, target/ and their stock kin) would swallow a real path — named, never silently kept:"; \
		printf '%s\n' "$$swallowed"; \
		status=1; \
	fi; \
	if [ "$$status" -eq 0 ]; then \
		echo "guard-plans: PASS — .plans/ is tracked-never-ignored; no broad generic .gitignore entry (lib/, env/venv/, parts/, var/, target/) swallows a real path"; \
	fi; \
	exit $$status

walk: ## the tag-gate's one command — the fresh build, then the marker-gated walk test at the installed wheel
	uv build
	uv run pytest -m walk
refire: ## the corpus re-fire at the release gate — the marker-gated suite over the union's dispatch texts
	uv run pytest -m refire
gallery: ## the corpus's own local fire — the manifest's rows over the engine, the acceptance instrument
	uv run python fixtures/run_gallery.py

probe: ## the harness's thinking-mode probe — one pinned ask at each form, the chosen form named
	uv run python -m kepric_decomp.harness.probe

fire: ## the harness's battery — the labeled corpus whole vs decomposed at the ruled serve, the receipts at dist/
	uv run python -m kepric_decomp.harness.fires
