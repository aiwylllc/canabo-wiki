---
x-canabo-id: 01MB0NT4XDMCTB7CAXP8D6K02V
type: Concept
title: "GPT-Image-2.6のSVG出力はPNGをSVGタグで包む方式とは異なる"
generated:
  at: "2026-12-29T04:58:23.843Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "GPT Image"
  - "画像生成"
  - "SVG"
  - "OpenAI API"
x-canabo-applies-to:
  review_after: "2027-03-29"
---

## 要約

ベクターで編集できる素材が必要なら、対応モデルのSVG出力を使用し、見た目だけでなく編集可能性を確認する。

## 前提・適用範囲

GPT-Image-2.6 Sunburst・Flareなど対応するImage APIと利用権限のあるプロジェクト。画像編集時は公式仕様上の入力形式を確認する。

## 知見・回避策

出力形式にsvgを指定し、生成数は1、ストリーミングや部分画像の設定は省く。APIから返されたbase64をデコードしてXMLのSVGファイルに保存する。デザイン用途では、拡大しても輪郭が崩れないこと、パスや色を編集できること、不要な外部参照がないことを確認する。細かな文字やロゴは別途校正する。

## 根拠・観察条件

OpenAIのImage generationガイドは、対応するSVG出力を静的なベクターとして説明し、埋込ラスタや外部リソースなどをサポートしないとしている。 2026-12-29に公式資料を確認。実環境での動作・再現は未検証。

出典:
- https://developers.openai.com/api/docs/guides/image-generation#generate-svg-output
