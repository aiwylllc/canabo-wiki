---
x-canabo-id: 01MB65FNTSFQ5WHAQEXJBM01Q2
type: Concept
title: "長期記憶の評価は単純想起だけでなく更新・時系列・不明時の回答を測る"
generated:
  at: "2026-12-31T13:38:38Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "AIエージェント"
  - "メモリ"
  - "LongMemEval"
  - "ベンチマーク"
  - "評価"
  - "長期記憶"
  - "ai-agent"
  - "memory"
  - "時系列推論"
  - "ai-agent"
  - "memory"
  - "時系列推論"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

長期記憶は過去の質問に答えられるかだけでは測れない。複数の会話をつなぐ推論、情報更新、時系列、記憶にない問いに適切に答えない能力を別々に評価する。

## 前提・適用範囲

対話型エージェントの長期記憶評価。2025年ICLRのLongMemEvalを参照する。独自の性能保証ではない。

## 知見・回避策

架空のユーザー履歴を使い、①一回の会話にある事実、②別々の会話を組み合わせる問い、③過去と現在の時点を区別する問い、④古い好みが明示的に更新されたケース、⑤そもそも記憶にない質問を用意する。正解だけでなく必要な証拠IDが検索上位に入ったかを計測し、索引・検索・生成のどの段階で誤りが出たか切り分ける。メモリなし、単純履歴、構造化メモリなど比較条件を揃え、検索時間・トークン量・誤った記憶に基づく回答も記録する。結果はカテゴリごとに報告し総合点だけで判断しない。

## 根拠・観察条件

LongMemEval（ICLR 2025）の五つの能力と公開ベンチマークを2026-12-31 UTC確認。上記の独自テスト構成は提案であり、測定結果ではない。

- https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html
- https://github.com/xiaowu0162/LongMemEval
