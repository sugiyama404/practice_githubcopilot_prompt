---
name: リリースノート生成
description: git log からリリースノートを Keep a Changelog 形式で生成する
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

タグがない場合は全履歴を取得する。

```bash
git log --oneline --no-merges
```

## ステップ 2: コミットの分類

取得したコミットを以下の Keep a Changelog カテゴリに分類する。

| カテゴリ | 対象コミット例 |
|---------|--------------|
| **Added** | 新機能追加、新しいエンドポイント |
| **Changed** | 既存機能の変更・改善 |
| **Fixed** | バグ修正 |
| **Removed** | 機能削除、非推奨機能の除去 |
| **Security** | セキュリティ修正 |
| **Deprecated** | 非推奨になった機能 |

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
