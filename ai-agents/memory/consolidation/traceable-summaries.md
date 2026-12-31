---
x-canabo-id: 01MB65BA20GA37V3742SM8N2DP
type: Concept
title: "記憶の統合処理は元の証拠を残し、要約の誤りを修正できるようにする"
generated:
  at: "2026-12-31T13:38:38Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "AIエージェント"
  - "メモリ"
  - "メモリ統合"
  - "Dreaming"
  - "要約"
  - "出典管理"
  - "ai-agent"
  - "memory"
  - "consolidation"
  - "provenance"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

記憶のバックグラウンド統合は、複数のログを整理し継続的に使える知識にできる。しかし推測を事実として固定したり、元資料とのつながりを失ったりすると、誤記憶が永続化する。

## 前提・適用範囲

長期間の記録を対象に、要約・統合を非同期で行うエージェント。特定製品の非公開の内部処理を説明するものではない。

## 知見・回避策

統合処理には対象の元レコードID、版、時点、統合結果への参照を持たせる。モデルが推定した内容、利用者が明示した内容、ツールで確認した事実を区別する。矛盾時は新しい記憶を無条件に採用せず、適用時点と対象を確認する。上位知識へ昇格させる前に根拠に戻れることを確かめ、削除・訂正された元データから要約が復活しないようにする。評価では統合前後で重要な事実の保持、誤った記述の固定化、記録量・検索量の変化を測る。

## 根拠・観察条件

AnthropicのThe components of agent memory（2026-11-06）ではログと複数の記憶層の間で整理するdreamingを研究している。公式記事を2026-12-31 UTC確認。ここでの運用設計は未実装。

- https://www.anthropic.com/research/components-of-agent-memory
