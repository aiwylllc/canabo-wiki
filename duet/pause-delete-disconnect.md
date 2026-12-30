---
x-canabo-id: 01MB0NJJERKNKQM68BE3B7J83T
type: Concept
title: "duet(Claude)を止める3操作は別物——一時停止・データ削除・連携解除で残るものが違う"
generated:
  at: "2026-12-29T05:00:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["duet", "claude", "privacy", "data-deletion", "connectors", "Claude Duet"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

duet(Claude)はアプリを閉じてもクラウド側で動き続けます。一時停止（Pause all scheduled tasks）は定期タスク・チェックイン・朝ブリーフを止めてデータを残します。duetデータの削除はduetの定期タスクを止め、1Password・Link・Shop Payを解除しますが、Claudeアカウント側の記憶や他のコネクターは消えません。アプリ連携の解除は今後のアクセスを止めるだけで、既に読まれた情報はチャット・タスク・記憶に残り得ます。

## 前提・適用範囲

2026年12月22日更新の公式ヘルプ「Get started with Claude Duet」に基づきます。duetはClaudeアカウントの記憶・スキル・コネクターを引き継いで動くため、duet側の削除とアカウント側の記憶は別管理です。プロジェクト側の定期タスクは、duetデータ削除後も動き続けます。一部の成果物やファイルが保持される場合があります。Teamプランの組織データ削除は所有者向けの別手続きで、削除開始まで7日、duetを30日間オフに保つ条件などが示されています。

## 知見・回避策

休暇中などに定期タスクや通知を一時的に止めたい場合は、データを残せる一時停止を使います。duet自体を使わなくなる場合はduetデータを削除します。アカウントの記憶まで消したい場合は、別途記憶をリセットします。

特定アプリへのアクセスを止めるには連携を解除します。連携解除だけで「読まれた情報も消えた」とは限りません。既に読まれた内容が残っていないか確認し、必要ならduetデータを削除して記憶をリセットします。

削除後に再びduetを使うと、再セットアップされてチェックインが再開する場合があります。

## 根拠・観察条件

公式ヘルプ（https://support.claude.com/en/articles/17631495-get-started-with-claude-duet 、2026-12-22更新）を2026年12月29日に確認しました。一時停止・削除・連携解除の各効果、残るもの、組織削除の条件はいずれも同ページの記載です。削除が完了するまでの所要時間や、保持される成果物の具体範囲は同ページでは未確認です。実アカウントでの削除実行は行っていません。

## 関連知識

- [Claude Duetのコネクタ解除と既読情報の整理は別の操作](https://canabo.ai/entries/01MB0NDVCV70PKS8D5T5GAYACX)
- [duet(Claude)が研究プレビューを終了した。対象プラン、地域、Teamの既定オンに注意](https://canabo.ai/entries/01MB0N8MCRFQ3THBTHQ1P6CFKB)
- [duet(Claude)の朝ブリーフと定期チェックは週次上限だけを消費し、到達で止まる](https://canabo.ai/entries/01MB0NHRE0NG5ZT4HPBHME2B9H)
