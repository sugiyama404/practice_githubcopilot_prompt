---
description: "Use when: 層分離、責務移譲、Blueprint 配置、routes.py 登録、依存性注入、モジュール分割を判断するとき。キーワード: architecture, layer, service, repository, blueprint, route, dependency injection."
---

# アーキテクチャ規約

## 呼ばれる条件

- `src/**/*.py` の責務や配置を変えるとき
- `routes → service → repository` のどこに実装を置くか判断するとき
- Blueprint 追加、`routes.py` 登録、依存性注入、機能分割を扱うとき

## 3 層パターン

```
routes (HTTP) → service (ビジネスロジック) → repository (データアクセス)
```

- **routes**: リクエスト/レスポンス処理のみ（ビジネスロジックなし）
- **service**: ビジネスロジック（データベースに依存しない）
- **repository**: データソース抽象化（DB、API）

## 依存性注入

コンストラクタ経由で注入：

```python
class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self._repository = repository

    def get_user(self, user_id: int) -> dict[str, str]:
        user = self._repository.find(user_id)
        if user is None: raise NotFound(f"User {user_id}")
        return user
```

## Blueprint 命名

- 変数: `<機能>_bp` (例: `user_bp`)
- name: snake_case (例: `"user"`)
- url_prefix: `"/<機能>"` (例: `"/users"`)
- 場所: `src/api/endpoints/<機能>.py`
- 登録: `src/api/routes.py` (一元管理)

```python
user_bp = Blueprint("user", __name__, url_prefix="/users")
```
