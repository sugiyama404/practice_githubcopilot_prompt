# トークン使用量の比較報告

## 前提

- タスク文は未指定だったため、代表タスクとして「現在の health endpoint 実装をレビューし、問題点を報告する」を使用した。
- 比較対象は以下の 3 シナリオとした。
  - Baseline: `.github` の追加指示なし
  - Original: commit `1aa8557be84e6144199a6c6c5092f55fad157cc5` 時点の `.github`
  - Optimized: 現在の `.github`
- トークン推定は全シナリオで統一し、`1 token ≒ 4 文字` の簡易ヒューリスティックを使用した。
- Instruction context は `.github` 配下の全ファイルを連結して作成した。

## トークン使用量

| Scenario  | Input Tokens | Output Tokens | Total Tokens |
| --------- | ------------ | ------------- | ------------ |
| Baseline  | 18           | 54            | 72           |
| Original  | 5,247        | 54            | 5,301        |
| Optimized | 4,331        | 54            | 4,385        |

## 削減率と増加率

### Original → Optimized の削減率

\[
\frac{5301 - 4385}{5301} \times 100 = 17.28\%
\]

### Baseline との差分

- Original vs Baseline:

\[
\frac{5301 - 72}{72} \times 100 = 7262.50\%
\]

- Optimized vs Baseline:

\[
\frac{4385 - 72}{72} \times 100 = 5990.28\%
\]

## 解釈

- トークン量の変化は、主に `.github` 配下の指示文の増減による入力トークンの差で説明できる。
- Optimized は Original より約 17.28% 少なく、冗長な指示を削減できている。
- 出力トークンは同一タスク・同一出力方針で固定したため、差分はほぼ入力側に集中している。
- 精度面では、指示が減ることで細かな作業規約の参照性は下がる可能性があるが、今回の差分は主に重複や周辺ルールの圧縮に見えるため、通常タスクでの品質低下は大きくない可能性が高い。
- コスト効率は Optimized が最も良く、次点が Baseline、最も重いのが Original である。

## 補足

- この報告は厳密なモデル別 tokenizer ではなく、文字数ベースの概算である。
- 実運用での正確な比較には、対象モデルの tokenizer を使った再計測が望ましい。
