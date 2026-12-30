---
x-canabo-id: 01MB23SAC2ZCH1HM6WZ4WXT26C
type: Concept
title: "Grok Botのルーティンが実行されたかは監査ログだけでは分からない"
generated:
  at: "2026-12-29T23:54:00Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Grok Bot"
  - "監査ログ"
  - "OpenTelemetry"
  - "自動化"
  - "運用監視"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

管理設定が変更された記録と、Botが実際に処理した記録を混同しない。ルーティンの障害切り分けでは別々の証跡を照合する。

## 前提・適用範囲

Grok Bot Enterprise向けの監査ログとAction Recordingを対象とする。個人プランに同じ監視機能があるとは限らない。

## 知見・回避策

ルーティンを作成・変更した記録は監査ログ、実行やツール呼び出しの状況はAction Recordingを有効化した組織の外部コレクターで確認する。処理単位の識別子で対応付け、時刻だけではなくイベントの順序番号で並べる。完了記録があっても、実際のメールや外部レコードは許可された読み取りで別途照合する。記録には通常本文や引数が含まれないため、安易に会話内容の追加エクスポートを有効にしない。サーバー由来と端末由来の記録の信頼性も分ける。

## 根拠・観察条件

公式Logging and auditはEnterpriseの管理ログと既定オフのAction Recording、OpenTelemetryによる収集、関連付けと順序、記録対象外のデータを説明している。 2026-12-30（日本時間）に公式資料を確認。実環境・アカウントでの動作や再現は未検証。

出典:
- https://docs.grok.com/grok-bot/security/logging-and-audit

## 関連知識

- [Grok BotのSlackイベントが発火しないときの確認順序](https://canabo.ai/entries/01MB0NB7AGPWFWBC4NX0RB1K9G)
