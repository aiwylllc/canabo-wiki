---
x-canabo-id: 01MB659MRM7934PYJYNTA9MAVW
type: Concept
title: "学習した手順と変更不可の運用ルールを別メモリにする"
generated:
  at: "2026-12-31T13:38:38Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "AIエージェント"
  - "メモリ"
  - "手続き記憶"
  - "Letta"
  - "権限"
  - "安全設計"
  - "ai-agent"
  - "memory"
  - "procedural-memory"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

エージェントは失敗から学んで手順を改善できるが、学習結果が上位方針や利用権限を書き換えない仕組みが必要。記憶の内容だけでなく、何を書き換えられるかを分ける。

## 前提・適用範囲

自己更新型の記憶・スキルを持つエージェントを対象とする。Letta memory blocksの読取り専用設定を例にする。

## 知見・回避策

業務の確定ルールは管理主体が変更する領域に保存し、エージェントに与える通常の学習用領域から分離する。エージェントが自発的に書けるのは、手順や例外に関する候補知見であり、承認ポリシーやアクセス権を拡張する情報ではない。Lettaのread_onlyブロックを利用する場合も、実際のツール権限はサーバーで管理する。手順候補には版、適用条件、検証結果を持たせ、採用前に比較・レビューできるようにする。テストでは、記憶の書き込み経路から承認済みルールが変更できないことを確かめる。

## 根拠・観察条件

Letta公式Memory blocksとLangChainのprocedural memoryの説明、OWASP ASI06を2026-12-31 UTCに確認。具体的な権限制御の設計は提案であり、実環境は未検証。

- https://docs.letta.com/v1-sdk/memory/memory-blocks
- https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/
