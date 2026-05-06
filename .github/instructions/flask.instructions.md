---
applyTo: src/api/*.py,src/api/**/*.py
description: "Use when: Flask アプリ、Blueprint、route、endpoint を読む・編集するとき。create_app、routes.py 登録、HTTPException、JSON レスポンスを扱うタスク。"
---

# Flask 実装規約

## 呼ばれる条件

- 対象が `src/api/*.py` または `src/api/**/*.py` のとき
- Flask アプリ、Blueprint、route、endpoint、HTTP 例外を触るとき
- `create_app()`、`routes.py`、JSON レスポンスの実装方針を判断するとき

## アプリ構成

- `create_app()` ファクトリパターンを使用
- Blueprint でルートを機能ごとに分ける
- すべての Blueprint を `routes.py` で一元登録する

```python
example_bp = Blueprint("example", __name__)
```

## HTTP エラーハンドリング

- `flask.abort()` または `werkzeug.exceptions.HTTPException` を使用
- カスタムエラーは `HTTPException` を継承する
- エンドポイントのレスポンスは JSON 形式で返す

```python
from werkzeug.exceptions import NotFound


def get_item(item_id: int) -> dict[str, str]:
    item = repository.find(item_id)
    if item is None:
        raise NotFound(f"Item {item_id}")
    return item

```
