# GitHub Copilot 従量課金時代を生き抜く：プロンプト設計と .github 構成の実践ガイド

**対象読者**：GitHub Copilot を日常的に使っているエンジニア・MLOps 担当者
**想定スタック**：Python / Flask / pytest / Makefile / uv / ruff

---

## はじめに

2026 年 6 月 1 日、GitHub Copilot の課金体系が大きく変わります。これまでの「Premium Requests（回数課金）」から、トークン消費量ベースの **「GitHub AI Credits」** 制へ移行します。

DevelopersIO の記事（小林翔馬氏）が詳しくまとめているように、変更の背景には「エージェント型利用の急増による GitHub 側コスト負担の限界」があります。

> 現在では、簡単なチャットでの質問と数時間に及ぶ自動コーディングセッションで、ユーザーに同じ料金が発生する場合があります。GitHub は、こうした利用に伴う推論コストの上昇の大部分を吸収してきましたが、現在のプレミアムリクエストモデルはもはや持続可能ではありません。
> — GitHub 公式ブログより

この変更は、**プロンプトの書き方が直接コストに跳ね返る時代の到来**を意味します。本記事では、課金の仕組みを理解した上で、`.github` ディレクトリによるリポジトリ設定とプロンプト設計の両面からコストを最適化する方法を解説します。

---

## 第 1 章：何が変わるのか、そして何がコストを生むのか

### 1-1. GitHub AI Credits の仕組み

新しい課金単位は **1 AI Credit = $0.01 USD**（約 1.5 円）です。

Copilot を使うたびに次の 3 種類のトークンが消費されます。

| トークン種別  | 内容                                                        | 特徴                   |
| ------------- | ----------------------------------------------------------- | ---------------------- |
| Input tokens  | モデルへ送る内容（質問・コードの文脈・instructions の内容） | 比較的安価             |
| Output tokens | モデルが生成する回答・コード                                | Input の **5 倍** 高価 |
| Cached tokens | 再利用されるコンテキスト                                    | 非常に安価             |

Claude Sonnet 4.6 の場合、100 万トークンあたりの単価は次の通りです。

| トークン種別 | 単価（100 万トークンあたり） |
| ------------ | ---------------------------- |
| Input        | $3.00                        |
| Output       | $15.00                       |
| Cached input | $0.30                        |

**Output が Input の 5 倍**というのが最大のポイントです。「長い回答を生成させる」操作がいかに高コストかがわかります。

### 1-2. プランごとの月次クレジット

| プラン             | 月額       | 月間 AI Credits      |
| ------------------ | ---------- | -------------------- |
| Copilot Pro        | $10        | 1,000 Credits        |
| Copilot Pro+       | $39        | 3,900 Credits        |
| Copilot Business   | $19 / user | 1,900 Credits / user |
| Copilot Enterprise | $39 / user | 3,900 Credits / user |

Business・Enterprise では、クレジットは **組織全体のプール**として共有されます。100 人の Business 組織なら 190,000 Credits の共有枠になります。

### 1-3. 何が Credits を消費し、何がしないのか

**消費する機能（要注意）**

- Copilot Chat（IDE・GitHub.com）
- Copilot CLI
- Copilot cloud agent（エージェントモード）
- コードレビュー支援

**消費しない機能（引き続き無制限）**

- インラインコード補完（Tab 補完）
- Next Edit Suggestions

つまり、**補完は無料のまま**です。コストが発生するのは主にチャット・エージェント系の操作です。

### 1-4. コストを抑えるための主な GitHub 設定変更

課金移行に際して、まず組織・個人設定から対処できることがあります。

#### モデルの選択

高機能モデルほど単価が高くなります。Claude Sonnet 4.6 より軽量なモデルを日常業務のチャットに割り当てることで、同じ操作でもコストを下げられます。IDEの設定やOrganizationのポリシーで、デフォルトモデルをコントロールしましょう。

#### エージェントモードの使用制限（Organization 管理者向け）

