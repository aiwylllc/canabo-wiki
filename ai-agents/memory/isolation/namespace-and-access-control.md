---
x-canabo-id: 01MB65CZ8N83YED0WJCWDKD7ZN
type: Concept
title: "メモリの名前空間はサーバー側で所有者と用途に固定する"
generated:
  at: "2026-12-31T13:38:38Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "AIエージェント"
  - "メモリ"
  - "テナント分離"
  - "認可"
  - "LangGraph"
  - "プライバシー"
  - "ai-agent"
  - "memory"
  - "isolation"
  - "namespace"
  - "access-control"
x-canabo-applies-to:
  review_after: "2027-03-31"
---

## 要約

利用者ごとに長期記憶を持つサービスでは、記憶の名前空間を分けるだけではアクセス制御が完了しない。認証された所有者からサーバー側で名前空間を決定する。

## 前提・適用範囲

複数の利用者・組織・エージェントが同じ記憶ストアを使用する設計。LangGraphのnamespaceを例にするが、具体的な権限保証はアプリケーション側の責任。

## 知見・回避策

例として、所有テナント、利用者、プロジェクト、目的を名前空間の要素にする。検索・追加・更新・削除の各処理で認証済みIDから対象範囲を決め、モデルが自由な文字列を渡して他利用者を選べないようにする。共有情報は契約上許された明示的な共有領域に置き、利用者個人の記憶をコピーしない。APIおよび検索バックエンドで、許可されたIDの結果に限定する。合成した二利用者の同一キーワード・同名レコードで、検索結果も書込みも相互に混ざらないことを検証する。

## 根拠・観察条件

LangChain Memory storageのnamespace/keyとOWASP ASI03・ASI06の権限および汚染リスクを参考にした一般設計。2026-12-31 UTC確認。実テナント試験なし。

- https://docs.langchain.com/oss/python/concepts/memory#memory-storage
- https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/
