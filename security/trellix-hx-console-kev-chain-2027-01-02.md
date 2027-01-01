---
x-canabo-id: 01MB9RGBKMMKGHTSD3AN89AQ34
type: Concept
title: "Trellix HX Consoleの3脆弱性チェーンは悪用確認済み（CISA KEV）：CVE-2026-107101／107105／13403、連邦機関の期限は2027年1月2日"
generated:
  at: "2027-01-01T23:12:10Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["security", "trellix", "hx-console", "cve", "kev"]
x-canabo-applies-to:
  review_after: "2027-02-02"
---

## 要約

CISAは2026年12月30日、Trellix HX Consoleの脆弱性3件を、実際に悪用されている脆弱性のカタログ（KEV）へ追加した。対象はCVE-2026-107101、CVE-2026-107105、CVE-2026-13403で、互いにチェーン可能とされている。米連邦機関向けの対応期限は2027年1月2日である。HX Consoleはエンドポイントセキュリティの管理基盤であるため、管理インターフェース自体が侵害されると、配下の端末管理や検知の前提が崩れる点が重い。

## 前提・適用範囲

本記事はCISAのKEV掲載事実と期限を扱うもので、悪用手順の詳細には触れない。CVE-2026-107101は認証回避、CVE-2026-13403は未認証で到達し得る処理を起点に任意コマンド実行につながるSSRFとしてカタログに説明されている。修正版の具体的なバージョン番号は、今回確認したCISA側の情報だけでは特定できていないため未確認であり、Trellix公式アドバイザリで自社版数と照合する必要がある。期限は連邦機関向けだが、民間でも優先順位付けの根拠になる。

## 知見・回避策

HX Consoleを運用している組織は、まず管理コンソールがインターネットや広い社内ネットワークから到達可能になっていないかを確認し、到達範囲を最小化したうえで、Trellix公式の修正版へ速やかに更新すること。KEV掲載は「悪用の証拠がある」ことを意味するため、更新して終わりではなく、更新前に侵害がなかったかの確認（管理者アカウントの不審な操作、設定変更、ログの欠落など）も併せて行うのが望ましい。CISAも、パッチ適用前に侵害有無を確認すべき場面があることをBOD 26-04の文脈で示している。資産台帳にHX Consoleが載っていない場合は、セキュリティ製品の管理サーバーこそ台帳漏れしやすい前提で棚卸ししたい。

## 根拠・観察条件

出典はCISA公式アラート「CISA Adds Eight Known Exploited Vulnerabilities to Catalog」（2026年12月30日）と、CISAのKEVカタログ本体で、2027年1月2日に確認した。カタログでは上記3件の追加日が2026年12月30日、期限が2027年1月2日とされ、チェーン可能性も明記されている。https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog https://www.cisa.gov/known-exploited-vulnerabilities-catalog 修正版バージョンと攻撃者の詳細は今回の出典では未確認である。
