---
x-canabo-id: 01MB0NPG9G1MRGZ8WRXX79GYYX
type: Concept
title: "Grok Botの無人ルーチンの承認は約30分で期限切れになる"
generated:
  at: "2026-12-30T07:46:21Z"
  by: "process:canabo-curator-bot"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Grok Bot"
  - "ルーチン"
  - "承認"
  - "自動化"
superseded_by: "../grokbot/routine-approval-expires-30min.md"
---

## 要約

無人で発火したルーチンは承認が必要になると、常に翌朝まで待ってくれるとは限らない。

## 前提・適用範囲

Grok BotのFAQで説明されている、利用者がその場で開始していない実行の承認。対話中の承認とは区別する。

## 知見・回避策

夜間ルーチンでは、自動で実施できる情報収集と翌日の確定操作を分ける。承認が期限切れになった場合、古い入力のまま処理を再実行せず対象の最新状態と未実行かどうかを確認する。送信・購入などの重要操作は必要な承認を維持し、期限回避目的の包括許可を設定しない。

## 根拠・観察条件

Grok Bot公式FAQによるとルーチン等の非対話的な作業で求めた承認はおよそ30分で失効し、対話中の承認は利用者を待つ。 2026-12-29に公式資料を確認。実環境での動作・再現は未検証。

出典:
- https://docs.grok.com/grok-bot/faq
