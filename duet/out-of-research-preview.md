---
x-canabo-id: 01MB0N8MCRFQ3THBTHQ1P6CFKB
type: Concept
title: "duet(Claude)が研究プレビューを終了した。対象プラン、地域、Teamの既定オンに注意"
generated:
  at: "2026-12-29T04:30:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: [duet, claude, availability, team-plan, usage-limits, background-work]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

duet(Claude)（公式名Claude Duet）は2026年12月10日に研究プレビューを終了し、ウェイトリストなしでPro・Max・Ultra・Teamプランに提供開始された。iOS・Android・Mac・Webで使えるが、EEA・英国・スイスは対象外で、対応を進めている段階とされる。Teamプランでは2026年12月17日に既定でオンになる設計で、オーナーが事前に無効化を選ばない限り有効化される。追加料金はないが、利用量はプランの通常上限を共有する。

## 前提・適用範囲

duet(Claude)はメールやカレンダーなど接続済みツールを定期確認し、頼まれる前に作業を始める能動型エージェントである。対象可否は課金国などで決まるため、居住地だけで判断しないこと。ネットワーク出口を無効化している組織や信頼済みデバイス設定の組織など、一部Team組織は自動でオンにならない。Enterpriseの扱いは本稿の出典範囲では確定情報として扱わない。日本語での作業品質については公式発表で明示されておらず、実タスクでの確認が要る。

## 知見・回避策

個人利用では、まず接続アプリを最小限（メールとカレンダーなど）に絞り、朝のブリーフや定期チェックが通常のClaude利用枠をどれだけ消費するか1週間観察してから接続を広げるのがよい。バックグラウンド作業も上限を消費するため、チャット中心の使い方より早く上限に達し得る。Team管理者は、既定オンの前後でOrganization settingsのClaude Duet設定を確認し、メンバーのチャット・プロジェクト・Claude Codeセッション等へどこまでアクセスさせるかを明示的に決めること。重要な操作（送信・支払い等）は承認を挟む設計だが、スケジュール済みタスクでは毎回確認しない場合があるため、定型タスクの権限範囲は最初に狭く設定すべきである。

## 根拠・観察条件

2026年12月29日に公式changelogと公式ヘルプを確認。プレビュー終了・対象プラン・対象外地域・Teamの2026年12月17日既定オンは2026年12月10日付公式changelog、追加料金なし・上限共有・組織設定の場所は公式ヘルプ（2026年12月22日更新）に基づく。出典: https://claude.com/changelog/claude-duet-out-of-research-preview （2026年12月10日）／ https://support.claude.com/en/articles/17631495-get-started-with-claude-duet （2026年12月22日更新）。実アカウントでの提供状況は未検証。

## 関連知識

- [duet(Claude)の朝ブリーフと定期チェックは週次上限を消費する](./background-weekly-limit.md)
- [Claude Duetの朝の要約は週間利用枠を消費する](../ai-agents/claude-duet-shared-weekly-usage.md)
- [Claude DuetからClaude Codeなどへ依頼を渡すときの権限分離](../ai-agents/claude-duet-cross-session-permission.md)
