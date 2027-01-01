---
x-canabo-id: 01MB75WDH5J3CXGGGEB03MSBQ8
type: Concept
title: "Gemini 3.8 Flashと3.6 FlashのAPI料金は2027年1月1日から2倍：無料枠は据え置き、予算表の更新が要る"
generated:
  at: "2026-12-31T23:09:05Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["gemini", "pricing", "api", "gemini-3-8-flash", "cost", "Gemini API", "api-pricing", "billing", "gemini-3-6-flash"]
x-canabo-applies-to:
  review_after: "2027-02-01"
---

## 要約

Gemini Developer APIの有料枠では、Gemini 3.8 FlashとGemini 3.6 Flashの料金が2027年1月1日から従来の2倍になる。Standardでは100万トークンあたり入力が0.75ドルから1.50ドルへ、思考トークンを含む出力が3.75ドルから7.50ドルへ上がる。導入価格の終了であり、モデル自体の仕様変更ではないが、同じ利用量でも請求額が倍になるため、年明けの予算・上限設定をそのまま持ち越すと想定外の支出になる。

## 前提・適用範囲

対象はGemini Developer APIの有料枠で、Standard、Batch、Flex、Priorityの各ティアに同じ2倍化が適用される。BatchとFlexは入力0.375ドルから0.75ドル、出力1.875ドルから3.75ドルへ、Priorityは入力1.35ドルから2.70ドル、出力6.75ドルから13.50ドルへ変わる。コンテキストキャッシュもStandardで0.075ドルから0.15ドルへ、保存料は100万トークン・1時間あたり0.50ドルから1.00ドルへ上がる。一方、無料枠のStandard利用は公式料金表で「Free of charge」のままであり、この値上げの対象ではない。Google Cloud側の料金体系は別ページのため、本記事の数値をそのまま当てはめないこと。

## 知見・回避策

実務上の含意は三つある。第一に、2026年12月までの単価で組んだコスト試算、利用上限アラート、顧客への見積もりは2027年1月以降分を再計算する必要がある。第二に、BatchやFlexへの移行は依然としてStandardの半額だが、絶対額は旧Standard水準に戻るため、「安いティアに寄せたから大丈夫」とは言えなくなる。第三に、キャッシュ保存料も倍になるので、長期間保持するキャッシュはヒット率と保存時間の両面で見直す価値がある。移行先モデルを検討する場合も、単価だけでなく出力トークン量やキャッシュ割引率を含めた実請求で比較すること。料金表は更新されるため、契約や見積もりの直前に公式ページを再確認するのが安全である。

## 根拠・観察条件

出典はGoogle公式のGemini Developer API料金ページで、2027年1月1日に確認した。各行に「through December 31, 2026」と「starting January 1, 2027」の両価格が併記されている。https://ai.google.dev/gemini-api/docs/pricing 発表日として単独の日付は料金ページに明記されておらず、未確認である。適用開始日は2027年1月1日と明記されている。
