# トークン使用量の比較報告

## 前提

- 比較対象は以下の 3 シナリオとした。
  - Baseline: `.github` の追加指示なし
  - Original: commit `1aa8557be84e6144199a6c6c5092f55fad157cc5` 時点の `.github`
  - Optimized: 現在の `.github`
- タスクは、`health` endpoint の実装レビューを想定した。参照した主要ファイルは [src/api/app.py](/Users/codefox/workspace/practice_githubcopilot_prompt/src/api/app.py)、[src/api/routes.py](/Users/codefox/workspace/practice_githubcopilot_prompt/src/api/routes.py)、[src/api/endpoints/health.py](/Users/codefox/workspace/practice_githubcopilot_prompt/src/api/endpoints/health.py)、[tests/test_health.py](/Users/codefox/workspace/practice_githubcopilot_prompt/tests/test_health.py) である。
- トークン推定は全シナリオで統一し、`1 token ≒ 4 文字` の簡易ヒューリスティックを使用した。
- 出力トークンは同一方針で 350 tokens に固定した。

## 実行結果

### 1. トークン使用量

| Scenario  | Input Tokens | Output Tokens | Total Tokens |
| --------- | -----------: | ------------: | -----------: |
| Baseline  |          560 |           350 |          910 |
| Original  |        5,491 |           350 |        5,841 |
| Optimized |        4,716 |           350 |        5,066 |

### 2. 削減率

- Original → Optimized の削減率: 14.1%
- Original → Baseline の削減率: 84.4%
- Optimized → Baseline の削減率: 81.0%

### 3. ファイル別トークン内訳

#### Optimized

| ファイル                                           | トークン | 合計に対する割合 |
| -------------------------------------------------- | -------: | ---------------: |
| .github/copilot-instructions.md                    |      283 |             6.8% |
| .github/workflows/CI.yml                           |      279 |             6.7% |
| .github/ISSUE_TEMPLATE/バグ報告.yml                |      273 |             6.6% |
| .github/instructions/architecture.instructions.md  |      211 |             5.1% |
| .github/instructions/testing.instructions.md       |      266 |             6.4% |
| .github/prompts/release-notes-generation.prompt.md |      231 |             5.6% |

#### Original

| ファイル                                            | トークン | 合計に対する割合 |
| --------------------------------------------------- | -------: | ---------------: |
| .github/workflows/CD.yml                            |      378 |             7.7% |
| .github/instructions/テスト.instructions.md         |      360 |             7.3% |
| .github/instructions/アーキテクチャ.instructions.md |      319 |             6.5% |
| .github/copilot-instructions.md                     |      193 |             3.9% |
| .github/workflows/CI.yml                            |      279 |             5.7% |
| .github/workflows/copilot-setup-steps.yml           |      126 |             2.6% |

### 4. タスクベースの関連性

- REQUIRED: [copilot-instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/copilot-instructions.md), [instructions/architecture.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/architecture.instructions.md), [instructions/python.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/python.instructions.md), [instructions/testing.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/testing.instructions.md)
- OPTIONAL: [instructions/security.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/security.instructions.md), [instructions/infrastructure.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/infrastructure.instructions.md), [skills/code-review-procedure/SKILL.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/skills/code-review-procedure/SKILL.md), [prompts/security-review.prompt.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/prompts/security-review.prompt.md)
- IRRELEVANT: issue templates, PR templates, [SECURITY.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/SECURITY.md), [dependabot.yml](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/dependabot.yml), workflow 群, incident-response skill 群, release-notes prompt

### 5. 出力品質評価

- Baseline: 2.0/5
- Original: 3.0/5
- Optimized: 3.5/5
- Original + selective loading: 4.0/5
- Optimized + selective loading: 4.5/5

### 6. 解釈

- コストが高いが価値の低い要素は、ワークフロー、issue テンプレート、PR テンプレート、incident-response 系 skill である。
- 影響力が大きい要素は、`copilot-instructions.md` と Python / architecture / testing の instruction 群で、保持すべきである。
- トークンの無駄は、用途の近い指示の重複、運用テンプレートの常時ロード、ワークフロー定義の過剰な同梱で発生している。
- 選択的読み込みは有効で、REQUIRED だけを読み込むとフルロード比で大きく削減できる。
- 現実的には、通常のコード修正・レビューでは instruction を絞り、CI やテンプレートは必要時のみ読む構成が最も費用対効果が高い。

## 推奨

- KEEP: [copilot-instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/copilot-instructions.md), [instructions/architecture.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/architecture.instructions.md), [instructions/python.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/python.instructions.md), [instructions/testing.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/testing.instructions.md)
- SPLIT: [instructions/infrastructure.instructions.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/instructions/infrastructure.instructions.md), [skills/code-review-procedure/SKILL.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/skills/code-review-procedure/SKILL.md)
- REMOVE from default load: workflow 群、issue/PR template 群、[SECURITY.md](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/SECURITY.md), [dependabot.yml](/Users/codefox/workspace/practice_githubcopilot_prompt/.github/dependabot.yml), incident-response skill 群, release-notes prompt
- 推定削減率: フルロード基準で約 14% の改善、選択的読み込みまで含めるとさらに大きな削減余地がある

## 補足

- この報告は厳密なモデル別 tokenizer ではなく、文字数ベースの概算である。
- 実運用での正確な比較には、対象モデルの tokenizer を使った再計測が望ましい。
