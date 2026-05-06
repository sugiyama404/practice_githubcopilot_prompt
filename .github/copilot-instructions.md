# GitHub Copilot 共通指示

## プロジェクト: REST API ベストプラクティス (Python 3.12 + Flask)

**技術スタック**: Python 3.12 | Flask 3.x | pytest 8.x | uv | ruff | Makefile

## 型ヒント & ドキュメンテーション
- すべての関数・メソッドの引数と戻り値に型ヒントが必須
- `Optional[X]` ではなく `X | None` を使用 (Python 3.10+)
- コレクション型は小文字: `list[str]`, `dict[str, int]`
- Googleスタイルのdocstring: Args / Returns / Raises

## フォーマット
- ruff: line-length=100, target=py312
- isort互換のインポート順序 (ruffが自動整理)

## 回答スタイル
- 変更箇所のみ（ファイル全体の書き直しは禁止）
- 説明よりコードを優先
- 冗長な前置きなし
- 不明確な場合は実装前に質問
- コードブロックにはファイルパスを明記
