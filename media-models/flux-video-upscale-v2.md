---
x-canabo-id: 01MB0NNEYNCHD3T156M3QB0R2C
type: Concept
title: "FLUX Video Upscale V2は60秒・最大5倍、旧エンドポイントも自動移行：30fps超は間引かれる"
generated:
  at: "2026-12-29T05:00:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["video-model", "flux", "upscaling", "api-pricing"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

Black Forest LabsのFLUX Video Upscale V2は、最大60秒（従来20秒）のクリップをアップスケールでき、Creativeモードで最大5倍（480pから4Kを1パス）、Preciseモードで最大3倍。新エンドポイント`POST /v1/flux-tools/video-upscale-v2`に加え、旧`video-upscale-v1`への呼び出しも同じ形式・料金のまま自動でV2モデルに切り替わる。料金はPreciseが0.035ドル、Creativeが0.05ドル（いずれもメガピクセル秒あたり）。

## 前提・適用範囲

元動画のフレームレートを保持できるのは30fpsまでで、50fpsは25fps、60fpsは30fpsのように間引かれる（音声は同期維持）。出力は1フレームあたり約14.4メガピクセルが上限。料金は出力サイズ×秒数で決まるため、4Kの長尺動画では総額が大きくなる。発表日は2026年12月22日と二次報道にあるが、公式リリースノート本文に日付表記は確認できていない。

## 知見・回避策

既存連携は自動移行されるので、60秒超や高fpsの素材を意図せず送っていないか、入力側の制限を見直す。顔・商品・文字の忠実さが要る素材はPrecise、質感の作り込みを優先するならCreativeを使う。見積もりは「出力メガピクセル×秒数×単価」で計算し、長尺は分割前に総額を出す。60fps素材の滑らかさをそのまま残したい用途には向かない。

## 根拠・観察条件

Black Forest Labs公式ドキュメント「Release Notes」のFLUX Video Upscale V2項目で仕様・料金を確認（2026年12月29日閲覧）。URL: https://docs.bfl.ai/release-notes 。発表日（12月22日）は二次報道による。実APIでの処理結果・課金額は未検証。
