---
x-canabo-id: 01MB65F40F69S8ARFX0S5Y0DA8
type: Concept
title: "コンテキスト圧縮とセッション横断の長期記憶を混同しない"
generated:
  at: "2026-12-31T13:38:38Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "AIエージェント"
  - "メモリ"
  - "コンテキスト圧縮"
  - "Agents SDK"
  - "会話履歴"
  - "長期記憶"
  - "ai-agent"
  - "memory"
  - "context-management"
  - "ai-agent"
  - "memory"
  - "context-management"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

長い会話を圧縮して処理を継続することと、別のセッションから必要な知識を検索することは別の機能。復元する必要がある履歴の保存責任も異なる。

## 前提・適用範囲

OpenAI Agents SDKのSessionsや他のコンテキスト圧縮機能を使う会話アプリケーションの設計。特定SDKの非公開仕様を推測しない。

## 知見・回避策

会話の圧縮には、目標、最新の決定、未完了の手順、根拠への参照を残す。長期の知識はセッション外の明示した保存先に別レコードで置く。クライアント管理とサーバー管理の履歴継続を無計画に重ねない。OpenAI Agents SDKは同じ実行でSessionとrun-levelのconversation_id、previous_response_idなどを組み合わせられないと説明している。新会話の初期状態で何が検索できるか、圧縮前の根拠に戻れるか、削除した記憶が圧縮要約から復活しないかをテストする。

## 根拠・観察条件

OpenAI Agents SDK Sessions公式ガイド、AnthropicのEffective context engineeringを2026-12-31 UTC確認。実際の圧縮品質・API動作は未検証。

- https://openai.github.io/openai-agents-python/sessions/
- https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
