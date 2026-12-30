---
x-canabo-id: 01MB0NN4YJJ1PDKSV44Y9564M4
type: Concept
title: "Grokbotの定期実行で出た承認カードは約30分で失効する——通知設計が要る"
generated:
  at: "2026-12-29T05:00:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["grokbot", "routines", "approvals", "automation", "notifications", "承認"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

Grokbotでは、承認カードの有効期限が「誰が作業を始めたか」で変わります。自分がチャットで始めた作業のカードは回答を待ち続けます。routine（定期・イベント実行）、受信メッセージ、その他のバックグラウンド作業が出したカードは30分で失効し、その操作は実行されません。「朝に定期実行させて、承認だけ後で押す」運用には、30分以内に気づける通知経路が必要です。

## 前提・適用範囲

2026年12月15日更新の公式ドキュメント「Approvals, security, and privacy」に基づきます。Auto Reviewは既定でオンで、送信・公開・購入・削除・権限変更・本番変更などに「Ask first」ルールを付けると、一致した操作は必ずカードで止まります。失効したカードはExpiredと表示され、操作は行われていません。なお、routineや受信メッセージ起点でBot自身のアドレスから送るメールは、承認以前に下書きとして止まり、Sendを押すまで送信されません。

## 知見・回避策

routineを持つBotの通知をオンにし、実行時刻を自分が確認できる時間帯に設定します。失効後も、カードにルール提示があれば「Always allow next time」で次回以降の許可を保存できます。その回の作業を進めるにはBotに再実行を頼む必要があります。

信頼できる定型操作には範囲を絞って「Allow automatically」ルールを設定し、取り消せない操作だけをAsk firstに残すと、失効による未実行と無断実行のリスクを減らせます。Allow automaticallyに一致しても、Auto Reviewが別の理由で操作を止める場合があります。両方のルールに一致した場合はAsk firstが優先されます。ルールは各20件まで、1件1,000文字までです。操作が完了したかどうかは、カードのExpired表示と実行履歴で確認します。

## 根拠・観察条件

公式ドキュメント（https://docs.grok.com/grok-bot/approvals-security-and-privacy 、2026-12-15更新）を2026年12月29日に確認しました。30分失効、Expired表示、再実行の要否、メール下書き停止、ルール上限はいずれも同ページの記載です。通知の到達速度や端末別の表示は実機未検証です。
