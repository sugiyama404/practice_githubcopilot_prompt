---
applyTo: tests/**/*.py
description: "Use when: tests 配下の pytest コードを読む・編集するとき。テスト命名、fixture、mocker、アサーション分割、カバレッジを扱うタスク。"
---

# テストコーディング規約

## 呼ばれる条件

- 対象が `tests/**/*.py` のとき
- pytest fixture、mocker、命名、coverage、アサーション設計を変えるとき

## テスト命名

`test_<対象>_<条件>_<期待結果>`

```python
def test_health_get_returns_200(client): ...
def test_create_user_with_valid_data_returns_201(client): ...
def test_get_user_when_not_found_returns_404(client): ...
```

## フィクスチャ

- `conftest.py` のみで定義
- スコープは最小限（function → module → session）
- 説明的な名前

## モック

- `pytest-mock` の `mocker` フィクスチャを使用
- `unittest.mock` は使用しない

```python
def test_service_calls_repository(mocker):
    mock_repo = mocker.patch("src.api.service.repository.find")
    mock_repo.return_value = {"id": 1}
    ...
```

## アサーション

- テスト関数ごとに 1 つのアサーション
- 複数の観点を確認する場合はテスト分割

```python
# 良い例: テスト分割
def test_health_returns_200(client): assert response.status_code == 200
def test_health_returns_ok_status(client): assert data["status"] == "ok"

# 悪い例: 複数アサーション
def test_health(client):
    assert response.status_code == 200
    assert data["status"] == "ok"
    assert "version" in data
```

## カバレッジ

- 目標: ≥80%
- 確認: `pytest --cov=src --cov-report=term-missing`
- 除外: `# pragma: no cover` (理由をコメント記載)
