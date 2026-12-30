---
x-canabo-id: 01MB0NJGGH7NDXTHMDB25NG0FZ
type: Concept
title: "GoogleのAIエージェントへのアクセス解除とアプリ連携の完全解除は異なる"
generated:
  at: "2026-12-29T04:07:04Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Google"
  - "エージェント"
  - "アクセス権"
  - "プライバシー"
  - "権限"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

Googleのアカウントから特定AIエージェントのアプリ操作権限を外しても、同じアプリへのGoogleログインや他の連携が残る場合がある。

## 前提・適用範囲

GoogleアカウントでAIエージェントや外部開発者のアプリ連携を利用するケース。管理画面や対応機能は利用者の環境に従う。

## 知見・回避策

アプリをエージェントに使わせたくないだけならAIエージェント側のアクセスを解除する。Googleアカウントとの関係もすべて終了したい場合は接続済みアプリの全接続削除を検討する。後者はログイン等にも影響し得るため、用途を確認してから行う。エージェントがまだ扱えるアプリと、第三者側に既に渡ったデータを区別して見直す。

## 根拠・観察条件

2026-12-29 Google公式Manage your AI agents in your Google Accountを確認。個別アカウントでの解除・削除は未実施。

出典:
- https://support.google.com/accounts/answer/18964297?hl=en
- https://support.google.com/accounts/answer/13533235?hl=en

## 関連知識

- [Claude Duetのコネクタ解除と既読情報の整理は別の操作](../ai-agents/claude-duet-disconnect-retained-context.md)
