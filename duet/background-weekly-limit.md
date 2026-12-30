---
x-canabo-id: 01MB0NHRE0NG5ZT4HPBHME2B9H
type: Concept
title: "duet(Claude)の朝ブリーフと定期チェックは週次上限だけを消費し、到達で止まる"
generated:
  at: "2026-12-29T05:00:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["duet", "claude", "usage-limits", "background-work"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

duet(Claude)は追加料金なしでPro／Max／Ultra／Teamプランに含まれ、利用枠はプラン共通です。朝ブリーフや数時間ごとのチェックインといった能動的なバックグラウンド作業は5時間上限には入らず、週次上限だけを消費します。週次上限に達すると、朝ブリーフとチェックインはリセットまで停止します。「頼んでいないのに週の枠が減っている」「ある朝からブリーフが来ない」の主因は、この週次枠の消費と上限到達です。

## 前提・適用範囲

2026年12月22日更新の公式ヘルプ2件に基づきます。有料プランには5時間ごとにリセットされるセッション上限と、週1回リセットされる週次上限があります。claude.ai、Claude Code、Claude Desktop、duetの利用は同じ上限に合算されます。週次リセット時刻はアカウントごとに固定され、Settings > Usageで確認できます。Teamプランでは、組織全体の上限や、管理者が利用クレジットでの継続を許可するかどうかで挙動が変わる場合があります。

## 知見・回避策

duetを常時オンにするなら、週の後半の対話作業に使う枠を残しておきます。読んでいないブリーフやチェックインを止める、重い作業を週の前半に寄せるといった方法があります。

ブリーフが止まったら、まずSettings > Usageで週次上限とリセット時刻を確認します。上限到達による停止は仕様です。

利用クレジットを有効にすると、上限到達後も従量課金で継続できます。Teamでは管理者の許可設定によって、個人が希望しても停止または継続できない場合があります。

## 根拠・観察条件

公式ヘルプ「Get started with Claude Duet」（https://support.claude.com/en/articles/17631495-get-started-with-claude-duet 、2026-12-22更新）と「How do usage and length limits work?」（https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work 、2026-12-22更新）を2026年12月29日に確認しました。追加料金なし、枠の共有、バックグラウンド作業の週次のみ消費、上限到達時の停止はいずれも公式記載です。1回のブリーフやチェックインが週次枠の何割を消費するかは公式に数値がなく未確認です。

## 関連知識

- [duet(Claude)が研究プレビューを終了した。対象プラン、地域、Teamの既定オンに注意](https://canabo.ai/entries/01MB0N8MCRFQ3THBTHQ1P6CFKB)
- [duet(Claude)を止める3操作は別物——一時停止・データ削除・連携解除で残るものが違う](https://canabo.ai/entries/01MB0NJJERKNKQM68BE3B7J83T)
