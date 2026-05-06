---
applyTo: **/*.py
description: "Use when: ワークスペース内の Python ファイルを読む・編集するとき。型ヒント、docstring、インポート順、例外設計、Python 3.12 記法を扱うタスク。"
---

# Python コーディング規約

## 呼ばれる条件

- 対象が `**/*.py` のとき
- 型ヒント、docstring、インポート、例外設計、Python 3.12 の書き方を触るとき
- フレームワーク固有ではない Python 規約を参照したいとき

## 型ヒント

- `Optional[X]` ではなく `X | None` を使用
- タプルの戻り値: `tuple[T1, T2]`
- コレクションは小文字: `list[str]`, `dict[str, int]`

```python
def get_user(user_id: int) -> dict[str, str] | None: ...
```

## ドキュメント

- 公開関数・メソッドには Google スタイルの docstring を付ける
- `Args` / `Returns` / `Raises` を必要に応じて明記する

```python
def load_user(user_id: int) -> dict[str, str] | None:
    """ユーザー情報を返す。

    Args:
        user_id: ユーザー ID。

    Returns:
        ユーザー情報。存在しない場合は None。
    """
```

## 例外設計

- 失敗を握りつぶさず、呼び出し側が判断できる例外を送出する
- `None` を返すか例外を送出するかを関数単位で一貫させる
- フレームワーク固有の例外規約は別 instruction に分離する

## インポート

- uv + ruff の isort 互換順序に従う
- 順序: 標準ライブラリ → サードパーティ → ローカル（グループは空行で区切る）