Organization の設定で Copilot の機能ごとに利用ポリシーを設定できます。エージェントモードを特定チームのみに限定することで、予期せぬ大量消費を防ぎます。

#### 予算の上限設定

Business・Enterprise では、管理者が「追加使用を許可するかしないか」を設定できます。「許可しない」に設定すれば、月次クレジットを使い切った後は自動的にブロックされ、追加課金が発生しません。

#### プレビュー請求書の確認（5 月中に実施推奨）

GitHub は 2026 年 5 月上旬から Billing Overview ページで予測コストを確認できる「プレビュー請求書」機能を提供しています。今の使い方がどれくらいのコストになるかを事前に把握しておきましょう。

---

こうした設定変更と並行して、**根本的なコスト削減策として有効なのがプロンプト設計の見直し**です。そして、プロンプトを組織・リポジトリ単位で管理する仕組みが `.github` ディレクトリです。次の章から詳しく解説します。

---

## 第 2 章：`.github` ディレクトリ完全ガイド

`.github` ディレクトリは、GitHub が特別に認識する設定ファイルの置き場所です。CI/CD ワークフローからコミュニティ健全性ファイル、そして GitHub Copilot のカスタマイズまで、リポジトリの振る舞いをここで一元管理できます。

本章では、MLOps プロジェクトを想定したディレクトリ構成を紹介します。

### 2-1. ディレクトリ全体像

```
.github/
├── CODEOWNERS
├── SECURITY.md
├── dependabot.yml
├── copilot-instructions.md          # Copilot 全セッション共通の指示
├── agents/                          # カスタムエージェント定義
│   └── code-review-specialist.agent.md
├── instructions/                    # パス・役割別の詳細指示
│   ├── architecture.instructions.md
│   ├── infrastructure.instructions.md
│   ├── python.instructions.md
│   ├── security.instructions.md
│   └── testing.instructions.md
├── prompts/                         # 再利用可能なスラッシュコマンド
│   ├── release-notes-generation.prompt.md
│   └── security-review.prompt.md
├── skills/                          # Agent Skills（必要時のみロード）
│   ├── code-review-procedure/
│   │   ├── SKILL.md
│   │   └── review-perspective-checklist.md
│   └── incident-response/
│       ├── SKILL.md
│       ├── escalation-decision-checklist.md
│       └── triage-template.md
├── workflows/                       # GitHub Actions
│   └── ci.yml
├── ISSUE_TEMPLATE/
│   ├── config.yml
│   ├── バグ報告.yml
│   └── 機能追加要望.yml
├── PULL_REQUEST_TEMPLATE/
│   ├── 機能追加.md
│   ├── バグ修正.md
│   └── ホットフィックス.md
```

### 2-2. Copilot カスタマイズファイル群

#### `copilot-instructions.md` — 全セッション共通の指示

リポジトリ内のすべての Copilot セッションに自動付与される「ベースライン指示」です。**常時適用されるため、ここに書く内容はできるだけ簡潔に**保つことがコスト管理の観点からも重要です。

```markdown
# GitHub Copilot 共通指示

## プロジェクト: REST API ベストプラクティス (Python 3.12 + Flask)

**技術スタック**: Python 3.12 | Flask 3.x | pytest 8.x | uv | ruff | Makefile

## 型ヒント & ドキュメンテーション

- すべての関数・メソッドの引数と戻り値に型ヒントが必須
- `Optional[X]` ではなく `X | None` を使用 (Python 3.10+)
- コレクション型は小文字: `list[str]`, `dict[str, int]`
- Googleスタイルのdocstring

## フォーマット

- ruff: line-length=100, target=py312
- isort互換のインポート順序 (ruffが自動整理)

## 回答スタイル

- 変更箇所のみ（ファイル全体の再出力は不要）
- 説明より実装コードを優先
- 冗長な前置きなし
- 不明確な場合は実装前に質問
- コードブロックにはファイルパスを明記
```

#### `instructions/` — パス別・役割別の詳細指示

