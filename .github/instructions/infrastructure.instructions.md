---
applyTo: .github/workflows/**,terraform/**,Makefile
description: "Use when: GitHub Actions、Terraform、Makefile を読む・編集するとき。CI、キャッシュ、ジョブ設計、infra 命名、ターゲット設計を扱うタスク。"
---

# インフラ・CI 規約

## 呼ばれる条件

- 対象が `.github/workflows/**`、`terraform/**`、`Makefile` のとき
- CI、キャッシュ、ジョブ依存、Terraform 命名、Makefile ターゲットを変えるとき

## GitHub Actions: uv キャッシュ

全 uv ベースのワークフローで使用：

```yaml
- name: uv キャッシュ設定
  uses: actions/cache@v4
  with:
    path: ~/.cache/uv
    key: ${{ runner.os }}-uv-${{ hashFiles('**/uv.lock') }}
    restore-keys: |
      ${{ runner.os }}-uv-

- name: uv インストール
  run: curl -LsSf https://astral.sh/uv/install.sh | sh

- name: 依存関係インストール
  run: uv sync --frozen
```

## Terraform 命名

- リソース: `<project>_<env>_<type>` (例: `copilot_prod_ec2`)
- 変数: snake_case (例: `vpc_cidr_block`)
- 出力: `output_<resource>_<attr>` (例: `output_rds_endpoint`)
- タグ: 必ず `Project`, `Environment`, `ManagedBy` を含める

```hcl
resource "aws_s3_bucket" "copilot_prod_artifacts" {
  bucket = "copilot-prod-artifacts"
  tags = {
    Project     = "copilot-best-practices"
    Environment = "prod"
    ManagedBy   = "terraform"
  }
}
```

## Makefile ターゲット

- 命名: ケバブケース (例: `test-cov`, `build-image`)
- すべてのターゲットを `.PHONY` にリスト
- 各ターゲットにコメントで説明
- `:` の後に依存関係を指定

```makefile
.PHONY: install lint test
# 依存関係をインストール
install:
	uv sync --frozen
```
