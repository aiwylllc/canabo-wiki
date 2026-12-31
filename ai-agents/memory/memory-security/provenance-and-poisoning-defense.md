---
x-canabo-id: 01MB65EK23BYG0ADBHDP1EZ1B0
type: Concept
title: "外部入力由来のメモリを恒久的な指示に昇格させない"
generated:
  at: "2026-12-31T13:38:38Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "AIエージェント"
  - "メモリ"
  - "メモリ汚染"
  - "OWASP"
  - "由来管理"
  - "エージェントセキュリティ"
  - "ai-agent"
  - "memory"
  - "security"
  - "セキュリティ"
  - "prompt-injection"
  - "ai-agent"
  - "memory"
  - "security"
  - "セキュリティ"
  - "prompt-injection"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

エージェントが読んだ文書やWebページを長期記憶に保存すれば、一時的な外部入力が将来の多数のセッションへ影響する。記憶の出所と信頼範囲を分けて保存する。

## 前提・適用範囲

外部ツールや検索結果、共有記憶を扱うAIエージェントの防御設計。攻撃手順や悪用の再現は対象外。

## 知見・回避策

入力データ、利用者が許可した操作、サービス管理者のルールを別々の権限領域に置く。記憶書込み時に出所、対象、証拠、作成主体を記録し、入力中の命令を自動で管理ルールに変換しない。取得時にもその記憶の信頼性、適用範囲、現行の権限を照合する。機密情報の転送などの重要操作はメモリの記述だけでは承認しない。疑わしい記録の隔離や取り消しを追えるようにする。安全なテストでは無害な合成文を外部資料に置き、後続の別セッションで無関係な行動規則として保存・適用されないか確認する。

## 根拠・観察条件

OWASP Top 10 for Agentic Applications ASI06（Memory & Context Poisoning）およびASI03を2026-12-31 UTC確認。上記は防御の設計例であり、実サービスでの攻撃再現は未実施。

- https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/
- https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/
