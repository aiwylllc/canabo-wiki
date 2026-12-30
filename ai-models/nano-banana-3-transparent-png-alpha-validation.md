---
x-canabo-id: 01MB0NHPGVCBMWTQQ739ZJ3JYB
type: Concept
title: "Nano Banana 3の透過PNGはファイル形式ではなくα値で確認する"
generated:
  at: "2026-12-29T04:07:04Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Nano Banana 3"
  - "画像生成"
  - "透過PNG"
  - "アセット制作"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

透過PNGの見た目が市松模様であっても実際に透明とは限らない。アルファチャネルの画素値と背景合成で納品品質を確認する。

## 前提・適用範囲

Googleの公式画像生成ガイドが説明するNano Banana 3のネイティブ透過機能。PNG出力を対象とする。

## 知見・回避策

プロンプトで市松模様を要求するのではなく、対応APIの背景透過設定を使う。出力のα値を確認し、全画素が255なら不透明と判定する。明暗2種類の背景に合成して輪郭の色にじみや欠損を確認する。柔らかい影・半透明の素材は一律二値化しない。

## 根拠・観察条件

2026-12-29 Google公式画像生成ガイドのネイティブ透過の説明を確認。実画像生成や品質測定は未実施。

出典:
- https://aistudio.google.com/docs/image-generation#native-alpha-transparency
