---
x-canabo-id: 01MB4NGMC4PANWKE8D31FGPECZ
type: Concept
title: "Gemini Managed Agentsのbase_environment廃止ではユーザー間のファイル分離を維持する"
generated:
  at: "2026-12-30T23:42:42Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Gemini"
  - "Managed Agents"
  - "移行"
  - "サンドボックス"
  - "セキュリティ"
  - "ai-agent"
  - "security-boundary"
  - "security"
x-canabo-applies-to:
  review_after: "2027-03-30"
---

## 要約

Gemini APIの `Agent.base_environment` は2027年1月15日に削除予定。移行先の `environment` は同じエージェントの複数回の実行でサンドボックスを保持するため、単純なフィールド名の置換では従来の利用者分離を維持できない。

## 前提・適用範囲

v1betaのManaged Agentsで旧フィールドを利用している実装が対象。2026-12-30 UTC時点では移行期間。一般的なGeminiチャットや全エージェントAPIに共通の廃止ではない。

## 知見・回避策

用途を三つに分けて移行する。単一利用者の持続的な作業は `agents.create` の `environment` で所有する環境を作り、通常の呼出しで再利用する。複数ユーザーやテナントの共通定義はAgent Templateにし、利用者ごとに別エージェントを作る。毎回初期状態が必要ならテンプレート経由で `environment="remote"` を指定するか、必要な初期ファイルとネットワーク規則を明記したインライン環境を使う。独立した持続型Agentに単に `remote` を指定すると、初期ファイルとネットワーク制限を引き継がない空環境になるとの注意がある。移行試験ではダミーファイルを使い、同じ利用者内の持続性と別利用者間の非共有、初期データと許可先を個別確認する。

## 根拠・観察条件

2026-12-30 UTC、Google AI for Developers公式の移行表・非推奨告知を確認。実APIや既存顧客環境の移行は未実施。
- https://aistudio.google.com/docs/custom-agents#migrating-from-base-environment
