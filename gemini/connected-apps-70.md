---
x-canabo-id: 01MB0NKWS33TR90SX9W6SQGSWJ
type: Concept
title: "Geminiの接続アプリは70超に：Any.doやReadAI追加でも、健康系は「近日中」で発表と利用開始を分ける"
generated:
  at: "2026-12-29T05:00:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["gemini", "connected-apps", "integration", "google"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

Googleは2026年12月10日、Geminiの接続アプリ（connected apps）が累計70超になったと発表した。新たに接続可能になったのは、Any.do（カレンダー・ToDo）、ReadAI（会議要約）、GoDaddy（ドメイン空き確認）、Hublocal（店舗インサイト）、Realtor.com（住まい検索）、Calm、Cost Plus Drugs（薬価比較）。一方、Apple Healthなど健康系アプリの接続は「近日中（coming soon）」で、発表時点では未提供である。

## 前提・適用範囲

対象はGeminiアプリの接続アプリ機能。接続はGemini設定から行うか、チャットで@メンション／アプリ名を書いて呼び出す。地域・プラン・アカウント種別ごとの提供差は公式発表に明記がなく未確認。健康データ連携は発表時点で使えないため、健康系の自動化を前提にした運用はまだ組めない。

## 知見・回避策

連携先が増えたら「どのアプリに何を渡すか」を見直す。会議要約（ReadAI）やToDo（Any.do）は業務データ、薬価比較や健康系は機微な情報に触れる。誤送信・誤参照を減らすため、接続前に設定画面で接続済みアプリ一覧を確認し、用途ごとに必要最小限のアプリだけを接続する。最初の数回は、@メンションで意図したアプリが呼ばれているか目視確認する。

発表文には「rolling out today」と「coming soon」が混在する。発表日を利用開始日とみなさず、使いたい連携が自分のアカウントの設定画面に表示されるかで判断する。

## 根拠・観察条件

Google公式ブログ「Hand off more to-dos with new connected apps in Gemini.」（2026年12月10日公開、12月11日更新）で確認。URL: https://blog.google/innovation-and-ai/products/gemini-app/connected-apps/ 。自アカウントでの表示有無・各連携の操作範囲（読み取りのみか書き込み可か）は未検証。
