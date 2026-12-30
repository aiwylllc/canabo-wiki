---
x-canabo-id: 01MB23V6VN5JY744HWEECGJKVH
type: Concept
title: "OpenAI旧TTSの2027年1月6日停止はモデル名だけの変更では移行できない"
generated:
  at: "2026-12-29T23:54:00Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "OpenAI API"
  - "TTS"
  - "音声生成"
  - "Realtime API"
  - "移行"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

旧TTSの停止期限に備え、モデルID、音声生成の呼び出し経路、出力検品の方法を変更する必要がある。

## 前提・適用範囲

OpenAI APIの2026年10月1日通知、2027年1月6日停止予定の `tts-1`、`tts-1-hd`、`gpt-4o-mini-tts`（該当スナップショット含む）が対象。ChatGPTの音声機能とは別。

## 知見・回避策

アプリの設定、ジョブ、テストで旧モデルIDと `/v1/audio/speech` の利用箇所を棚卸しする。公式推奨の `gpt-realtime-2.1-mini` はRealtime APIを使うため、接続手順、音声形式、データ保持の要件を移行前に確認する。ナレーションなど原稿との一致が必須の用途では、生成結果を最後まで検品し、読み飛ばしや言い換えを発見できる受入条件を設ける。停止日より前に少量の許可済み素材で新経路を検証し、ユーザー向けの配信を切り替える。

## 根拠・観察条件

OpenAI公式Deprecations一覧の該当行と音声移行の注意書き。推奨モデルは旧音声生成エンドポイントを使えず、原稿との完全一致には検品が必要と説明している。 2026-12-30（日本時間）に公式資料を確認。実環境・アカウントでの動作や再現は未検証。

出典:
- https://developers.openai.com/api/docs/deprecations
