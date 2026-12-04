.PHONY: bootstrap lint format typecheck test verify

# Installs deps and unzips data/*.zip next to the archives (the CSVs the notebooks read are gitignored).
bootstrap:
	uv sync
	unzip -nqq 'data/*.zip' -d data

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
