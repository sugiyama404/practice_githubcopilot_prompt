# copilot-prompt-best-practices

[![CI](https://github.com/sugiyama404/practice_githubcopilot_prompt/actions/workflows/CI.yml/badge.svg)](https://github.com/sugiyama404/practice_githubcopilot_prompt/actions/workflows/CI.yml)
[![Python](https://img.shields.io/badge/python-3.12-blue)](https://www.python.org/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

## 概要

本リポジトリは GitHub Copilot のプロンプト設計ベストプラクティスを示すサンプルリポジトリです。Python 3.12 / Flask を用いた REST API の実装を通じて、Copilot の効果的な活用方法（セッション分割・コスト最適化・カスタム指示）を実践します。GitHub Copilot の従量課金移行への対応として、Input/Output tokens を最小化するプロンプト設計のベストプラクティスを示しています。

## ディレクトリ構造

```
/
├── src/
│   └── api/
│       ├── app.py              # Flask ファクトリ関数
│       ├── routes.py           # Blueprint 登録
│       └── endpoints/
│           └── health.py       # GET /health エンドポイント
├── tests/
│   ├── conftest.py             # pytest フィクスチャ
│   └── test_health.py          # health エンドポイントテスト
├── .github/
│   ├── copilot-instructions.md # 全セッション共通 Copilot 指示
│   ├── instructions/           # ファイルパターン別 Copilot 指示
│   ├── agents/                 # カスタムエージェント定義
│   ├── prompts/                # 再利用可能プロンプト
│   ├── skills/                 # Agent Skills
│   ├── workflows/              # GitHub Actions ワークフロー
│   ├── ISSUE_TEMPLATE/         # Issue テンプレート
│   ├── PULL_REQUEST_TEMPLATE/  # PR テンプレート
│   ├── CODEOWNERS              # コードオーナー設定
│   ├── dependabot.yml          # Dependabot 設定
│   └── SECURITY.md             # セキュリティポリシー
├── pyproject.toml              # プロジェクト設定（uv + ruff）
├── Makefile                    # タスクランナー
└── .python-version             # Python 3.12
```

## セットアップ

```bash
# 1. リポジトリをクローン
git clone https://github.com/sugiyama404/practice_githubcopilot_prompt.git
cd practice_githubcopilot_prompt

# 2. 依存関係をインストール
uv sync

# 3. 動作確認
make test
```

## 主なコマンド（Makefile ターゲット一覧）

| コマンド | 説明 |
|---------|------|
| `make install` | 依存関係をインストールする |
| `make lint` | リント・フォーマットチェックを実行する |
| `make format` | コードを自動フォーマットする |
| `make test` | テストを実行する |
| `make test-cov` | カバレッジレポート付きでテストを実行する |
| `make clean` | 一時ファイルを削除する |

## .github ディレクトリの解説

| ファイル・ディレクトリ | 目的 |
|---------------------|------|
| `copilot-instructions.md` | 全セッション共通の Copilot 指示（コーディング規約・回答スタイル） |
| `instructions/` | ファイルパターンに応じて自動適用される Copilot 指示（Python・テスト・セキュリティ等） |
| `agents/` | 特定のタスクに特化したカスタムエージェント定義 |
| `prompts/` | セキュリティレビュー・リリースノート生成等の再利用可能プロンプト |
| `skills/` | インシデント対応・コードレビュー等の Agent Skills |
| `workflows/` | CI（リント+テスト）・CD（デプロイ）・Copilot セットアップ |
| `ISSUE_TEMPLATE/` | バグ報告・機能追加要望の構造化テンプレート |
| `PULL_REQUEST_TEMPLATE/` | 機能追加・バグ修正・ホットフィックスの PR テンプレート |

詳細は[こちらの記事](https://example.com/article)をご覧ください。

## PR テンプレートの使い方

プルリクエスト作成時に URL パラメータでテンプレートを指定できます。

| テンプレート | URL パラメータ |
|------------|--------------|
| 機能追加 | `?template=機能追加.md` |
| バグ修正 | `?template=バグ修正.md` |
| ホットフィックス | `?template=ホットフィックス.md` |

```
https://github.com/sugiyama404/practice_githubcopilot_prompt/compare/main...your-branch?template=機能追加.md
```

## コントリビューション

コントリビューションガイドラインは [CONTRIBUTING.md](CONTRIBUTING.md) をご覧ください。