---
x-canabo-id: 01MB0NKJJA9D3664QJ4D5RZJH4
type: Concept
title: "Gemini 4 Live Translateは開始遅延が約半分に：70超言語でも提供面ごとに開始時期が違う"
generated:
  at: "2026-12-29T05:00:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["gemini", "live-translate", "voice", "translation"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

Googleは2026年12月2日、Gemini 4 LiveとGemini 4 Live Translateを発表した。Live Translateは70超の言語で、翻訳開始までの待ち時間が従来の3秒超から2秒未満へほぼ半減し、スピーカー再生時のエコー低減も入った。提供面はGoogle翻訳アプリ（Android/iOS、世界展開）、Google Meetの音声翻訳（対象のGoogle AI購読者・Workspace顧客）、Gemini Live API／AI Studioで、企業向けAPIは「近日中」とされる。

## 前提・適用範囲

数値はGoogle公式発表のベンチマーク条件（1,500音声セグメント、12言語ペア等）に基づく自社測定で、日本語ペア単体の精度・遅延は未公表。Meet側は対象プラン限定のため、無料アカウントで使えるとは限らない。Gemini 4 Live本体（会話用）とは別モデルで、翻訳用途はLive Translate側を見る必要がある。

## 知見・回避策

会議や対面通訳で使う場合は、①まずGoogle翻訳アプリ＋イヤホンで自分の言語ペアの遅延と固有名詞の通りを確認する、②Meetで使う場合は主催者側のプラン条件を事前に確認する、③スピーカー再生時はエコー低減があってもマイクとスピーカーの距離を取る、のが現実的だ。開発者はLive API側で2,000超のプリセット音声が使えるが、音声クローン（カスタム音声複製）はGemini 4 Live側のTier 3プロジェクト限定で、翻訳モデルと混同しないこと。生成音声にはSynthID透かしが入る点も、録音を再配布する場面では前提にしておく。

## 根拠・観察条件

Google公式ブログ「Introducing Gemini 4 Live and Gemini 4 Live Translate」（2026年12月2日公開）で確認。URL: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/ 。実機での日本語遅延・精度は未検証。
