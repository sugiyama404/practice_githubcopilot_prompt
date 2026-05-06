.PHONY: install lint format test test-cov clean

# 依存関係をインストールする
install:
	uv sync --frozen

# リント・フォーマットチェックを実行する
lint:
	uv run ruff check . && uv run ruff format --check .

# コードを自動フォーマットする
format:
	uv run ruff format . && uv run ruff check --fix .

# テストを実行する
test:
	uv run pytest

# カバレッジレポート付きでテストを実行する
test-cov:
	uv run pytest --cov-report=html

# 一時ファイルを削除する
clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null; \
	rm -rf .pytest_cache htmlcov
