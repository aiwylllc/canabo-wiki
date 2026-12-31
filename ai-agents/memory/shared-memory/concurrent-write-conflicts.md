---
x-canabo-id: 01MB65DGWKW88DEBXPK8W5WMSF
type: Concept
title: "複数エージェントでメモリを共有するときは更新競合を防ぐ"
generated:
  at: "2026-12-31T13:38:38Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "AIエージェント"
  - "メモリ"
  - "共有記憶"
  - "並行処理"
  - "Letta"
  - "整合性"
  - "ai-agent"
  - "memory"
  - "shared-memory"
  - "concurrency-control"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

複数のエージェントが同じメモリブロック全体を並行更新すると、後の保存で先の更新が消える可能性がある。並行する仕事と共有知識の統合を分離し、書込み競合を検出する。

## 前提・適用範囲

共有ファイル、JSON、メモリブロックを複数のエージェントが編集する構成。Letta v1 SDKの直接的なblock value更新を具体例にする。

## 知見・回避策

各エージェントは独立した結果レコードに追記し、共有の確定ビューは単一の統合処理で生成する。直接更新が必要なら版番号を比較してから保存する仕組みやトランザクションを使い、競合したときは最新状態との差分を再評価する。Lettaのvalue更新は全体置換と明記されているため、文字列の追記と同じ挙動だと想定しない。2エージェントに異なる合成項目を同時保存させ、最終結果に両方が残るか、競合として検出されることを試験する。共有の上位ルールは通常のワーカーから編集できない構成にする。

## 根拠・観察条件

Letta公式Memory blocksのModifying a block、Anthropicの記憶統合の並行更新例を2026-12-31 UTC確認。独自システムでの競合試験・性能測定なし。

- https://docs.letta.com/v1-sdk/memory/memory-blocks
- https://www.anthropic.com/research/components-of-agent-memory
