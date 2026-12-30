---
x-canabo-id: 01MB0NGX0VMSAHH7CEPV1EPW6J
type: Concept
title: "Gemini TTSをSDK 3系に更新した後の404はAPIバージョンを確認する"
generated:
  at: "2026-12-29T04:07:04Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Gemini"
  - "音声生成"
  - "TTS"
  - "SDK"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

モデルIDが正しくても、SDK更新後にTTSがモデル未検出の404を返す場合がある。原因候補としてAPI版の既定値変更を確認する。

## 前提・適用範囲

公式TTSガイドではGoogle GenAI SDK 3.0.0以降のPython・JS/TS版は既定でv1、Gemini TTSはv1betaを必要とする。

## 知見・回避策

音声専用のクライアントでAPI版をv1betaに明示する。SDK更新時はモデル名、API版、SDK版を一緒に記録し、短い自作原稿で音声の取得と再生を確認する。モデル未検出の原因が版違いなら、モデル名を変えたり再試行するより設定の修正が有効。

## 根拠・観察条件

2026-12-29 Google公式TTSガイドのBefore you beginを確認。実SDK・音声生成未実施。

出典:
- https://aistudio.google.com/docs/speech-generation#before-you-begin