`applyTo` フロントマターでパスを指定することで、特定ファイルを編集中のときだけ Copilot にロードさせられます。不要な指示が Input tokens に混入しないため、**コスト削減と精度向上を同時に達成**できます。

```markdown
---
applyTo: "tests/**/*.py"
---

# テストコード規約

- テスト関数名は `test_<対象>_<状況>_<期待結果>` の形式
- フィクスチャは conftest.py に集約する
- モックには `pytest-mock` を使用し、`unittest.mock` は使わない
- 1 テスト関数に assert は原則 1 つ
- カバレッジ目標: 80% 以上
```

#### `agents/` — カスタムエージェント定義

Copilot cloud agent 向けに特化したエージェントを定義します。`*.agent.md` という命名規則で配置します。

```markdown
---
name: コードレビュー専門
description: セキュリティとパフォーマンスに特化したコードレビューを行う
tools: ["read_file", "search_code"]
---

あなたはセキュリティとパフォーマンスに特化したレビュアーです。

レビュー観点：

1. SQLインジェクション・XSS などの脆弱性
2. 不必要な DB クエリ（N+1 問題）
3. シークレット・認証情報のハードコード

コードの修正は行わず、指摘のみを行います。
```

#### `prompts/` — 再利用可能なスラッシュコマンド

よく使う操作をテンプレート化して、チャットから `/プロンプト名` で呼び出せます。

````markdown
---
name: リリースノート生成
description: git log から リリースノートを Keep a Changelog 形式で生成する
---

# リリースノート生成手順

## ステップ 1: コミットログの取得

前回のタグから現在の HEAD までのコミットログを取得する。

```bash
# 直近のタグを取得する
git describe --tags --abbrev=0

# 前回タグから現在までのコミットログを取得する（マージコミットを除外）
git log <前回タグ>..HEAD --oneline --no-merges
```
````

タグがない場合は全履歴を取得する。

```bash
git log --oneline --no-merges
```

## ステップ 2: コミットの分類

取得したコミットを以下の Keep a Changelog カテゴリに分類する。

| カテゴリ       | 対象コミット例                   |
| -------------- | -------------------------------- |
| **Added**      | 新機能追加、新しいエンドポイント |
| **Changed**    | 既存機能の変更・改善             |
| **Fixed**      | バグ修正                         |
| **Removed**    | 機能削除、非推奨機能の除去       |
| **Security**   | セキュリティ修正                 |
| **Deprecated** | 非推奨になった機能               |

## ステップ 3: リリースノートの生成

以下の形式で出力する。

```markdown
## [バージョン] - YYYY-MM-DD

### Added

- 新機能の説明

### Changed

- 変更内容の説明

### Fixed

- 修正内容の説明

### Removed

- 削除内容の説明
```

## 注意事項

- マージコミット（`Merge pull request #xxx`）は除外する
- 破壊的変更には先頭に `⚠️ BREAKING CHANGE:` を付ける
- コミットメッセージが不明瞭な場合は分類を「Changed」とする

```

#### `skills/` — Agent Skills（on-demand ロード）

`instructions/` が常時適用されるのに対し、`skills/` はCopilotが「このタスクに関連する」と判断したときだけコンテキストにロードされます。詳細な手順書・スクリプト・テンプレートを同梱できるため、インシデント対応ランブックなど「めったに使わないが使うときは詳しい手順が必要なもの」に適しています。

```

.github/skills/incident-response/
├── SKILL.md # スキルの定義と指示
├── escalation-decision-checklist.md # エスカレーション判断チェックリスト
└── triage-template.md # インシデント記録テンプレート

````

