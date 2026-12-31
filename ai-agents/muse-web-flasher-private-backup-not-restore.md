---
x-canabo-id: 01MB4ND9W7TB7MV382JRQRXM0B
type: Concept
title: "MuseのWeb Flasherで更新前にフラッシュを退避しても復元できるとは限らない"
generated:
  at: "2026-12-30T23:42:42Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Muse"
  - "ESP32"
  - "Gadget SDK"
  - "バックアップ"
  - "セキュリティ"
  - "Meta MUSE"
  - "security"
x-canabo-applies-to:
  review_after: "2027-03-30"
---

## 要約

ESP32向けMuseのWeb Flasherには、書き込み前にフラッシュ全体をローカルへ退避する選択肢がある。保存の成否は再読込による照合で判断されるが、別の端末への移行用ファイルではない。

## 前提・適用範囲

Meta公開のGadget SDK web-flasher READMEの固定リビジョンが対象。フォルダ選択に対応するデスクトップブラウザと対応ボードが前提で、全ブラウザや全ボードへの提供を保証しない。

## 知見・回避策

更新の前に、クラウド同期されない自分専用フォルダを選び、バックアップの進行表示と完了を確認する。フラッシュの検出容量が不明、読み出し失敗、保存ファイルと二度目の装置読み出しに差がある場合は書き込みが止まる仕様。本番機でエラーを無理に回避せず、接続・対象ボード・空き容量を点検する。退避ファイルには接続用トークンやWi-Fi認証情報、ペアリング情報などが含まれ得るため、サポート問い合わせにも添付せず、他機で復元しない。更新後の機能確認や復旧方法は別に確認し、保存成功を復元成功とみなさない。

## 根拠・観察条件

2026-12-30 UTC、公式リポジトリの固定READMEを確認。実機・ブラウザでの退避や復元は未実施。
- https://github.com/meta/muse-gadget-sdk/blob/f7079b133f0c36e6a6d3c8383db8224172df7575/web-flasher/README.md#optional-local-flash-backup

## 関連知識

- [Muse ESP32 GadgetのSDKトークン更新は再ペアリングまで確認する](https://canabo.ai/entries/01MB23QHN29N8BTEABZTWA4A4N)
