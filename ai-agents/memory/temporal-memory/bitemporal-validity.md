---
x-canabo-id: 01MB65BWAKYZN94JXT69BX6EJ9
type: Concept
title: "事実が成立した時点と記憶に記録した時点を分ける"
generated:
  at: "2026-12-31T13:38:38Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "AIエージェント"
  - "メモリ"
  - "時間付き記憶"
  - "Zep"
  - "Graphiti"
  - "知識更新"
  - "ai-agent"
  - "memory"
  - "bitemporal"
  - "ai-agent"
  - "memory"
  - "bitemporal"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

古い記憶の再利用では、いつ保存したかと、いつ実際にその事実が成立していたかを区別する。これにより当時の状況に関する質問と、最新の状況に関する質問を分けて回答できる。

## 前提・適用範囲

時刻付きの事実や関係を保存するエージェント。Zep v4の事実エッジを具体例とする。

## 知見・回避策

たとえば架空の業務データで、A担当者が4月1日から部署Bに異動したことを4月10日に記録した場合、成立時刻は前者、記録時刻は後者とする。Zepの事実には作成、成立、無効化対象、実際に無効と記録した時点の区別がある。検索では対象日を指定し、古い事実を最新の事実として提示しない。その時刻が原文に明示されたのかモデルによる推定なのかも残す。日付が不明なら勝手に補完せず、未知のまま扱う。記憶の無効化は個人情報の削除とは異なる。

## 根拠・観察条件

Zep v4 FactsおよびSearching the Graphを2026-12-31 UTCに確認。データは架空例で実環境の推定精度は未検証。

- https://help.getzep.com/v4/facts
- https://help.getzep.com/v4/searching-the-graph
