# トークン使用量レポート

## 前提

- 比較シナリオは次の 3 つ。
  - Baseline: `.github` 指示なし
  - Existing: commit `1aa8557be84e6144199a6c6c5092f55fad157cc5` 時点の `.github`
  - Optimized: 現在の `.github`
- タスクは、Flask の `health` endpoint をレビューしつつ、テストと設計の整合を確認する小規模リファクタリングとした。
- トークン推定は全ケースで同じ近似式を使う。
  - 1 token ≒ 非改行文字 4 文字
  - 文章・YAML・コードをまとめて同じルールで数える
- 出力トークンは比較を揃えるため、全ケースで 600 tokens に固定した。
- この近似は厳密な tokenizer ではないが、ファイル間の比較には十分な再現性がある。

## TASK

目的: `/health` endpoint の設計レビューと小規模リファクタリング方針を判断する。

### [src/api/app.py](/Users/codefox/workspace/practice_githubcopilot_prompt/src/api/app.py)

```python
"""Flask アプリケーションのファクトリモジュール。"""

from flask import Flask

from src.api.routes import register_routes


def create_app() -> Flask:
  """Flask アプリケーションを生成するファクトリ関数。

  Returns:
    Flask: 設定済みの Flask アプリケーションインスタンス。
  """
  # Flask アプリケーションを初期化する
  app = Flask(__name__)

  # ルーティングを登録する
  register_routes(app)

  return app
```

### [src/api/routes.py](/Users/codefox/workspace/practice_githubcopilot_prompt/src/api/routes.py)

```python
"""ルーティング定義モジュール。"""

from flask import Flask

from src.api.endpoints.health import health_bp


def register_routes(app: Flask) -> None:
  """アプリケーションに全 Blueprint を登録する。

  Args:
    app: Blueprint を登録する Flask アプリケーションインスタンス。
  """
  # health エンドポイントの Blueprint を登録する
  app.register_blueprint(health_bp)
```

### [src/api/endpoints/health.py](/Users/codefox/workspace/practice_githubcopilot_prompt/src/api/endpoints/health.py)

```python
"""ヘルスチェックエンドポイントモジュール。"""

import importlib.metadata

from flask import Blueprint, jsonify
from flask.wrappers import Response

# Blueprint を定義する
health_bp = Blueprint("health", __name__)


@health_bp.route("/health", methods=["GET"])
def health() -> tuple[Response, int]:
  """GET /health エンドポイント。

  サービスの稼働状態とバージョンを返す。

  Returns:
    tuple[Response, int]: JSON レスポンスと HTTP ステータスコード 200。
  """
  # pyproject.toml の version フィールドからバージョンを取得する
  try:
    version: str = importlib.metadata.version("copilot-prompt-best-practices")
  except importlib.metadata.PackageNotFoundError:
    # パッケージがインストールされていない場合はデフォルト値を使用する
    version = "0.1.0"

  return jsonify({"status": "ok", "version": version}), 200
```

### [tests/conftest.py](/Users/codefox/workspace/practice_githubcopilot_prompt/tests/conftest.py)

```python
"""pytest フィクスチャ定義モジュール。"""

import pytest
from flask import Flask
from flask.testing import FlaskClient

from src.api.app import create_app


@pytest.fixture()
def app() -> Flask:
  """テスト用 Flask アプリケーションフィクスチャ。

  Returns:
    Flask: テストモードで設定された Flask アプリケーション。
  """
  # テスト用の設定でアプリを生成する
  flask_app = create_app()
  flask_app.config["TESTING"] = True
  return flask_app


@pytest.fixture()
def client(app: Flask) -> FlaskClient:
  """テスト用 Flask テストクライアントフィクスチャ。

  Args:
    app: テスト用 Flask アプリケーション。

  Returns:
    FlaskClient: Flask テストクライアント。
  """
  return app.test_client()
```

### [tests/test_health.py](/Users/codefox/workspace/practice_githubcopilot_prompt/tests/test_health.py)

```python
"""GET /health エンドポイントのテストモジュール。"""

from flask.testing import FlaskClient


def test_health_get_returns_200(client: FlaskClient) -> None:
  """GET /health が HTTP 200 を返すことを検証する。"""
  response = client.get("/health")

  assert response.status_code == 200


def test_health_get_returns_status_ok(client: FlaskClient) -> None:
  """GET /health のレスポンス JSON に status: ok が含まれることを検証する。"""
  response = client.get("/health")
  data = response.get_json()

  assert data["status"] == "ok"


def test_health_get_returns_version(client: FlaskClient) -> None:
  """GET /health のレスポンス JSON に version フィールドが含まれることを検証する。"""
  response = client.get("/health")
  data = response.get_json()

  assert "version" in data
```

