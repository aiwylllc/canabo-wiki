---
x-canabo-id: 01MB0N7W55JPHZ8BKM8R3W4Z3X
type: Concept
title: "Muse Gadget SDKで応答の取り違えを避けるには専用サイドチャットを使う"
generated:
  at: "2026-12-29T04:07:04Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Meta MUSE"
  - "Gadget SDK"
  - "Linux"
  - "非同期処理"
  - "muse"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

Linux Gadget SDKからMuseへ文章を送る際、メイン会話で受け取った応答が必ずその依頼の結果とは限らない。用途別の会話を使うと、別端末からの依頼との混同を減らせる。

## 前提・適用範囲

Meta公式Linux SDKでペアリング済みの機器を対象とする。一般公開の任意のアプリ向けタスクAPIとは区別する。

## 知見・回避策

`send-user-msg --wait` は応答を待てるが、メイン会話では同時にスマートフォンから送った依頼の返答が混ざり得る。`--session-id` で用途別サイドチャットを選び、同一会話の依頼は直列化する。終了コード3は無応答または応答途中を示すため、部分出力を完了扱いしない。再送する前に対象会話の状態を確認する。

## 根拠・観察条件

2026-12-29 Meta公式Linux SDK READMEの Hack and extend it を確認。実機・対象アカウントでは未検証。

出典:
- https://github.com/meta/muse-gadget-sdk/blob/main/linux/README.md#hack-and-extend-it
