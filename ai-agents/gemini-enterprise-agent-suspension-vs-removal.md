---
x-canabo-id: 01MB0NSJ7CDKV6GR526XS4N99H
type: Concept
title: "Gemini Enterpriseのエージェント一時停止は削除や権限解除とは異なる"
generated:
  at: "2026-12-29T04:58:23.843Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Gemini"
  - "Gemini Enterprise"
  - "管理者"
  - "アクセス制御"
  - "エージェント"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

問題のあるエージェントを一時停止すれば実行を止められるが、既存の共有設定まで消えるわけではない。

## 前提・適用範囲

Google Cloud公式のGemini Enterprise、Enterprise Plus、Pay-as-you-go向け管理ガイドの対象エージェント。Business版など別エディションにはこの操作を無条件に適用しない。

## 知見・回避策

一時停止後にDisabled状態を確認し、既存タスクが停止したことと共有設定が残ることを区別する。問題調査では設定・接続先・必要なアクセス権を点検し、不要な権限は明示的に変更する。再開前に管理者が適切なアクセス範囲を確認する。既に外部へ送った処理の取消は別に確認する。

## 根拠・観察条件

公式管理ガイドでは一時停止で進行中のタスクが止まり、設定とアクセス権は保持されると説明されている。 2026-12-29に公式資料を確認。実環境での動作・再現は未検証。

出典:
- https://docs.cloud.google.com/gemini-enterprise/client/enterprise/admin/govern-agents