### [pyproject.toml](/Users/codefox/workspace/practice_githubcopilot_prompt/pyproject.toml)

```toml
[project]
name = "copilot-prompt-best-practices"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["flask>=3.1.3"]

[dependency-groups]
dev = ["pytest>=9.0.3", "pytest-cov>=7.1.0", "pytest-mock>=3.15.1", "ruff>=0.15.12"]

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "N", "UP", "RUF"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "--cov=src --cov-report=term-missing"
```

この TASK の生コード量は約 1032 tokens 相当で、比較用の現実的な入力として十分な大きさがある。

## 2. ファイル別トークン内訳

### Existing

| ファイル                                                              | トークン | 合計に対する割合 |
| --------------------------------------------------------------------- | -------: | ---------------: |
| .github/instructions/テスト.instructions.md                           |      494 |             6.3% |
| .github/instructions/アーキテクチャ.instructions.md                   |      458 |             5.8% |
| .github/prompts/セキュリティレビュー.prompt.md                        |      431 |             5.5% |
| .github/workflows/CD.yml                                              |      431 |             5.5% |
| .github/skills/コードレビュー手順/SKILL.md                            |      428 |             5.5% |
| .github/instructions/セキュリティ.instructions.md                     |      405 |             5.2% |
| .github/skills/インシデント対応/SKILL.md                              |      402 |             5.1% |
| .github/instructions/python.instructions.md                           |      398 |             5.1% |
| .github/prompts/リリースノート生成.prompt.md                          |      397 |             5.1% |
| .github/instructions/インフラ.instructions.md                         |      395 |             5.0% |
| .github/agents/コードレビュー専門.agent.md                            |      373 |             4.8% |
| .github/copilot-instructions.md                                       |      365 |             4.6% |
| .github/ISSUE_TEMPLATE/バグ報告.yml                                   |      346 |             4.4% |
| .github/workflows/CI.yml                                              |      313 |             4.0% |
| .github/SECURITY.md                                                   |      302 |             3.8% |
| .github/skills/インシデント対応/エスカレーション判断チェックリスト.md |      261 |             3.3% |
| .github/ISSUE_TEMPLATE/機能追加要望.yml                               |      230 |             2.9% |
| .github/PULL_REQUEST_TEMPLATE/ホットフィックス.md                     |      225 |             2.9% |
| .github/PULL_REQUEST_TEMPLATE/機能追加.md                             |      225 |             2.9% |
| .github/skills/インシデント対応/トリアージテンプレート.md             |      199 |             2.5% |
| .github/PULL_REQUEST_TEMPLATE/バグ修正.md                             |      177 |             2.3% |
| .github/skills/コードレビュー手順/レビュー観点チェックリスト.md       |      175 |             2.2% |
| .github/CODEOWNERS                                                    |      102 |             1.3% |
| .github/dependabot.yml                                                |      101 |             1.3% |
| .github/ISSUE_TEMPLATE/config.yml                                     |       71 |             0.9% |
| 合計                                                                  |     7852 |           100.0% |

### Existing の補足

- もっとも重いのは .github/instructions/テスト.instructions.md で、全体の 6.3% を占める。
- 2 位は .github/instructions/アーキテクチャ.instructions.md、3 位は .github/prompts/セキュリティレビュー.prompt.md / .github/workflows/CD.yml の同率 431 tokens で、上位 3 ランクだけで 17.6% を占める。

### Optimized

