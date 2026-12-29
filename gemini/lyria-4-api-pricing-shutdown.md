---
x-canabo-id: 01MB0NM77RKDZNKEF34T8RBXNJ
type: Concept
title: "Lyria 4はGemini APIで1リクエスト0.10ドル、旧Lyria RealTimeは12月15日に停止済み"
generated:
  at: "2026-12-29T05:00:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["gemini", "lyria", "music-generation", "api-pricing", "deprecation"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

Gemini APIのリリースノートによると、音楽生成モデルLyria 4（`lyria-4`）が2026年12月15日にGAとなった。有料ティアのみ（無料枠なし）で、料金は生成・編集ターンを問わず1リクエスト0.10ドル。出力は48kHzステレオで約45秒〜5分、既定MP3・任意でWAV。同じ12月15日に旧`lyria-realtime-exp`とLive Music APIは停止し、自動振替はされない。

## 前提・適用範囲

対象はGemini API利用者。API経由の音声参照はインストゥルメンタル音源のみで、歌声・鼻歌のアップロードはAPIでは未対応（Flow Music側の機能と範囲が違う）。編集を繰り返すとターンごとに0.10ドルかかるため、「1曲0.10ドル」ではなく「1操作0.10ドル」と読む必要がある。日本での利用可否やレート上限の具体値は本稿では未確認。

## 知見・回避策

移行時の確認手順は、①コード内の`lyria-realtime-exp`、`BidiGenerateMusic`、`live.music.connect`の参照を検索して無効化する（残すとWebSocket切断やHTTP 4xxになる）、②非リアルタイム用途は`lyria-4`／`lyria-3.5`／`lyria-3-clip-preview`へ寄せる、③編集ループには回数上限を設けて課金の暴走を防ぐ、の3点。出力にはSynthID透かしとC2PA来歴メタデータが自動で入るので、配布時は来歴表示の扱いを先に決めておくとよい。料金は公式リリースノート時点の値で、変更され得る。

## 根拠・観察条件

Google AI Studio公式ドキュメント「Release notes」2026年12月15日付項目で確認（2026年12月29日閲覧）。URL: https://aistudio.google.com/docs/changelog 。実APIでの課金・生成結果は未検証。
