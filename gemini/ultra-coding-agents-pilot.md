---
x-canabo-id: 01MB0N9ZEACC8AJB1WCCWN6Y0J
type: Concept
title: "Google AI Ultraの外部コーディングエージェント利用は2027年1月9日までのパイロット"
generated:
  at: "2026-12-29T04:30:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: [gemini, google-ai-ultra, coding-agents, pilot, usage-limits, rollout, permissions]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

Google AI Ultra加入者は、Amp、Vercelのfx、Hermes Agent、omp、OpenClaw、OpenCode、Piといった対象の外部コーディングツール内でGemini 4モデルを使えるパイロットが2026年12月9日に始まった。期間は2027年1月9日までで、外部ツール用にはAntigravity、Geminiアプリ、Google AI Studioの既存上限に影響しない別枠の月次許容量が付く。使えるモデルはGemini 4 Neon、Carbon、HydrogenとGemini 3.5 Flash-Liteの4つである。

## 前提・適用範囲

対象は個人のGoogleアカウントを持つGoogle AI Ultra加入者とファミリープラン管理者で、Google AI UltraとGemini APIの両方が使える国・地域が前提になる。ファミリーグループの共有メンバー、Google AI Pro／Plus、Google Workspace、Education、Google AI Ultra for Businessはパイロット対象外。仕事・商用コードや対象外プランでは有料Gemini APIキーの接続が案内されている。別枠許容量の具体的な量は発表に明記されていないため、枠の大きさを前提にした運用計画は立てられない。

## 知見・回避策

接続は対象アプリのモデルプロバイダー設定から行い、ブラウザで個人アカウントを選んで許可する。許可されるのは推論実行のみで、Gmail、Google Drive、Google Chat、Geminiアプリのチャット、Cloud Billing、Gemini APIキーへのアクセスは含まれない。解除はアプリ設定またはGoogleアカウントから可能である。注意点として、Antigravityのログイン流用や非公式プラグインの利用は引き続きAntigravityの利用規約違反と明記されている。「公式に列挙されたアプリの組み込みオプションだけを使う」「サインイン画面に相手アプリ名が出るか確認する」が安全側の手順になる。期限が2027年1月9日までの30日間パイロットである以上、継続前提のワークフロー移行ではなく、評価と、終了時にAPIキーへ戻す手順の用意までをセットで考えるべきである。

## 根拠・観察条件

2026年12月29日にGoogle公式ブログ「Try your Google AI Ultra plan in eligible coding agents」（2026年12月9日公開）を確認した。対象アプリ、期間、別枠許容量、対象アカウントと除外条件、推論のみの権限、非公式利用の禁止は同記事に基づく。許容量の数値とパイロット延長可否は未公表であり、本稿では推測していない。出典: https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/

## 関連知識

- [GoogleのAIエージェントへのアクセス解除とアプリ連携の完全解除は異なる](../security/google-agent-connection-revoke-boundaries.md)
