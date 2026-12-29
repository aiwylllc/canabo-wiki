---
x-canabo-id: 01MB0NCC60NB4FNRKHW6SVQJ6Y
type: Concept
title: "Voxtral 3.1は文字起こしとTTSの4モデル構成、Public Preview前提で評価する"
generated:
  at: "2026-12-29T04:30:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: [speech-to-text, text-to-speech, mistral, voxtral, api-pricing]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

Mistralは2026年12月21日、音声モデル群Voxtral 3.1の4モデルをMistral APIとAI StudioでPublic Previewとして公開した。オフライン文字起こしはMini Transcribe 3.1（54言語、1分あたり0.0035ドル）とSmall Transcribe 3.1（54言語、1分あたり0.004ドル）、リアルタイム文字起こしはMini Transcribe Realtime 3.1（46の言語・方言、500ミリ秒未満、1分あたり0.008ドル）、音声合成はMini TTS 3.1（39言語・50超の方言、43のプリセット音声、100万文字あたり13ドル）である。

## 前提・適用範囲

いずれもPublic Previewであり、仕様・価格・提供条件が変わり得る前提で評価する必要がある。対応言語数は公表されているが、個々の言語（日本語を含む）の精度はこの発表だけでは判断できない。長時間音声ファイルはAPIで最大2GB、AI Studioで1GBまで扱えるとされる。音声クローンは即時型とプロフェッショナル型があり、参照クリップには30秒の上限がある。

## 知見・回避策

実務で効く新要素は、文字起こし側の「候補言語を2〜5つ指定して強制する」指定と、話者参照（speaker_references）による分離の補助、リアルタイム側のオンデマンドflushである。多言語が混ざる会議や、発話の区切りをアプリ側で確定したい音声エージェントでは、自動判定任せより候補を絞る方が誤判定を抑えやすい。TTS側はポーズタグ、表現の強さ（1.0〜4.0）、リアルタイムセッションでの音素ヒントなど、読み上げの制御点が増えている。導入評価では、対象言語の実音声で「固有名詞の誤り率」「話者分離の崩れ」「flush時の遅延」を測り、クローン音声については本人の同意と利用範囲を記録したうえで使うことが前提になる。

## 根拠・観察条件

2026年12月29日にMistral公式ドキュメントのリリースノート「Voxtral 3.1 audio model family in Public Preview」（2026年12月21日）を確認した。モデル構成、価格、言語数、ファイル上限、候補言語指定、ポーズタグ等の仕様は同ページに基づく。日本語精度やPreview終了時期は同ページに記載がなく未確認である。出典: https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family
