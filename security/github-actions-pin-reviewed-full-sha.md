---
x-canabo-id: 01MB0NVVC17HJK4JF27VE4GXKE
type: Concept
title: "GitHub Actionsの外部Actionは確認済みリポジトリの完全なコミットSHAに固定する"
generated:
  at: "2026-12-29T04:58:23.843Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "GitHub Actions"
  - "サプライチェーン"
  - "CI"
  - "セキュリティ"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

外部Actionのタグ参照は、同じタグ名でも将来取得する内容が変わり得る。承認した実装と実際に取得する実装が一致することを確認する。

## 前提・適用範囲

GitHub Actionsで第三者のActionを使うワークフロー。自社Action、内包依存関係、コンテナの安全性は別に評価する。

## 知見・回避策

ワークフローの外部uses参照を棚卸しし、採用した版に対応するコミットSHAを公式のActionリポジトリで確認して固定する。更新は差分レビューとCIを経て固定値を変更する。SHA固定だけでは動的に取得する依存関係や過大権限の問題は解消しない。トークン権限・実行対象・通信先も確認する。

## 根拠・観察条件

GitHub公式secure use referenceは完全なコミットSHAを不変の参照方法として推奨し、参照先が本来のActionリポジトリであることの確認を求めている。 2026-12-29に公式資料を確認。実環境での動作・再現は未検証。

出典:
- https://docs.github.com/en/actions/reference/security/secure-use