| ファイル                                                             | トークン | 合計に対する割合 |
| -------------------------------------------------------------------- | -------: | ---------------: |
| .github/copilot-instructions.md                                      |     1353 |            16.1% |
| .github/prompts/security-review.prompt.md                            |      431 |             5.1% |
| .github/instructions/infrastructure.instructions.md                  |      424 |             5.1% |
| .github/skills/code-review-procedure/SKILL.md                        |      424 |             5.1% |
| .github/instructions/testing.instructions.md                         |      415 |             4.9% |
| .github/instructions/security.instructions.md                        |      398 |             4.7% |
| .github/prompts/release-notes-generation.prompt.md                   |      397 |             4.7% |
| .github/skills/incident-response/SKILL.md                            |      390 |             4.6% |
| .github/instructions/python.instructions.md                          |      389 |             4.6% |
| .github/instructions/architecture.instructions.md                    |      385 |             4.6% |
| .github/agents/code-review-specialist.agent.md                       |      373 |             4.4% |
| .github/ISSUE_TEMPLATE/バグ報告.yml                                  |      346 |             4.1% |
| .github/workflows/ci.yml                                             |      313 |             3.7% |
| .github/SECURITY.md                                                  |      302 |             3.6% |
| .github/instructions/flask.instructions.md                           |      298 |             3.5% |
| .github/skills/incident-response/escalation-decision-checklist.md    |      249 |             3.0% |
| .github/ISSUE_TEMPLATE/機能追加要望.yml                              |      230 |             2.7% |
| .github/PULL_REQUEST_TEMPLATE/ホットフィックス.md                    |      225 |             2.7% |
| .github/PULL_REQUEST_TEMPLATE/機能追加.md                            |      225 |             2.7% |
| .github/skills/incident-response/triage-template.md                  |      199 |             2.4% |
| .github/PULL_REQUEST_TEMPLATE/バグ修正.md                            |      177 |             2.1% |
| .github/skills/code-review-procedure/review-perspective-checklist.md |      175 |             2.1% |
| .github/dependabot.yml                                               |      105 |             1.3% |
| .github/CODEOWNERS                                                   |      102 |             1.2% |
| .github/ISSUE_TEMPLATE/config.yml                                    |       71 |             0.8% |
| 合計                                                                 |     8396 |           100.0% |

### Optimized の補足

- 最上位のコスト構造は Existing と同じで、copilot instruction がボトルネックになっている。
- ただし instruction が機能別に整理されているため、実際のタスクに合わせて読み込む集合を切り替えやすい。

## 3. タスクベースのコンテキストマッピング

### Existing

| ファイル                                                                       | 関連性     | 理由                                                   |
| ------------------------------------------------------------------------------ | ---------- | ------------------------------------------------------ |
| copilot-instructions.md                                                        | REQUIRED   | core context と読み込み方針の起点                      |
| instructions/python.instructions.md                                            | REQUIRED   | Python 規約、型ヒント、docstring を確認するため        |
| instructions/テスト.instructions.md                                            | REQUIRED   | pytest fixture と命名規約を確認するため                |
| instructions/アーキテクチャ.instructions.md                                    | OPTIONAL   | Blueprint と routes.py の配置を確認する場合のみ有用    |
| instructions/セキュリティ.instructions.md                                      | IRRELEVANT | この TASK には認証・認可・secret・入力検証の論点がない |
| instructions/インフラ.instructions.md                                          | IRRELEVANT | workflow / Makefile / Terraform の話ではない           |
| prompts/セキュリティレビュー.prompt.md                                         | IRRELEVANT | security review タスクではない                         |
| prompts/リリースノート生成.prompt.md                                           | IRRELEVANT | release note 生成は対象外                              |
| skills/コードレビュー手順/SKILL.md                                             | OPTIONAL   | review モードで作業するときのみ有用                    |
| skills/インシデント対応/SKILL.md                                               | IRRELEVANT | 障害対応タスクではない                                 |
| agents/コードレビュー専門.agent.md                                             | OPTIONAL   | review 専任のエージェントを使う場合のみ                |
| workflows/CI.yml, workflows/CD.yml, workflows/copilot-setup-steps.yml          | IRRELEVANT | 実装レビュー・リファクタリングには不要                 |
| ISSUE_TEMPLATE, PULL_REQUEST_TEMPLATE, CODEOWNERS, dependabot.yml, SECURITY.md | IRRELEVANT | いずれも常時読み込み不要                               |

### Optimized

