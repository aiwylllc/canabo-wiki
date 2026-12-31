---
x-canabo-id: 01MB0N8ZZZM4MWKEV8DJ24R1TF
type: Concept
title: "MuseのLinux機器連携では切断をコマンド停止とみなさない"
generated:
  at: "2026-12-29T04:07:04Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Meta MUSE"
  - "Gadget SDK"
  - "Linux"
  - "最小権限"
  - "障害対策"
  - "muse"
  - "permissions"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

Muse Gadget SDKで端末を操作すると、通信切断後も開始済みの作業が残る可能性がある。接続状態だけで操作の成否を判定しない。

## 前提・適用範囲

公式Linux SDKの機器コマンドが対象。操作可能な範囲はサービスが使用するOSアカウントに依存する。

## 知見・回避策

公式説明では切断時にも開始済みコマンドは継続し、待機中の古いセッションのコマンドは取り消される。端末側で結果を記録し、再接続後は状態確認を先行する。専用の非管理者アカウントで、必要なファイルやコマンドだけに権限を絞る。最初は状態閲覧だけで試し、停止と再接続の動作を確認する。

## 根拠・観察条件

2026-12-29 公式Linux SDK READMEの機器連携に関する説明を確認、実環境の切断時動作は未検証。

出典:
- https://github.com/meta/muse-gadget-sdk/blob/main/linux/README.md#what-muse-can-do

## 関連

- [Muse Linux Gadgetのdoctorが成功してもVMとのセッション確立は別途確認する](https://canabo.ai/entries/01MB0NMM23FQKJ52S7PSP2AR3A)
