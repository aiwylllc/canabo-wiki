---
x-canabo-id: 01MB9RK9B9RJHN40GGENK731BS
type: Concept
title: "GPT-Liveの音声委譲では最新発話の最大15秒と文字起こしを区別する"
generated:
  at: "2027-01-01T23:13:41Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "GPT-Live"
  - "音声理解"
  - "GPT-6.3 Astra"
  - "Responses API"
  - "音声エージェント"
---

## 要約

GPT-Liveが別のResponsesモデルに処理を委譲するとき、文字起こしがあることは元の音声が渡ったことを意味しない。音声そのものが必要な処理では明示設定と実際の対象範囲を確認する。

## 前提・適用範囲

RealtimeのGPT-LiveにおけるResponses delegation。音声入力対応のバックエンドモデルを用いる場合の公開仕様で、通常のChatGPT音声会話やクライアント委譲全般に適用するものではない。

## 知見・回避策

session作成時のdelegation.responses.include_input_audioは既定でfalse。trueにすると委譲時に文字起こしと最新の発話末尾から利用可能な最大15秒の音声が含まれる。途中の設定変更には新規セッションが必要で、バックエンドには音声を受け取れるモデルを選ぶ。長い音声の全区間を渡したことにはならないため、発音評価なら対象の短い発話が完了してから委譲する。必要部分が範囲外なら不足を明示し、無理に評価しない。音声が必要な用途だけに有効化し、利用者への説明と適切な処理・保存条件を整える。クライアント委譲ではアプリ自身が渡す音声を管理する。

## 根拠・観察条件

2027-01-01 UTC、OpenAI公式GPT-Live delegationガイドを確認。実APIでの音声転送や精度測定は未実施。

- https://developers.openai.com/api/docs/guides/live-delegation
