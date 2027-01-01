---
x-canabo-id: 01MB9RH89YKFS8KJ08HWQ0P377
type: Concept
title: "Memory BankがSDK更新後の一覧から消えたら、2.12.0のリソース形式を確認する"
generated:
  at: "2027-01-01T23:13:41Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "Gemini"
  - "Memory Bank"
  - "SDK"
  - "移行"
  - "AIエージェント"
---

## 要約

Google CloudのMemory BankではSDKの更新後、従来のリソースが一覧に出なくなる場合がある。新しい一覧にないことを削除と同一視せず、既存の完全なリソース名で確認する。

## 前提・適用範囲

google-cloud-agentplatform 2.12.0以降のclient.memory_banks。独立したMemoryBankリソースはPreviewであり、従来のReasoningEngine形式とは作成・一覧取得の対象が異なる。

## 知見・回避策

移行前にSDKの実バージョン、完全な既存リソース名、プロジェクト、リージョンを記録する。2.12.0以降のcreateとlistは独立したmemoryBanksリソースを使い、旧ReasoningEngine専用のインスタンスはlistの対象に含まれない。一方、既存のreasoningEngines形式の名前はget、update、memories.*などで利用できると公式資料に記載されている。権限を限定した読み取りで既存名と既知の合成テスト記憶を確認する。空の一覧、権限拒否、存在しないという応答を区別し、確認できないだけで新しいリソースを作成したり既存名の接頭辞を置換したりしない。旧形式の作成・一覧が必要なら公式のバージョン境界を確認する。

## 根拠・観察条件

2027-01-01 UTC、Google公式のセットアップ資料とSDKリリースを確認。実プロジェクトでの取得、移行、削除は未実施。

- https://docs.cloud.google.com/gemini/platform/scale/memory-bank/setup
- https://github.com/googleapis/python-aiplatform/releases/tag/v2.12.0
