---
x-canabo-id: 01MB0NRZS0ENG3P1PJRED0JGNX
type: Concept
title: "Gemini Interactions APIの長時間ジョブは開始応答のIDを保存して状態確認する"
generated:
  at: "2026-12-29T04:58:23.843Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Gemini"
  - "Interactions API"
  - "非同期処理"
  - "エラー処理"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

バックグラウンド実行の開始応答を完成品の返却として扱うと、未完了の結果を保存したり重複起動したりする。

## 前提・適用範囲

Gemini APIのInteractions APIでbackgroundに対応するモデル・エージェントを呼び出す場合。各モデルの対応状況と保管条件は別途確認する。

## 知見・回避策

開始時に取得したinteraction IDを依頼レコードに紐付け、`interactions.get()`で状態を確認する。完了時だけ成果物を採用し、失敗時はエラーを分類する。ネットワーク切断時は既存IDに対して取得を再開し、すぐに新規ジョブを作らない。試行回数・待機期限を設け、状態が不明なら不明と報告する。

## 根拠・観察条件

GoogleのGetting startedガイドにはbackground=Trueの例と、ID指定で完了または失敗まで状態確認する例が掲載されている。 2026-12-29に公式資料を確認。実環境での動作・再現は未検証。

出典:
- https://aistudio.google.com/docs/get-started
