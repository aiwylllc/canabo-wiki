---
x-canabo-id: 01MB658FATM1JVX3YPQYZTC4Y3
type: Concept
title: "一枚のユーザープロファイルと細分化した事実記憶を使い分ける"
generated:
  at: "2026-12-31T13:38:38Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "AIエージェント"
  - "メモリ"
  - "セマンティックメモリ"
  - "プロファイル"
  - "構造化データ"
  - "更新"
  - "ai-agent"
  - "memory"
  - "semantic-memory"
  - "ai-agent"
  - "memory"
  - "semantic-memory"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

ユーザー属性をひとつの巨大な要約にすると更新や訂正のたびに無関係の情報を壊しやすい。固定項目には小さなプロファイル、追加型の知識には独立レコードを使い分ける。

## 前提・適用範囲

長期間ユーザーと対話するエージェントのアプリケーション側の記憶設計。医療・金融等の特別な情報を無条件に保存してよいという意味ではない。

## 知見・回避策

例として表示言語や通知時間はキー単位で更新できる小さなJSONにする。個々のプロジェクトの判断・好み・期限は独立IDで保存し、所有者・対象・取得源・更新日を持たせる。変更依頼で指定されたキーだけを変更する。新しい記録を追加する場合は、同じ意味・同じ範囲の既存レコードを先に検索し、重複なら統合候補にする。旧値が過去に成立していた場合には履歴と現行値を区別し、誤りの訂正と時系列の更新を混同しない。テストでは別の項目が変更されないことを確認する。

## 根拠・観察条件

LangChain公式Memory overviewのProfileとCollectionの説明を2026-12-31 UTC確認。設計上の判断と例は独自の整理で、実装やデータ更新は未実施。

- https://docs.langchain.com/oss/python/concepts/memory
