# GitHub Copilot の指示

## プロジェクト: REST API (Python 3.12 + Flask)

技術: Python 3.12 | Flask 3.x | pytest | ruff

---

## 型注釈とドキュメント

- すべての関数に型ヒントを必須とする
- `Optional` ではなく `X | None` を使用する
- 組み込みジェネリクスを使用する: `list[str]`, `dict[str, int]`
- Googleスタイルのドックストリング: Args / Returns / Raises

---

## フォーマット

- ruff: line-length=100, target=py312

---

## 応答スタイル

- 変更された部分のみを出力する（全文書き換えは行わない）
- 説明よりコードを優先する
- 前置きは書かない
- 不明点があれば確認する
- ファイルパスをコードブロックに含める

---

## コンテキスト読み込みルール

### Core

- `.github/copilot-instructions.md` を常にコアコンテキストとして読む
- 指示ファイルは必要なものだけを追加で読む

---

### Task

- 対象ファイルを最初に読む
- 関連テストを1件読む
- 失敗がある場合だけ失敗ログを1件読む
- 編集直前に編集対象ファイルを再確認する

---

### Auto-load

- `**/*.py` を読む・編集するときは `python.instructions.md`
- `src/api/*.py` と `src/api/**/*.py` を読む・編集するときは `flask.instructions.md`
- `tests/**/*.py` を読む・編集するときは `testing.instructions.md`
- `.github/workflows/**`、`terraform/**`、`Makefile` が対象のときは `infrastructure.instructions.md`
- テストコードでは `python.instructions.md` に加えて `testing.instructions.md` を重ねて読む
- Flask 実装では `python.instructions.md` に加えて `flask.instructions.md` を重ねて読む

---

### Conditional

- セキュリティ関連のキーワードや変更があるときだけ `security.instructions.md` を読む
- アーキテクチャ、責務分離、Blueprint 配置、依存性注入、モジュール分割に触れるときだけ `architecture.instructions.md` を読む
- 必要な場合にのみ依存関係を1段階拡張する
- README.md と pyproject.toml は必要な場合のみ読む
- 実行のためにのみ Makefile を読む
- docs/ は明示的に要求された場合のみ読む
- タスクが変わったときのみ追加の指示を読み込む

---

### Never

- 無関係な `.github/workflows/**`
- 無関係な `.github/ISSUE_TEMPLATE/**`
- 無関係な `.github/PULL_REQUEST_TEMPLATE/**`
- `docs/old/`
- `docs/token-usage-report.md`
- 無関係な `docs/prompt/`
- 該当しない指示ファイル
- 部分読みで十分な場合の全ファイルスキャン

---

### 読み込み戦略

1. `.github/copilot-instructions.md` を前提にする
2. 対象ファイルを読む（100〜200行）
3. 関連テストまたは失敗ログを1つだけ読む
4. 必要な定義/テスト/設定のみ追加する
5. 仮説を立てて行動する（過度な探索を避ける）
6. 厳密に必要な場合にのみ追加で読み込む
7. 全体の再読より部分的な再読を優先する

---

## .github/instructions のトリガー設計

| instruction                      | 種別        | 呼ばれる条件                                                                                                      |
| -------------------------------- | ----------- | ----------------------------------------------------------------------------------------------------------------- |
| `python.instructions.md`         | Auto-load   | 対象が `**/*.py` のとき                                                                                           |
| `flask.instructions.md`          | Auto-load   | 対象が `src/api/*.py` または `src/api/**/*.py` のとき                                                             |
| `testing.instructions.md`        | Auto-load   | 対象が `tests/**/*.py` のとき                                                                                     |
| `infrastructure.instructions.md` | Auto-load   | 対象が `.github/workflows/**`、`terraform/**`、`Makefile` のとき                                                  |
| `security.instructions.md`       | Conditional | セキュリティ、認証、認可、secret、token、password、JWT、CORS、SQL injection、入力検証、環境変数の扱いが論点のとき |
| `architecture.instructions.md`   | Conditional | 層分離、service/repository の責務、Blueprint 配置、`routes.py` 登録、依存性注入、モジュール分割が論点のとき       |

### 判断メモ

- `python.instructions.md` は汎用 Python 規約だけに絞り、`**/*.py` に広げる
- Flask 固有ルールは `flask.instructions.md` に分離し、`src/api/**` にだけ適用する
- テストでは `python.instructions.md` と `testing.instructions.md` を併用し、Flask ノイズを避けつつ Python 共通規約は維持する
- `workflows` は全面的に Never にはしない。対象が workflow/terraform/Makefile のタスクだけは `infrastructure.instructions.md` を自動適用し、それ以外では読まない
- `templates` は抽象名ではなく `.github/ISSUE_TEMPLATE/**` と `.github/PULL_REQUEST_TEMPLATE/**` を明示して誤読を防ぐ

---

### ドキュメントルール

- docs/memo.txt: エントリポイントのみ
- docs/qiita.md: 外部ライティング用のみ
- docs/token-usage-report.md: トークン分析用のみ
- docs/old/: 読まない
