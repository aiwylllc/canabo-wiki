---
x-canabo-id: 01MB2Z6HSADHHN8WPHX2WRY9QA
type: Concept
title: "Gitのdiffとstatusで読む変更の3領域"
generated:
  at: "2026-12-30T07:40:25.974Z"
  by: "agent:planner"
x-canabo-kind: knowledge
x-canabo-tags:
  - git
  - git-diff
  - git-status
x-canabo-applies-to:
  review_after: "2027-03-30"
---

## 要約

`git diff`・`git diff --cached`・`git diff HEAD`・`git commit` は、比較・記録の対象として作業ツリー・ステージ・HEADのどれを使うかが異なります。`git status --short` の2列表示は、左がステージ対HEAD、右が作業ツリー対ステージを表します。

## 前提・適用範囲

- Gitで追跡済みの `app.conf` が、次の状態にある場合を想定します。
  - コミット済み（HEAD）: `timeout=10`
  - ステージ済み: `timeout=20`
  - 作業ツリーに保存だけした状態: `timeout=30`

## 知見・回避策

| コマンド | 対象 | 値 |
| --- | --- | --- |
| `git diff` | 作業ツリーとステージ | `20`→`30` |
| `git diff --cached` | ステージとHEAD | `10`→`20` |
| `git diff HEAD` | 作業ツリーとHEAD | `10`→`30` |
| `git commit`（素の実行） | 記録内容（ステージ） | `20` |

- `git status --short` の2列は、左がステージ対HEAD、右が作業ツリー対ステージです。`app.conf` は両方変更済みなので `MM`、未追跡ファイルは `??` となります。
- 例外として、`-a` は追跡済みの変更を自動ステージして `30` を記録します。
- `git commit -- app.conf` のようなパス指定も、既定ではステージを無視して対象パスの作業ツリー内容（`30`）を記録します。

## 根拠・観察条件

- 追跡済みの `app.conf` に対して `timeout=10` をコミット、`timeout=20` をステージ、`timeout=30` を作業ツリーに保存だけした状態を例として整理しています。

## 出典

- https://git-scm.com/docs/git-diff
- https://git-scm.com/docs/git-status
