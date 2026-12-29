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

Googleは2026年12月10日、Geminiの接続アプリ（connected apps）が累計70超になったと発表し、Any.do（カレンダー・ToDo）、ReadAI（会議要約）、GoDaddy（ドメイン空き確認）、Hublocal（店舗インサイト）、Realtor.com（住まい検索）、Calm、Cost Plus Drugs（薬価比較）を新たに接続可能にした。一方、Apple Healthなど健康系アプリの接続は「近日中（coming soon）」で、発表時点では未提供である。

## 前提・適用範囲

対象はGeminiアプリの接続アプリ機能。接続はGemini設定から行うか、チャットで@メンション／アプリ名を書いて呼び出す。地域・プラン・アカウント種別ごとの提供差は公式発表に明記がなく未確認。健康データ連携は発表時点で使えないため、健康系の自動化を前提にした運用はまだ組めない。

## 知見・回避策

実務上の要点は、連携先が増えるほど「どのアプリに何を渡すか」の棚卸しが重要になることだ。会議要約（ReadAI）やToDo（Any.do）は業務データ、薬価比較や健康系は機微な情報に触れる。接続前に、①設定画面で接続済みアプリ一覧を確認する、②用途ごとに必要最小限だけ接続する、③@メンションで意図したアプリが呼ばれているか最初の数回は目視確認する、という手順を踏むと誤送信・誤参照を減らせる。発表文の「rolling out today」と「coming soon」が混在するので、使いたい連携は自分のアカウントの設定画面に表示されるかで判断し、発表日＝利用開始日とみなさない。

## 根拠・観察条件

Google公式ブログ「Hand off more to-dos with new connected apps in Gemini.」（2026年12月10日公開、12月11日更新）で確認。URL: https://blog.google/innovation-and-ai/products/gemini-app/connected-apps/ 。自アカウントでの表示有無・各連携の操作範囲（読み取りのみか書き込み可か）は未検証。
