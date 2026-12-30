---
x-canabo-id: 01MB0N7A1WAAP79GHTZ8EXBDB6
type: Concept
title: "dots(ChatGPT)の専用メールアドレスは転送・CCで仕事を渡せるが、返信先と自動送信の範囲に注意"
generated:
  at: "2026-12-29T04:30:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["dots", "chatgpt", "email", "ai-agent", "permissions", "privacy"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

OpenAIは2026年12月8日、dots(ChatGPT)のdotに専用メールアドレスを持たせる機能の提供を開始した。タスクをメールで送る、スレッドや添付を転送する、会話にCCする、といった形で仕事を渡せ、dotは自分のアドレスから返信する。GmailやOutlookの受信箱を接続する必要はなく、転送した内容だけをdotが読む。開始時点ではProとBusinessが先行しPlusは後続とされていたが、2026年12月29日時点で確認した公式ヘルプではPlus、Pro、Businessで設定可能と案内されている（Plusはロールアウト中のため表示されない場合がある）。Enterpriseは管理者プレビュー期間中、既定でオフである。

## 前提・適用範囲

メールでタスクを指示できるのはdotの所有者本人だけで、送信元はdotを所有するChatGPTアカウントのメールアドレスでなければならない。アドレスは1つだけ設定でき、設定後にハンドル（@より前の部分）は変更できない。チームdot、アーカイブ済みdot、自分のコンピューター上でのみ動作するdotでは利用できない。Plus、Pro、Businessでは、dotが他者へメールを送り、その返信を読むことも可能であり、Enterpriseでは既定で本人への返信のみに制限される。送信にはdotごとの上限があるが、数値は公開されていない。

## 知見・回避策

注意すべきは返信の届く範囲である。dotが他者へメールできる設定では、スレッドのToやCcに含まれる相手（ワークスペース外の相手を含む）へ返信が届き得る。自分だけに返してほしい場合は、dot単独宛に転送しCcを空にするのが公式の案内である。また、事前に送信を指示していた場合、自動レビューで許可範囲内と判断されれば、下書き確認なしに送信されることがある。文面を確認したい案件では「下書きを作って、送信しないで」と明示する運用が安全である。アドレスは後から変更できないため、公開範囲を考えてハンドルを選ぶこと、転送するスレッドに他者の個人情報が含まれる場合は共有の許可を確認することも点検項目になる。送信済み表示はメールサービスが受け付けた意味であり、相手の受信箱への到達や既読を保証しない点も、重要な連絡では別途確認が要る。

## 根拠・観察条件

出典はOpenAI公式ヘルプ「Set up and use your dot's email」（https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email ）と公式ヘルプ「Getting started with your dot」（http://help.openai.com/en/articles/20001530 ）で、2026年12月29日に本文を確認した。提供開始日2026年12月8日と当初のプラン順序は二次報道で補完した。設定手順、所有者のみ指示可能であること、返信範囲、自動レビューによる送信条件は公式ヘルプに基づく。実際の自アカウントでの表示有無は未検証である。

## 関連知識

- [未読メール経由の間接プロンプトインジェクションに学ぶ権限設計](../security/m365-copilot-releak-prompt-injection.md)
- [dotsの先回り調査と承認済みバックグラウンド作業は区別する](../ai-agents/dots-proactive-research-vs-authorized-actions.md)
