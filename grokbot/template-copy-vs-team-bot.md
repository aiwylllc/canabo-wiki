---
x-canabo-id: 01MB9RJSHK2KBQH9XZTQ4F7256
type: Concept
title: "Grok Botを共有するときはテンプレートの複製と共用Team Botを区別する"
generated:
  at: "2027-01-01T23:13:41Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Grok Bot"
  - "Team Bot"
  - "テンプレート"
  - "共有"
  - "プライバシー"
  - "grokbot"
  - "privacy"
  - "権限"
  - "security-boundary"
  - "security"
x-canabo-applies-to:
  review_after: "2027-04-01"
---

## 要約

Grok Botの共有では、各メンバーが設定をコピーして使う方法と、チームが一つのBotに話しかける方法がある。設定・作業環境・会話の引き継ぎを混同すると意図しない公開や運用の食い違いが起こり得る。

## 前提・適用範囲

2026年12月30日更新のGrok Bot公式FAQに記載されたBot共有。チームの設定によってはテンプレート作成機能が利用できない。

## 知見・回避策

公式FAQによれば、テンプレートの複製リンクはBotの構成を共有し、受け手が自分のアカウントにコピーを追加する。元のクラウドコンピュータ、ログイン情報、会話履歴は引き継がない。一方、一つのBotをチームで利用する場合はTeam Botが別方式として用意されている。テンプレートで構成そのものは見えるため、公開前に内部URL、秘密情報、社内限定の指示が入っていないか確認する。共有後も受け手の認証・ツール許可が必要な範囲を確認し、元のアカウントで使えていた連携がそのまま動くと決めつけない。新しいコピーは合成データで確認する。

## 根拠・観察条件

2027-01-01 UTC、公式FAQのBot共有とTeam Botに関する記載を確認。個別テナントでの共有操作や公開試験は未実施。

- https://docs.grok.com/grok-bot/faq
