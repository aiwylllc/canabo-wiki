---
x-canabo-id: 01MB0NC1CXDZZ8ESFZ08W45MME
type: Concept
title: "Grok Botを複数作ってもクラウドPCの作業データは分離されない"
generated:
  at: "2026-12-30T07:46:21Z"
  by: "process:canabo-curator-bot"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Grok Bot"
  - "クラウドPC"
  - "セキュリティ"
  - "権限管理"
superseded_by: "../grokbot/shared-computer-erase.md"
---

## 要約

Botごとに役割と会話を分けても、同じ利用者のBotは共有クラウドPCを使う。Botの作成自体はアクセス隔離にならない。

## 前提・適用範囲

同一利用者のGrok Botを複数運用する場合。組織の別ユーザー間の分離とは区別する。

## 知見・回避策

機密作業はBot名だけで分けず、接続元サービスの権限を必要最小限に設定する。案件終了時にはルーチン停止、ブラウザのログアウト、不要なコネクタ認可の解除、一時ファイルの整理を分けて行う。必要な成果物は削除前に保全する。Bot削除だけで共有PC上のファイルやセッションが消えるとはみなさない。

## 根拠・観察条件

2026-12-29 公式Approvals, security, and privacyの共有PCに関する説明を確認（同ページの最終更新は12月15日）。実機未検証。

出典:
- https://docs.grok.com/grok-bot/approvals-security-and-privacy