```markdown
---
name: インシデント対応
description: 本番障害のトリアージと対応手順を支援する。「インシデント」「障害対応」「本番エラー」などのキーワードで使用する。
---

# インシデント対応スキル

## ステップ 1: 影響範囲の確認

[triage-template.md](./triage-template.md) を使って情報を収集する。

## ステップ 2: エスカレーション判断

[escalation-checklist.md](./escalation-checklist.md) に従う。
````

#### `.github/workflows/ci.yml` — CI ワークフロー

このリポジトリでは、現在 `.github/workflows/ci.yml` のみが定義されています。Copilot cloud agent 用の追加セットアップが必要な場合は、別途 `copilot-setup-steps.yml` を追加できますが、本リポジトリには現状含まれていません。

```yaml
# .github/workflows/ci.yml
name: CI
on:
  pull_request:
    branches: [main, develop]

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: uv のインストール
        run: curl -LsSf https://astral.sh/uv/install.sh | sh
      - name: 依存関係のインストール
        run: uv sync --frozen
      - name: Ruff チェック
        run: uv run ruff check .
      - name: Ruff フォーマット確認
        run: uv run ruff format --check .
      - name: テスト実行
        run: uv run pytest --cov=src --cov-report=xml
```

### 2-3. GitHub Actions ワークフロー

CI/CD の自動化はトークンではなく GitHub Actions minutes を消費するため、コスト構造が異なります。ただし Copilot cloud agent がワークフローを実行する際は両方を消費する点に注意が必要です。

```yaml
# .github/workflows/ci.yml
name: CI

on:
  pull_request:
    branches:
      - main
      - develop

permissions:
  contents: read

jobs:
  lint-and-test:
    runs-on: ubuntu-latest

    steps:
      - name: リポジトリのチェックアウト
        uses: actions/checkout@v6

      - name: Python 3.12 のセットアップ
        uses: actions/setup-python@v6
        with:
          python-version: "3.12"

      - name: uv キャッシュの設定
        uses: actions/cache@v5
        with:
          path: ~/.cache/uv
          key: ${{ runner.os }}-uv-${{ hashFiles('**/uv.lock') }}
          restore-keys: |
            ${{ runner.os }}-uv-

      - name: uv のインストール
        run: curl -LsSf https://astral.sh/uv/install.sh | sh

      - name: 依存関係のインストール
        run: uv sync --frozen

      - name: リントチェック（ruff check）
        run: uv run ruff check .

      - name: フォーマットチェック（ruff format）
        run: uv run ruff format --check .

      - name: テスト実行（pytest + カバレッジ）
        run: uv run pytest --cov=src --cov-report=xml

      - name: Codecov へカバレッジをアップロード
        uses: codecov/codecov-action@v6
        with:
          files: ./coverage.xml
          fail_ci_if_error: false
```

### 2-4. PR テンプレート（複数テンプレートの使い方）

`PULL_REQUEST_TEMPLATE/` ディレクトリに複数の `.md` ファイルを置くと、URL の `?template=` パラメータで切り替えられます。

```
# 機能追加 PR を作成するリンク
https://github.com/your-org/your-repo/compare/main...feature-branch?template=機能追加.md

# バグ修正 PR を作成するリンク
https://github.com/your-org/your-repo/compare/main...fix-branch?template=バグ修正.md
```

`CONTRIBUTING.md` やチームの Wiki にこれらのリンクを貼っておくと、テンプレート選択の手間を省けます。

**注意点**：GitLab と異なり、GitHub には PR 作成画面でテンプレートを選択する UI がありません。URL パラメータの活用がベストプラクティスです。

````markdown
<!-- .github/PULL_REQUEST_TEMPLATE/機能追加.md -->

## 概要

<!-- この PR で何を実装したか、1〜2 文で説明 -->

## 変更の理由

<!-- なぜこの変更が必要か -->

## 変更内容

- [ ] 実装
- [ ] テスト追加
- [ ] ドキュメント更新

## テスト方法

```sh
make test
```
````

## チェックリスト

- [ ] ruff チェックが通る（`make lint`）
- [ ] 新規テストのカバレッジ 80% 以上
- [ ] 破壊的変更がある場合はドキュメントを更新した

```

### 2-5. CODEOWNERS

コードの責任者を定義し、PR 時に自動でレビュアーを追加します。MLOps プロジェクトでは、モデル学習コードとインフラコードで担当者が分かれることが多いため特に有効です。

