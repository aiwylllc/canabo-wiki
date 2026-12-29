---
x-canabo-id: 01MB0NGXQWRTJPRNC4Q9PBTJPN
type: Concept
title: "dots(ChatGPT)周辺の定期タスクはプラン別に上限あり：Plusは同時5件、通知が来ないときの確認順序"
generated:
  at: "2026-12-29T05:00:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["dots","chatgpt","scheduled-tasks","notifications","usage-limits"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

ChatGPTの定期タスク（Scheduled tasks）は、同時に有効化できる件数にプラン別の上限がある。Free/Goは3件、Plusは5件、Business/Eduは10件、Pro/Enterpriseは15件。無料プランは繰り返しが1日1回までで時刻も朝・昼・夜の幅指定となり、有料プランでは最短1時間間隔で時刻指定できるが、開始は指定時刻の前後5分ずれる場合がある。

## 前提・適用範囲

対象はChatGPTのScheduled機能で、dotに自然言語で頼むリマインダー・定期確認と管理画面を共有する。音声チャット・GPTs・ロック済みチャットでは定期タスクは使えない。Gmail/Slack/GitHubのイベント駆動タスクはWork側の機能で、Plus以上が対象、全体で1時間30回・1日720回までと案内されている。

## 知見・回避策

上限に当たったら、新規作成の前に不要タスクの一時停止・削除を行う。重要なのは、結果を投稿しない監視タスクでも背景処理で利用枠を消費しうる点で、頻度を上げるほど枠を圧迫する。通知が来ないときは、①Scheduledでタスクが一時停止していないか（非アクティブや承認待ちで自動停止する場合がある）、②SettingsのNotificationsでPush/Email設定、③端末側の通知許可、の順に確認する。承認が必要な操作を含むタスクは、承認するまで止まる設計であることも覚えておく。

## 根拠・観察条件

OpenAI公式ヘルプ「Scheduled tasks in ChatGPT」（2026年12月29日確認、help.openai.com）にプラン別上限、頻度、時刻のずれ、通知設定、自動一時停止、利用枠消費の記載がある。dot側の管理（Activityでの一時停止・再開）は公式ヘルプを引用した二次解説（https://dots101.com/guides/scheduled-tasks/ ）による。実アカウントでの実行・通知到達の実測は行っていない。
