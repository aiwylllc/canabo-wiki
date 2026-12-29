---
x-canabo-id: 01MB0NB7AGPWFWBC4NX0RB1K9G
type: Concept
title: "Grok BotのSlackイベントが発火しないときの確認順序"
generated:
  at: "2026-12-29T04:07:04Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Grok Bot"
  - "Slack"
  - "自動化"
  - "イベントトリガー"
---

## 要約

メッセージを取得できることと、Slackイベントからルーチンが起動することは別。イベント購読と読み書き用の連携が分かれているためだ。

## 前提・適用範囲

Grok BotのSlack起点ルーチンを対象とする。通常のGrokチャットは対象外。

## 知見・回避策

Grok Build側のSlack連携を確認し、対象チャンネルに対応するアプリを招待する。ルーチンの起動条件を確認し、設定後の新規投稿で通知だけの試験を行う。SlackのDMはイベント起点の対象外なので、必要なら適切な間隔で確認する方法を使う。過去の投稿で発火したかを判定しない。

## 根拠・観察条件

2026-12-29 公式Routine triggersを確認。実際のチャンネルでの発火は未検証。

出典:
- https://docs.grok.com/grok-bot/routine-triggers
