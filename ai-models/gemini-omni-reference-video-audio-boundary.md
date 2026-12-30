---
x-canabo-id: 01MB23TJY5QKD75M5W61QMH6G0
type: Concept
title: "Gemini Omniの参照動画は音声参照として扱われない"
generated:
  at: "2026-12-29T23:54:00Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Gemini"
  - "Gemini Omni"
  - "動画生成"
  - "音声"
  - "API"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

Gemini Developer APIのOmniによる音声付き動画生成と、入力した音声を参照して生成する機能は別である。

## 前提・適用範囲

Gemini Developer APIのOmni Flash向け公式動画生成資料の制約を対象とする。Vertex AI、他製品のUI、将来のモデル版に同じ制約が適用されるとは限らない。

## 知見・回避策

既存動画を参考に新規生成するときは、映像の参照と音声の仕様を明示的に分ける。公式資料では音声入力・音声参照のアップロードが未対応で、参照動画の音声は無視される。素材の音を保持する必要があれば、利用権のある元音源を別トラックとして管理し、生成映像との同期を編集工程で確認する。生成された音声は自然言語の指定に基づく新しい結果として検品し、元の声や台詞が引き継がれると期待しない。既存動画の途中に挿入する処理と末尾延長も区別する。

## 根拠・観察条件

公式OmniガイドのLimitationsおよび音声指定の説明。音声入力、参照動画の音声、生成音声は異なる取り扱いとされている。 2026-12-30（日本時間）に公式資料を確認。実環境・アカウントでの動作や再現は未検証。

出典:
- https://aistudio.google.com/docs/omni