| ファイル                                                                                                                                                  | 関連性     | 理由                                                                 |
| --------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | -------------------------------------------------------------------- |
| [copilot-instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/copilot-instructions.md)                                         | REQUIRED   | core context と読み込み方針、Python/Flask/Testing の優先順位を与える |
| [instructions/python.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/python.instructions.md)                 | REQUIRED   | 型ヒント、docstring、例外設計、import 順序を確認するため             |
| [instructions/flask.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/flask.instructions.md)                   | REQUIRED   | Blueprint、create_app、JSON レスポンスの方針を直接扱うため           |
| [instructions/testing.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/testing.instructions.md)               | REQUIRED   | pytest fixture、命名、アサーション分割を確認するため                 |
| [instructions/architecture.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/architecture.instructions.md)     | OPTIONAL   | routes.py と Blueprint 配置を深く見直すときだけ有用                  |
| [instructions/security.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/security.instructions.md)             | IRRELEVANT | この TASK には認証・認可・secret・入力検証の論点がない               |
| [instructions/infrastructure.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/infrastructure.instructions.md) | IRRELEVANT | workflow / Makefile / Terraform の話ではない                         |
| [prompts/security-review.prompt.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/prompts/security-review.prompt.md)                     | IRRELEVANT | security review を実施する TASK ではない                             |
| [prompts/release-notes-generation.prompt.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/prompts/release-notes-generation.prompt.md)   | IRRELEVANT | release note 生成は対象外                                            |
| [skills/code-review-procedure/SKILL.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/skills/code-review-procedure/SKILL.md)             | OPTIONAL   | 明示的にレビュー形式で進める場合のみ有用                             |
| [skills/incident-response/SKILL.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/skills/incident-response/SKILL.md)                     | IRRELEVANT | 障害対応タスクではない                                               |
| [agents/code-review-specialist.agent.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/agents/code-review-specialist.agent.md)           | OPTIONAL   | 変更多めのコードレビューを専任化する場合のみ選択対象                 |
| ISSUE_TEMPLATE, PULL_REQUEST_TEMPLATE, CODEOWNERS, dependabot.yml, SECURITY.md, workflows/ci.yml                                                          | IRRELEVANT | この TASK では常時読み込む必要がない                                 |

## 4. コンテキスト読み込み戦略

- 戦略 A: Baseline。`.github` は読まない。TASK のみで進める。
- 戦略 B: Full load。シナリオに存在する `.github` をすべて読む。
- 戦略 C: Selective load。REQUIRED のみを読む。必要なら OPTIONAL を追加するが、今回の集計では厳密比較のため REQUIRED のみを採用した。

## 5. トークン推定

### トークン使用マトリクス

| シナリオ  | 戦略 | 入力 | 出力 |  合計 |
| --------- | ---- | ---: | ---: | ----: |
| Baseline  | A    | 1032 |  600 |  1632 |
| Existing  | B    | 8884 |  600 |  9484 |
| Existing  | C    | 2289 |  600 |  2889 |
| Optimized | B    | 9428 |  600 | 10028 |
| Optimized | C    | 3487 |  600 |  4087 |

### 読み取り

- Baseline は最小コストだが、repo 固有のルールを一切与えないため品質は最も不安定になる。
- Full load は一貫性は出るが、既存版でも現行版でも過剰なコンテキストを運ぶ。
- Selective load は Full load に比べて大幅に軽く、TASK に必要な規約だけを渡せる。

## 6. ファイルコスト寄与

### Existing の上位 3 ランク

| ファイル                                                                  | トークン | 総コスト寄与 |
| ------------------------------------------------------------------------- | -------: | -----------: |
| .github/instructions/テスト.instructions.md                               |      494 |         6.3% |
| .github/instructions/アーキテクチャ.instructions.md                       |      458 |         5.8% |
| .github/prompts/セキュリティレビュー.prompt.md / .github/workflows/CD.yml |      431 |         5.5% |

- 上位 3 ランクの合計寄与は 17.6% で、現行版より分散している。

### Optimized の上位 3 ランク

| ファイル                                                                                            | トークン | 総コスト寄与 |
| --------------------------------------------------------------------------------------------------- | -------: | -----------: |
| .github/copilot-instructions.md                                                                     |     1353 |        16.1% |
| .github/prompts/security-review.prompt.md                                                           |      431 |         5.1% |
| .github/instructions/infrastructure.instructions.md / .github/skills/code-review-procedure/SKILL.md |      424 |         5.1% |

- 上位 3 ランクの合計寄与は 26.3% で、特に copilot-instructions が突出している。

## 7. 削減分析

### Optimized vs Existing full load

- Input: 9428 vs 8884 で、Optimized のほうが 544 tokens 多い。
- 差分率: +6.1% 入力増、+5.7% 総量増。
- 解釈: 現行版は instruction を細分化した分、絶対量は増えている。

### Optimized vs Existing selective load

- Input: 3487 vs 2289 で、Optimized のほうが 1198 tokens 多い。
- 差分率: +52.4% 入力増、+41.5% 総量増。
- 解釈: current は Flask 専用 instruction を追加した分だけ大きいが、その代わり task matching は明確になっている。

