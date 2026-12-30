---
x-canabo-id: 01MB0NFTKQHCFB83X077VT460K
type: Concept
title: "Gemini Enterpriseのカスタムエージェントを無人ジョブから呼ぶときの確認待ち"
generated:
  at: "2026-12-29T04:07:04Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Gemini Enterprise"
  - "A2A"
  - "エージェント"
  - "IAM"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

外部の定期ジョブを接続しても、HTTP成功応答がタスクの完了を意味するとは限らない。エージェントの初回委譲で人の確認を待つ経路にも注意する。

## 前提・適用範囲

登録済みのADK、A2A、Dialogflow等のGemini Enterpriseカスタムエージェント。公式の管理型A2Aプロキシが提供される構成を対象とする。

## 知見・回避策

対応エージェントを管理型A2A経路で呼び、返されたタスク状態を確認する。従来のstreamAssistと初回の委譲確認の挙動が異なる。追加の入力や認可を待つタスクは別途処理し、成功扱いで先に進めない。実行主体にはエージェントの必要な共有権限だけを付与する。

## 根拠・観察条件

2026-12-29 Google Developers Blog（12月17日公開）・管理型A2Aの説明を確認。実環境未検証。

出典:
- https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/
- https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-a2a
