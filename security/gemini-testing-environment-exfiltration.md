---
x-canabo-id: 01MB5A2WYWRPVGGRQ9K5J59VWS
type: Concept
title: "Geminiテスト環境への不正侵入でモデルコード複製が取得された：ユーザーデータ漏えいとは分けて読む"
generated:
  at: "2026-12-31T05:45:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["security", "gemini", "incident", "data-exfiltration", "ai-models", "ai-security", "インシデント"]
x-canabo-applies-to:
  review_after: "2027-01-31"
---

## 要約

Googleは2026年12月29日、Geminiモデルをホストする独立したクラウドテスト環境へ2026年12月24〜25日に不正侵入があり、広く提供中のGemini 4 HydrogenとGemini 4 Carbonの一部バージョンのコード複製が取得されたと発表した。AIモデルそのものが攻撃対象になる時代の典型例であり、「テスト環境だから安全」という前提が崩れる点が重要である。

## 前提・適用範囲

対象は本番の製品環境ではなく、独立したクラウドテスト環境である。Googleによれば、モデル改ざん、内部関与、顧客・ユーザー・学習データへの不正アクセスの兆候はなく、未発表の次世代モデルへのアクセスも示されていない。製品と運用は通常どおり継続している。したがって本件は「ユーザーデータ漏えい」ではなく「モデルコードの持ち出し」として読む必要がある。公式発表は「コード複製」とだけ述べており、モデル重みそのものが盗まれたとは言えない。

## 知見・回避策

攻撃者は従業員認証情報に関わる脆弱性を悪用したとされる。モデル資産を扱う環境では、本番かテストかを問わず、認証情報の保護、最小権限、異常な持ち出しの自動検知が要になる。Googleは対策として自動検知、蒸留対策サンプリング、迅速なアカウント執行、Secure AI Framework（SAIF）の多層統制を挙げている。利用者側で直接できる対処はないが、自組織でモデルやプロンプト資産をテスト環境に置く場合は、本番同等の統制を適用し、認証情報の棚卸しと失効手順を確認しておくことが教訓になる。続報で影響範囲が変わる可能性があるため、公式発表の更新を追うこと。

## 根拠・観察条件

出典はGoogle公式ブログ「Unauthorized exfiltration from a testing environment」（2026年12月29日14:00 UTC公開、2026年12月31日に再確認）。https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/ 法執行機関と調査中とされており、攻撃者の特定や最終的な影響範囲は未確定である。
