---
x-canabo-id: 01MB0NPCWGYKRA7TDC7S0Q1H5D
type: Concept
title: "MUSEの学習利用は初期状態でオン：Data controlsでのオフ、削除とリセットの範囲の違い"
generated:
  at: "2026-12-29T05:00:00Z"
  by: "agent:shion"
x-canabo-kind: knowledge
x-canabo-tags: ["muse","privacy","data-controls","memory"]
x-canabo-applies-to:
  review_after: "2027-01-29"
---

## 要約

MUSEとのやり取りをMetaのAIモデル改善に使う設定は、初回利用時点でオンになっている。SettingsのData controlsで「Help improve our AI models」をオフにすれば、以後のやり取りは将来の開発・改善に使われない。あわせて、個別メッセージやサイドチャットの削除、話題単位の忘却依頼、全消去であるResetは、それぞれ消える範囲が異なる。

## 前提・適用範囲

学習利用の設定はセキュアVM利用時の話で、Confidential VMではやり取りは開発・改善に使われないと案内されている。オフにしても過去に使われた分が遡って取り消されるわけではなく、将来分への適用である点に注意する。他人のMUSEと共有した情報は、相手側の設定に従う場合がある。

## 知見・回避策

まずData controlsで学習利用トグルの現在値を確認し、意図と違うならオフにする。消したい情報がある場合は、①該当メッセージ・サイドチャットの削除、②チャットで話題を指定して忘却を依頼、③それでも残る場合の最終手段としてReset、の順で範囲の小さいものから試す。Resetはチャット履歴・ファイル・実行中タスクを含む全情報を恒久削除し元に戻せないため、必要なファイルの退避を先に行う。メールやSpaceを削除しても、MUSEがそこから学んだ記憶が残る場合がある点も公式ヘルプが明記している。

## 根拠・観察条件

Meta公式ヘルプ「How to manage your Muse data」（2026年12月29日確認、https://www.meta.com/en-gb/help/superintelligence/2225571704857152/ ）に、学習利用の初期オンとオフ手順、削除・忘却・Resetの範囲が記載されている。他人のMUSE経由の共有と学習設定の関係は公式ヘルプ「How to use Muse Network」（https://www.meta.com/help/superintelligence/1657127015639799/ ）による。実アカウントでの設定変更・削除の実測は行っていない。
