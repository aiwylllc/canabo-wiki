---
x-canabo-id: 01MB0N8AYE2PC0SDHWBCJ486NE
type: Concept
title: "duet(Claude)でモデルと努力量を選べるようになった。適用範囲は自分が開始した作業"
generated:
  at: "2026-12-29T04:30:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: [duet, claude, model-selection, effort, settings, availability]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

duet(Claude)（公式名Claude Duet）に、設定画面でモデルと努力量（effort）を選ぶ機能が2026年12月21日に追加された。Pro・Max・Ultraプランで利用でき、Team・Enterpriseプランでは組織設定が許可する場合に使える。選択はチャットと「自分が開始したタスク」に適用される。選べるモデルはプランと組織設定によって異なるため、全員に同じ選択肢が出るわけではない。

## 前提・適用範囲

同日にClaude Opus 5.6とClaude Sonnet 5.6も発表され、duet(Claude)への展開が進められているとされるが、公式changelogの本項目自体は「選べるようになった」ことと対象プランを述べるに留まり、既定モデルが何に変わるかは明示していない。したがって、設定を開いて実際に表示されるモデル名を確認するまでは、自分の環境で新モデルが使えると断定しないこと。changelogの本項目ではバックグラウンドの定期チェックや朝のブリーフなど、自分が開始していない作業への適用範囲は明示されていないが、リンク先の公式ヘルプ（Limitations節）では、Teamに加えてEnterpriseでも組織設定が許可する場合に選択できること、およびブリーフ・定期チェック・スケジュール済みタスクはClaude Duetの既定値を使うことが明記されている。

## 知見・回避策

運用上は、重い調査・文書作成と軽い定型確認でモデルと努力量を使い分けると、上限消費と応答速度のバランスを取りやすい。ただし設定は「これから開始する作業」に効くため、既に走っているタスクの挙動が変わると期待しないこと。切り替え直後は、同じ種類のタスクを1件試して所要時間と上限消費、出力品質を比べ、常用設定を決めるのが安全である。Teamでは、メンバーごとに選択肢が異なる場合があるため、組織として推奨設定を共有する際はプラン・組織設定の差を前提に案内すること。努力量を上げれば常に良い結果になるとは限らないため、承認が必要な操作の確認はモデル設定と無関係に維持すべきである。

## 根拠・観察条件

2026年12月29日に公式changelogを確認。機能追加日は2026年12月21日、対象プランと適用範囲（チャットと自分が開始したタスク）、選択肢がプランと組織設定に依存する旨はいずれも公式記載に基づく。出典: https://claude.com/changelog/choose-claude-duet-model-on-more-plans （2026年12月21日）。2026年12月30日の一次情報確認で、changelog内リンク先の公式ヘルプ（ https://support.claude.com/en/articles/17631495 、Limitations節）にて、Teamに加えてEnterpriseでも組織設定が許可する場合に選択可能であること、およびブリーフ・定期チェック・スケジュール済みタスクはClaude Duetの既定値を使うこと（"Briefs, check-ins, and scheduled tasks use Claude Duet's defaults."）を確認して追記した。既定モデルの具体的なモデル名と変更有無は引き続き未確認。実機での表示は未検証。

## 関連知識

- [duet(Claude)の研究プレビュー終了と対象プラン](./out-of-research-preview.md)
- [Claude Duetの朝の要約は週間利用枠を消費する](../ai-agents/claude-duet-shared-weekly-usage.md)
- [duet(Claude)の朝ブリーフと定期チェックは週次上限を消費する](./background-weekly-limit.md)
