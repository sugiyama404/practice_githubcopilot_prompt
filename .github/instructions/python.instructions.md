---
applyTo: "src/**/*.py"
---

# Python コーディング規約

## Flask パターン

- アプリケーションは必ず `create_app()` ファクトリ関数で生成する
- ルーティングは Blueprint を使って機能単位に分割する
- Blueprint の登録は `routes.py` で一元管理する

```python
# Blueprint の定義例
from flask import Blueprint

example_bp = Blueprint("example", __name__)
```

## 型ヒントの書き方

- `Optional[X]` ではなく `X | None` を使用する（Python 3.10+）
- 戻り値が複数ある場合は `tuple[T1, T2]` を使用する
- コレクション型は `list[str]`、`dict[str, int]` のように小文字で書く

```python
# 良い例
def get_user(user_id: int) -> dict[str, str] | None:
    ...

# 悪い例
from typing import Optional, Dict
def get_user(user_id: int) -> Optional[Dict[str, str]]:
    ...
```

## エラーハンドリング

- HTTP エラーは `flask.abort()` または `werkzeug.exceptions.HTTPException` を使用する
- カスタムエラーは `HTTPException` を継承して定義する
- エラーレスポンスは JSON 形式で統一する

```python
from werkzeug.exceptions import NotFound

def get_item(item_id: int) -> dict[str, str]:
    item = repository.find(item_id)
    if item is None:
        raise NotFound(f"Item {item_id} not found")
    return item
```

## インポート整理

- uv + ruff の `isort` 互換ルールに従う
- 標準ライブラリ → サードパーティ → ローカルの順に並べる
- 各グループは空行で区切る
- `from __future__ import annotations` は不要（Python 3.12 前提）
