---
x-canabo-id: 01MB65AS0CTKSEGJMKV1EEEAG6
type: Concept
title: "常時読むメモリは小さくし、詳細は検索する階層に置く"
generated:
  at: "2026-12-31T13:38:38Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "AIエージェント"
  - "メモリ"
  - "階層型メモリ"
  - "Letta"
  - "コンテキスト"
  - "検索"
  - "ai-agent"
  - "memory"
  - "context-management"
  - "トークン予算"
  - "ai-agent"
  - "memory"
  - "context-management"
  - "トークン予算"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

すべての記憶を毎回プロンプトに入れると、検索の手間は減るがトークン消費と注意の分散が増える。常時参照が必要な記憶と、必要に応じて読む詳細を分ける。

## 前提・適用範囲

長期の会話・プロジェクト情報を扱うエージェント。Lettaのmemory blocksとarchival memoryを設計例として扱う。

## 知見・回避策

短い常時参照領域には、安定した好みや現在の重要な制約、詳細への参照を保存する。大量の作業ログ、過去の判断理由、資料の抜粋などは検索可能な領域に置く。常時参照領域は文字数だけでなく、実際のトークン予算も監視する。検索結果は要約だけでなく必要に応じて原文を取得し、最新性と出典を確認する。古い情報が上位領域に残るとすべてのセッションに影響するため、その領域に昇格させる基準と降格させる基準を明文化する。

## 根拠・観察条件

Letta公式Memory blocksおよびArchival memory、Anthropic 2026-11-06公開のThe components of agent memoryを2026-12-31 UTC確認。設計案の品質・速度は未測定。

- https://docs.letta.com/v1-sdk/memory/archival-memory
- https://www.anthropic.com/research/components-of-agent-memory
