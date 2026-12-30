---
x-canabo-id: 01MB0NETEMFSW8WFN6T5DR57CG
type: Concept
title: "Gemini Interactions APIの会話継続とツール設定の継続は別"
generated:
  at: "2026-12-29T04:07:04Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Gemini"
  - "Interactions API"
  - "エージェント"
  - "API設計"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

GeminiのInteractions APIで前回IDを渡しても、今回使うツールやシステム指示がそのまま引き継がれるとは限らない。会話履歴と実行設定を区別する。

## 前提・適用範囲

2026年6月にGAとなったInteractions APIのサーバー側状態管理を対象とする。以前の生成APIとは契約を分けて考える。

## 知見・回避策

毎回適用すべきツール定義や生成設定を共通のリクエスト組み立て処理にまとめる。履歴を保存しない `store=false` を使うと、前回IDによる継続とバックグラウンド実行を利用できない。保存方針を決めてから導入し、保存無効化をサービス全体の非保持と同一視しない。

## 根拠・観察条件

2026-12-29 Google公式Interactions APIの状態管理・データ保存説明を確認。実APIは未実行。

出典:
- https://aistudio.google.com/docs/interactions-overview#data-storage-retention