```

# .github/CODEOWNERS

# デフォルト：全変更に対して

-                   @your-org/backend-team

# ML モデル関連

/src/models/ @your-org/ml-team
/notebooks/ @your-org/ml-team

# インフラ・IaC

/terraform/ @your-org/infra-team
/.github/ @your-org/platform-team

# セキュリティ関連ファイル

/src/auth/ @your-org/security-team

````

### 2-6. dependabot.yml

依存パッケージの脆弱性対応を自動化します。Python（uv 経由の pip）と GitHub Actions の両方をカバーします。

```yaml
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
      day: "monday"
    labels:
      - "dependencies"
      - "python"

  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
    labels:
      - "dependencies"
      - "github-actions"
````

---

## 第 3 章：プロンプト設計のベストプラクティス

課金の仕組みを踏まえると、**Output tokens の削減が最も効果的**なコスト対策です。そして Output を減らすには、Copilot が「どこを変えればいいか」を最初から正確に理解できるプロンプトを書くことが重要です。

### 3-1. プロンプトの基本構造

効果的なプロンプトは次の 4 要素で構成されます。

```
[役割] あなたは〇〇の専門家です。
[制約] 〇〇は変更しないでください。
[タスク] 〇〇を〇〇してください。
[出力形式] 〇〇の形式で出力してください。変更箇所のみ示してください。
```

「変更箇所のみ示す」という制約が Output tokens の削減に直接効きます。

### 3-2. Bad vs Good プロンプト集

#### ケース 1：コードレビュー依頼

**Bad（高コスト）**

```
このコードをレビューして改善案を出してください。

[500行のコードを貼り付け]
```

問題点：

- 無関係なコードも Input に含まれる
- 「改善案」が曖昧で、Copilot が大量の Output を生成しやすい

**Good（低コスト）**

```
以下の関数のみレビューしてください。
観点：型安全性とエラーハンドリングの漏れ。
問題点があれば箇条書きで、なければ「問題なし」とだけ答えてください。

[対象の関数のみ貼り付け：20〜30行程度]
```

改善点：

- 対象を関数単位に絞る（Input 削減）
- レビュー観点を明示（Output の範囲を制限）
- 回答形式を制約（不要な説明の Output を排除）

#### ケース 2：テストコード生成

**Bad（高コスト）**

```
この関数のテストを書いて。
```

**Good（低コスト）**

```
以下の関数に対して pytest テストを 3 ケース書いてください。
- 正常系 1 ケース
- 境界値 1 ケース
- 異常系（ValueError）1 ケース

テンプレート：
def test_<名前>_<状況>_<期待結果>():
    # Arrange
    # Act
    # Assert

関数：
def calculate_discount(price: float, rate: float) -> float:
    ...
```

改善点：

- ケース数を明示（Output の上限を設定）
- テンプレートを与える（Copilot の裁量を減らし、Output を型にはめる）
- 対象コードを最小限に絞る

#### ケース 3：ドキュメント生成

**Bad（高コスト）**

```
この API の仕様書を書いて。
```

**Good（低コスト）**

```
以下のエンドポイントの OpenAPI 3.0 スキーマを書いてください。
description は 1 行以内。example は省略可。

POST /api/v1/predictions
- Input: {"feature_a": float, "feature_b": float}
- Output: {"prediction": float, "confidence": float}
- Error: 422 バリデーションエラー
```

### 3-3. instructions ファイルでプロンプトを「型」に固める

毎回プロンプトに制約を書くのは非効率です。`instructions/` ファイルに「回答スタイルのデフォルト」を定義しておくと、個別プロンプトを短くできます。

```markdown
---
applyTo: "**"
---

# 回答スタイル共通規約

## 必須ルール

- コードの変更は差分のみ示す。ファイル全体を再出力しない
- 説明文は変更箇所の直前にインラインコメントで入れる
- 「〜ですね」「〜しましょう」などの冗長な前置きは不要
- 確認が必要な場合は最初に質問し、推測で実装しない

## コード生成時

- 型ヒントを必ず付ける
- テストコードは生成しない（明示的に依頼された場合のみ）
```