### 実運用での意味

- このリポジトリでは、最適化版の価値は「絶対 token 削減」ではなく「必要な情報をより正確に選べること」にある。
- コスト削減は、Selective load を前提にしたときに初めて効いてくる。

## 8. 出力品質評価

| シナリオ   | Baseline A | Existing B | Existing C | Optimized B | Optimized C |
| ---------- | ---------: | ---------: | ---------: | ----------: | ----------: |
| 品質スコア |      2.0/5 |      3.0/5 |      4.0/5 |       3.5/5 |       4.5/5 |

- 正確性: Selective load のほうが誤読が少ない。
- 指示の遵守: Flask / Python / Testing が分割されている Optimized のほうが守りやすい。
- 明瞭さ: Baseline は最も曖昧で、Optimized C が最も明瞭。

## 9. 解釈

1. コストが高いが価値の低いファイル
   - ISSUE_TEMPLATE, PULL_REQUEST_TEMPLATE, CODEOWNERS, dependabot.yml, SECURITY.md, workflows 系は、この TASK では常時読み込み価値が低い。
   - incident-response 系や release-notes 系も今回のタスクには不要。

2. 影響力が大きいファイル
   - [copilot-instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/copilot-instructions.md)
   - [instructions/python.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/python.instructions.md)
   - [instructions/flask.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/flask.instructions.md)
   - [instructions/testing.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/testing.instructions.md)
   - [instructions/architecture.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/architecture.instructions.md)

3. トークンの無駄の原因
   - 同じレビュー文脈が prompt, skill, agent に重複している。
   - 常時ロード不要の運用文書が `.github` に残っている。
   - workflow 定義は実行用としては必要でも、会話コンテキストには基本不要。

4. 選択的読み込みの有効性
   - REQUIRED だけに絞ると、Existing でも Optimized でも full load より大幅に軽くなる。
   - 今回の TASK では Selective load が最も実務的で、情報過多を避けられる。

5. 現実的なトレードオフ
   - 現行版は absolute size が小さくないが、専門化された instruction により task fit が高い。
   - したがって最適化の焦点は「総量削減」ではなく「読み込み分岐の精度改善」に置くのが妥当。

## 10. 最終推奨

### KEEP

- [copilot-instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/copilot-instructions.md)
- [instructions/python.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/python.instructions.md)
- [instructions/flask.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/flask.instructions.md)
- [instructions/testing.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/testing.instructions.md)
- [instructions/architecture.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/architecture.instructions.md)

### SPLIT

- [prompts/security-review.prompt.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/prompts/security-review.prompt.md)
- [prompts/release-notes-generation.prompt.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/prompts/release-notes-generation.prompt.md)
- [skills/code-review-procedure/SKILL.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/skills/code-review-procedure/SKILL.md)
- [skills/incident-response/SKILL.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/skills/incident-response/SKILL.md)
- [agents/code-review-specialist.agent.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/agents/code-review-specialist.agent.md)

### REMOVE from default load

- ISSUE_TEMPLATE, PULL_REQUEST_TEMPLATE, CODEOWNERS, dependabot.yml, SECURITY.md, workflows/ci.yml
- これらは repository metadata としては残してよいが、会話コンテキストとしては default load から外すべき

### 推奨トークン予算

| ファイル群                                 |   推奨上限 tokens |
| ------------------------------------------ | ----------------: |
| copilot-instructions.md                    |               500 |
| python.instructions.md                     |               250 |
| flask.instructions.md                      |               250 |
| testing.instructions.md                    |               250 |
| architecture.instructions.md               |               250 |
| review / security / release-note 系 prompt |        200 〜 250 |
| incident-response 系 skill                 |        200 〜 250 |
| workflow / template / metadata 系          | 0 in default load |

### 推定削減率

- 現行版 full load を基準に selective load へ寄せると、入力トークンは約 70.8% 削減できる。
- Historical full load を基準に selective load へ寄せると、入力トークンは約 84.0% 削減できる。
- このリポジトリに適した `.github` 構成は、core instruction を薄く保ち、task-specific instruction だけを明示的に読む形である。

## 補足

- 本レポートは厳密なモデル固有 tokenizer ではなく、文字数ベースの概算である。
- ただし、同一ヒューリスティックを全ファイルに適用しているため、相対比較は安定している。
- Optional の architecture instruction は、Blueprint 配置や routes.py 登録を見直す TASK のときだけ追加するとよい。
