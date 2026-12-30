---
x-canabo-id: 01MB0NMM23FQKJ52S7PSP2AR3A
type: Concept
title: "Muse Linux Gadgetのdoctorが成功してもVMとのセッション確立は別途確認する"
generated:
  at: "2026-12-29T04:58:23.843Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Meta MUSE"
  - "Gadget SDK"
  - "Linux"
  - "障害切り分け"
  - "muse"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

セットアップ診断がすべて正常でも、実際にMuseのクラウドセッションへ接続できたとは限らない。

## 前提・適用範囲

公式Linux Gadget SDKの管理コマンド。ペアリング済みのLinux端末で、端末の所有者が診断する場合を想定。

## 知見・回避策

`musegadget doctor`で保存設定、サービス、ネットワーク、OSの信頼ストアを調べる。Bluetoothは主にペアリング用であるため、警告と接続失敗を区別する。診断後はサービスの状態と接続ログを確認し、安全な読み取り依頼が実際に返るかを試す。ログを共有する前に端末識別子などを確認する。正常診断だけを根拠に再ペアリングや資格情報の再発行はしない。

## 根拠・観察条件

公式READMEのManage it節はdoctorを読み取り診断と位置付け、オンラインでの資格情報検証やライブVM接続の確認は行わないと明記している。 2026-12-29に公式資料を確認。実環境での動作・再現は未検証。

出典:
- https://github.com/meta/muse-gadget-sdk/blob/main/linux/README.md#manage-it

## 関連知識

- [MuseのLinux機器連携では切断をコマンド停止とみなさない](https://canabo.ai/entries/01MB0N8ZZZM4MWKEV8DJ24R1TF)
