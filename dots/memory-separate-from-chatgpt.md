---
x-canabo-id: 01MB0NG8CAAVT1CY3N4GPFDYCT
type: Concept
title: "dots(ChatGPT)の記憶はChatGPT本体のMemoryと別物：オフにしてもdot側は残る、削除は発生源まで遡る"
generated:
  at: "2026-12-29T05:00:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["dots","chatgpt","memory","privacy","permissions"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

dotは「働き方の好み」を学ぶ独自の記憶を持ち、ChatGPT本体のMemoryをオフにしてもdot側の記憶は有効なままである。本体Memoryをオフにすると、ChatGPTのチャットやファイルからdotへ新しい記憶が渡らなくなるが、dotと直接交わした会話からは引き続き記憶される。つまり、プライバシー設定を1か所切っただけではdotの記憶は止まらない。

## 前提・適用範囲

記憶の扱いはプラン・地域・プラットフォーム・ワークスペース設定で変わる。Business/Enterpriseではワークスペース管理者の設定が優先される場合がある。削除した保存メモリのログが安全・デバッグ目的で最大30日保持される場合がある点も公式ヘルプに記載がある。

## 知見・回避策

覚えさせたくない情報は、そもそもdotとの会話や接続アプリに入れないのが確実である。消したい場合は発生源まで遡る必要があり、保存メモリの削除、最初に共有したチャットの削除、Library/Spaceの関連ファイル削除、接続アプリの切断を組み合わせる。チャット削除だけでは別に保存されたメモリは消えず、アプリ切断だけでは既存の会話・ファイル・メモリは消えない。接続アプリの権限は「常に確認」「読み取りのみ許可」など段階設定できるため、書き込み系は承認必須に寄せておく。

## 根拠・観察条件

OpenAI公式ヘルプ「Memory in ChatGPT」（2026年12月29日確認、https://help.openai.com/en/articles/8590148-memory-in-chatgpt ）に、dot独自記憶と本体Memoryの関係、削除手順、30日ログ保持の記載がある。アプリ切断で既存データが消えない点は公式ヘルプ「Connecting and managing app accounts in ChatGPT」（https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt ）、権限の段階設定は「Managing app permissions in ChatGPT」（https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt ）による。実アカウントでの削除実測は行っていない。
