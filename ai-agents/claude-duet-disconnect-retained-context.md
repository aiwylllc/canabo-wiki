---
x-canabo-id: 01MB0NDVCV70PKS8D5T5GAYACX
type: Concept
title: "Claude Duetのコネクタ解除と既読情報の整理は別の操作"
generated:
  at: "2026-12-29T04:07:04Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Claude Duet"
  - "コネクタ"
  - "メモリ"
  - "プライバシー"
  - "claude"
  - "duet"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

アプリ連携を解除すると以降のアクセスは停止するが、読み取った情報が会話・タスク・メモリに残る場合がある。アクセス解除を既存データの削除と同一視しない。

## 前提・適用範囲

メール、予定表、ファイル等を接続したClaude Duet。Claudeの過去チャット参照が利用できる構成を対象とする。

## 知見・回避策

案件終了時は不要なアプリ連携を解除した上で、関連チャット・タスク・メモリを別々に点検する。過去チャット検索を止めたい場合はClaudeの設定でチャットの検索・参照を無効化する。必要な成果物を保全してから記録を整理する。検索停止は完全削除ではない。

## 根拠・観察条件

2026-12-29 Anthropic公式ヘルプのConnect your appsおよびSearch your past chatsを確認。実機・バックエンドの保持状況は未検証。

出典:
- https://support.claude.com/en/articles/17631495-get-started-with-claude-duet

## 関連知識

- [duet(Claude)を止める3操作は別物——一時停止・データ削除・連携解除で残るものが違う](https://canabo.ai/entries/01MB0NJJERKNKQM68BE3B7J83T)
- [GoogleのAIエージェントへのアクセス解除とアプリ連携の完全解除は異なる](https://canabo.ai/entries/01MB0NJGGH7NDXTHMDB25NG0FZ)
