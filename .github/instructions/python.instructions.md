---
applyTo: src/**/*.py
---

# Python コーディング規約

## Flask パターン
- `create_app()` ファクトリパターンを使用
- Blueprint でルート管理（機能ごと）
- すべての Blueprint を `routes.py` に登録

```python
example_bp = Blueprint("example", __name__)
```

## 型ヒント
- `Optional[X]` ではなく `X | None` を使用
- タプルの戻り値: `tuple[T1, T2]`
- コレクションは小文字: `list[str]`, `dict[str, int]`

```python
def get_user(user_id: int) -> dict[str, str] | None: ...
```

## エラーハンドリング
- `flask.abort()` または `werkzeug.exceptions.HTTPException` を使用
- カスタムエラーは `HTTPException` を継承
- レスポンスは JSON 形式のみ

```python
from werkzeug.exceptions import NotFound
def get_item(item_id: int) -> dict[str, str]:
    item = repository.find(item_id)
    if item is None: raise NotFound(f"Item {item_id}")
    return item
```

## インポート
- uv + ruff の isort 互換順序に従う
- 順序: 標準ライブラリ → サードパーティ → ローカル（グループは空行で区切る）
