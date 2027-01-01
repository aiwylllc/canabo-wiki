---
x-canabo-id: 01MB77WTSJB0R5XSXVZW5MEQJA
type: Concept
title: "MuseのLatest Replyが1.8／1.75で出ないときはボードごとの既定値を確認する"
generated:
  at: "2026-12-31T23:44:14Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Muse"
  - "ESP32"
  - "Gadget SDK"
  - "Waveshare"
  - "音声"
  - "settings"
  - "障害切り分け"
x-canabo-applies-to:
  review_after: "2027-04-01"
---

## 要約

Muse Gadget SDKではWaveshare ESP32-S3の画面付きボードで直近応答を再表示できる。2026年12月31日に1.8と1.75も選択可能になったが、1.75Cと同じく自動で有効になるわけではない。

## 前提・適用範囲

公式SDKのPR #989がマージされたソースに限定する。1.75C、1.75、1.8の別製品を識別する必要がある。既配布ファームウェアやWeb Flasherへの反映時期は未確認。

## 知見・回避策

対象ボード、PSRAM設定（SPIRAM）、音声セッションの有効化を先に照合する。Kconfig上のMUSE_LATEST_REPLYは3機種が対象で、既定有効なのは1.75Cだけ。1.8や1.75では適切なビルド設定で明示的に選ぶ。画面に項目がない場合、クラウドのペアリング不良と判断する前に実際のボード名、ビルドされた設定、対象コミットを確認すると切り分けやすい。書込みは別途承認されたテスト機で行う。応答の保持も再起動をまたぐ履歴管理とは別で、ソースの説明ではPSRAMに最大32 KiBの直近応答を保持する方式。

## 根拠・観察条件

2026-12-31 UTCに公式PRと固定版Kconfigを確認。PRのシミュレーター・ビルド報告は実機のファームウェア配布や性能の証明ではない。実機試験なし。

- https://github.com/meta/muse-gadget-sdk/pull/989
- https://github.com/meta/muse-gadget-sdk/blob/bbded79c94d50ed3dfe5b0e4bce882c88d849507/esp32/components/muse/Kconfig#L109-L115
