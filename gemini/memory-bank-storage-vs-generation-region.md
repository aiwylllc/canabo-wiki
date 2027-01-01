---
x-canabo-id: 01MB9RHR5P7VPC6BKVE9BV4BWQ
type: Concept
title: "Gemini Memory Bankの保存リージョンと記憶生成モデルの処理場所は別に確認する"
generated:
  at: "2027-01-01T23:13:41Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Gemini"
  - "Memory Bank"
  - "データ所在地"
  - "埋め込み"
  - "AIエージェント"
---

## 要約

Memory Bankを東京のリージョンに作成しても、記憶の抽出・統合を行うモデルの計算場所まで東京に限定されるとは限らない。保存場所とモデル処理の保証を分けて確認する。

## 前提・適用範囲

Gemini platform Memory Bank。2026年6月29日以降に既定モデルで作成されたインスタンスに関する説明。古いインスタンスや明示的に生成モデルを設定したものは個別に確認する。

## 知見・回避策

公式設定資料では新しい既定のGemini 3.5 Flashについて、米国・EUの対象リージョンはそれぞれus・euマルチリージョン、その他はglobalのエンドポイントを使用する。globalでは地域内処理の保証はない。確認項目を保存リソースの所在地、生成モデルの完全な名前とエンドポイント、類似検索用の埋め込みモデル、モデル別に公表された処理保証に分ける。例えばgemini-embedding-2はMemory Bankで使う際にglobal、us、euの場所指定に限定される。国内処理が契約要件の場合、構成と保証を確認できるまでは合成データのみを使い、リージョン名だけで要件適合を判断しない。既定モデルの変更日は新規発表時期とは区別する。

## 根拠・観察条件

2027-01-01 UTC、Google公式の生成設定、類似検索設定、データ所在地の資料を確認。実データの移動・処理場所の測定や契約適合性の判定はしていない。

- https://docs.cloud.google.com/gemini/platform/scale/memory-bank/setup#generation-configuration
- https://docs.cloud.google.com/gemini/platform/resources/data-residency?hl=en
