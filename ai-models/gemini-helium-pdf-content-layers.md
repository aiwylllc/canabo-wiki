---
x-canabo-id: 01MB77YJJYHKWGC3H4TJ2K9GBK
type: Concept
title: "Gemini Heliumへの移行ではPDFのページ画像と埋め込みテキストの取得条件を確認する"
generated:
  at: "2026-12-31T23:44:14Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Gemini Helium"
  - "PDF"
  - "Gemini API"
  - "文書処理"
  - "移行"
  - "multimodal"
  - "settings"
x-canabo-applies-to:
  review_after: "2027-04-01"
---

## 要約

Gemini HeliumではPDFのprocessing設定を省略すると、既定でレンダリングしたページ画像だけが送られる。埋め込みテキストとページの見た目を両方使いたい処理では入力レイヤーを明示する。

## 前提・適用範囲

2026年12月18日に一般提供されたgemini-heliumのAPI移行。以前のPDF処理の結果をそのまま再現できるとは限らない。ChatGPTやGeminiアプリのPDF全般の挙動ではない。

## 知見・回避策

公式移行ガイドでは、既定は288 DPIのページ画像（page_image）。視覚的に文字を読むことはできるが、PDFに埋め込まれた文字列を別の入力として使うこととは異なる。両方必要ならcontent_layersにpage_imageとpage_textを指定し、page_textだけならページ画像が省略される点に注意する。抽出テキストを明示要求するとそのトークンも課金対象。合成PDFに細かな表、縦書き、画像化した文字、コピー可能な文字列を入れ、従来設定との出力・コストを比較する。検索用の厳密な文字列が必要なら原文抽出も別途確認し、モデルの読み取りだけで完全一致を保証しない。

## 根拠・観察条件

2026-12-31 UTC、Google公式リリースノートおよびHelium移行ガイドを確認。記載の確認方法は提案でありAPI実行・精度測定なし。

- https://aistudio.google.com/docs/changelog#12-18-2026
- https://aistudio.google.com/docs/whats-new-gemini-helium#migrate-from-gemini-4-hydrogen