このベースラインがあることで、個別のプロンプトは「タスクだけ」を書けば済みます。

### 3-4. コンテキストウィンドウを意識した会話設計

Copilot のチャットはセッション内の会話履歴が Input tokens として蓄積されます。**長いセッションを続けるほど Input コストが上がる**という性質があります。

**対策：タスク単位でセッションを分割する**

```
❌ 1つの長いセッション
  → Flask エンドポイント実装
  → テスト書いて
  → ドキュメントも書いて
  → CI ワークフローも追加して
  （会話が長くなるほど Input tokens が増加）

✅ タスク単位で新規セッション
  セッション1: Flask エンドポイント実装
  セッション2: テスト作成
  セッション3: ドキュメント生成
  （各セッションの Input を最小化）
```

### 3-5. モデル選択の使い分け

コストとパフォーマンスはトレードオフです。タスクの複雑さに応じてモデルを使い分けます。

| タスク                           | 推奨モデル                | 理由                             |
| -------------------------------- | ------------------------- | -------------------------------- |
| インラインコード補完             | （無料・無制限）          | コスト不要                       |
| 簡単なリファクタリング           | 軽量モデル（Haiku 等）    | 単純タスクに高性能モデルは不要   |
| 設計レビュー・アーキテクチャ相談 | 高性能モデル（Sonnet 等） | 複雑な推論が必要                 |
| Copilot cloud agent（自律実装）  | 高性能モデル              | ただし実行前に必ずスコープを限定 |

### 3-6. エージェントモードを使う際の注意点

Copilot cloud agent は 1 つのタスクで複数回モデルを呼び出し、ファイルを読み込みながら作業します。**1 セッションで数十 Credits を消費することもあります**。

エージェントを使う際は、スコープを厳密に定義したプロンプトを用意します。

```markdown
## タスク

src/api/endpoints/predictions.py に POST /predictions エンドポイントを追加する。

## スコープ（変更してよいファイル）

- src/api/endpoints/predictions.py（新規作成）
- src/api/routes.py（ルート登録の追記のみ）

## スコープ外（触らないこと）

- 既存のエンドポイントファイル
- テストファイル（別途作成する）
- データベース関連ファイル

## 完了条件

- ruff チェックが通る
- 既存テストが壊れない（make test が green）
- エンドポイントの型ヒントが完備している
```

「スコープ外」を明示することで、エージェントが不必要なファイルを読み込む Input tokens を削減できます。

### 3-7. copilot-instructions.md のコスト最適化

`copilot-instructions.md` の内容は全セッションの Input に含まれます。肥大化するとそれだけで毎回コストが増えます。

**指針**

- 全タスクに共通するルールのみ書く（長くても 200〜300 行が目安）
- パス固有のルールは `instructions/*.instructions.md` に移す
- 使われていない指示は削除する（定期的にメンテナンスする）
- 例示コードは最小限に（コードは tokens を多く消費する）

---

## まとめ

GitHub Copilot の従量課金移行は、プロンプト設計とリポジトリ設定の「質」が直接コストに反映される時代の到来です。

**コスト最適化の要点**

1. **Output を減らす**：回答形式を制約し、変更箇所のみを出力させる
2. **Input を絞る**：対象コードを最小化し、関係ないファイルをコンテキストから除外する
3. **instructions を使い分ける**：常時適用（`copilot-instructions.md`）と on-demand（`skills/`）を適切に分類する
4. **セッションを分割する**：長い会話は Input の蓄積コストになる
5. **モデルを使い分ける**：複雑なタスクにだけ高性能モデルを使う
6. **エージェントのスコープを定義する**：「触らないこと」を明示してファイル読み込みを最小化する

本記事で紹介したリポジトリ構成と、次節のプロンプトを使って実際に試してみてください。
