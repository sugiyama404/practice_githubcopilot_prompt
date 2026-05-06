.PHONY: install lint lint-fix format-check format test test-cov clean

install:
	uv sync --frozen

lint:
	uv run ruff check .

format-check:
	uv run ruff format --check .

ci-check: lint format-check

lint-fix:
	uv run ruff check --fix .

format:
	uv run ruff format .

fix: format lint-fix

test:
	uv run pytest

test-cov:
	uv run pytest --cov-report=html

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null; \
	rm -rf .pytest_cache htmlcov
