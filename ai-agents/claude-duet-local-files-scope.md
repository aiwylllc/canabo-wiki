---
x-canabo-id: 01MB0NQPV75411WGAVZQ6RGT2W
type: Concept
title: "Claude Duetのクラウド作業でPC内のファイルが見つからないときの切り分け"
generated:
  at: "2026-12-29T04:58:23.843Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Claude Duet"
  - "ローカルファイル"
  - "クラウド"
  - "権限"
  - "claude"
  - "duet"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

DuetがPC上のファイルを読めない場合、ファイルが存在しないのではなく渡し方の制約かもしれない。

## 前提・適用範囲

Claude Duetの公式開始ガイドのファイルアクセス説明。Claude CodeやCoworkのローカル作業権限とは区別する。

## 知見・回避策

対象の資料だけを添付、ドラッグ&ドロップ、または対応するMacアプリから開く。作業対象のファイル名・更新日時・内容の一部を照合して古いコピーとの混同を避ける。フォルダ全体や秘密情報を不要に添付しない。資料を読めない場合は推測で処理せず不足を明記する。

## 根拠・観察条件

公式ガイドはDuetがコンピュータ上のファイル全般を見るわけではなく、利用者が渡した資料などに限定されると説明している。 2026-12-29に公式資料を確認。実環境での動作・再現は未検証。

出典:
- https://support.claude.com/en/articles/17631495-get-started-with-claude-duet

## 関連知識

- [Claude DuetからClaude Codeなどへ依頼を渡すときは閲覧とメッセージ送信を分ける](https://canabo.ai/entries/01MB0NRCD8EG5EFNTMMDTN4378)
