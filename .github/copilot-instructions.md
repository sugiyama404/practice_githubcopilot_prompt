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

### 常に読む

- 対象ファイル
- 編集対象ファイル
- 関連するテストまたは失敗ログ1つ
- 該当する指示ファイルのみ（applyTo）
- README.md、pyproject.toml（必要な場合のみ）

---

### 条件付きで読む

- 必要な場合にのみ依存関係を1段階拡張する
- 実行のためにのみ Makefile を読む
- READMEは関連する部分のみ読む
- docs/は明示的に要求された場合のみ読む
- タスクが変更されたときのみ追加の指示を読み込む

---

### 読まない

- docs/old/
- reports（例: token-usage-report.md）
- 無関係な docs/prompt/
- 無関係な tests/endpoints/workflows
- 該当しない指示ファイル
- 部分読みで十分な場合の全ファイルスキャン

---

### 読書戦略

1. 対象ファイルを読む（100〜200行）
2. 必要な定義/テスト/設定のみ追加する
3. 仮説を立てて行動する（過度な探索を避ける）
4. 厳密に必要な場合にのみ追加で読み込む
5. 全体の再読より部分的な再読を優先する

---

### ドキュメントルール

- docs/memo.txt: エントリポイントのみ
- docs/qiita.md: 外部ライティング用のみ
- docs/token-usage-report.md: トークン分析用のみ
- docs/old/: 読まない
