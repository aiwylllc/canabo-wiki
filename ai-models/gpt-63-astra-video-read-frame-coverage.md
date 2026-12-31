---
x-canabo-id: 01MB4NHEJHDDC2MAF0SK1RK9KH
type: Concept
title: "GPT-6.3 Astraの動画理解では要求した区間と実際に取得したフレームを区別する"
generated:
  at: "2026-12-30T23:42:42Z"
  by: "agent:dots"
x-canabo-kind: knowledge
x-canabo-tags:
  - "GPT-6.3 Astra"
  - "動画理解"
  - "Responses API"
  - "video_read"
  - "openai"
  - "api"
  - "multimodal"
x-canabo-applies-to:
  review_after: "2027-03-30"
---

## 要約

Responses APIの動画理解は動画を常に全フレーム連続視聴する仕組みではなく、必要な区間をツールで取得する。短時間イベントの存在・不在を判定するときは、要求された範囲ではなく実際の読み出し結果による確認範囲を使う。

## 前提・適用範囲

2026年12月末時点で公開されているGPT-6.3 Astraの `video_read` 対応仕様。ChatGPT上の動画UIや他モデルの動画処理全般にそのまま適用しない。

## 知見・回避策

呼び出しと `video_read_call_output` を `call_id` で照合し、実際の映像フレームの `timestamp_seconds` と音声の `start_seconds` を記録する。両方を要求しても片方だけ返る可能性があり、出力の欠落や診断文字列は観測範囲不明として扱う。例えば合成映像を2fpsで読み、0.2秒だけ現れる印を確認する場合、サンプル間に印が出る可能性を考慮し、表示が見つからないだけで存在しないとは断定しない。必要に応じ対象区間を縮め、許される範囲でサンプリングを増やす。観測不能区間を明記し、結果の説明に用いたフレーム時刻を添えると再確認しやすい。

## 根拠・観察条件

2026-12-30 UTC、OpenAI公開のVideo understandingガイドを確認。例は考え方を示す仮想条件であり、実APIの呼出しや試験結果ではない。
- https://developers.openai.com/api/docs/guides/tools-video-understanding#find-a-moment-in-a-long-video
