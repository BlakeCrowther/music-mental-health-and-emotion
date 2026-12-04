.PHONY: bootstrap lint format typecheck test verify

# -o overwrites, so an updated zip refreshes its CSV.
bootstrap:
	uv sync --locked
	unzip -oqq 'data/*.zip' -d data

lint:
	uv run ruff check .
	uv run ruff format --check .
	tools/check-doc-frontmatter

format:
	uv run ruff check --fix-only .
	uv run ruff format .

typecheck:
	uv run pyright

test:
	uv run pytest

verify: lint typecheck test
