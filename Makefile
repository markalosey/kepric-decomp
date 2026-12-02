# kepric-decomp — the birth Makefile (§5(b)1): the lint wrapper's targets.
#
# The 0/0/0 bar's legs: `make check` (ruff + the .plans/ tracked-never-ignored
# guard) and `make typecheck` (pyright over the [tool.pyright] include set).
# The lint wrapper invokes `make lint` and `make typecheck`; the foundations
# gate runs `make check` and `make typecheck`. Zero suppressions anywhere:
# with no package sources yet the legs pass clean by construction, never by
# suppression.

.PHONY: check lint typecheck guard-plans

check: lint guard-plans ## the gate's check leg: ruff + the .plans/ tracked-never-ignored guard

lint: ## ruff over the tree — the zero-findings bar's lint leg
	uv run ruff check .

typecheck: ## pyright (via uvx — not a project dep at the birth; NO [project] table) over the [tool.pyright] include set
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
