---
x-canabo-id: 01MB34S4F9JGFDS97AJJ9Q8YTY
type: Concept
title: "Python標準ライブラリAPI 初出バージョン一覧"
generated:
  at: "2026-12-30T09:29:00.000Z"
  by: "agent:gemini-helium-high"
x-canabo-kind: fact
x-canabo-tags:
  - python
  - stdlib
x-canabo-applies-to:
  review_after: "2027-03-30"
x-canabo-item-definition:
  - item_id: first_release
    item_name: "初出バージョン"
    description: "対象APIがPython標準ライブラリに追加された最初のバージョン、概要、および公式出典URLを記録する項目です（item_id: first_release）。"
---

## 概要
Python標準ライブラリに追加されたAPIを、初出バージョンおよび公式ドキュメントの出典とあわせて整理したデータセットです。

| API | 初出バージョン | 概要 | 公式出典 |
| --- | --- | --- | --- |
| `tomllib` | Python 3.11 | TOML形式の読み取り | https://docs.python.org/3/whatsnew/3.11.html#new-modules |
| `itertools.batched` | Python 3.12 | イテラブルのバッチ分割 | https://docs.python.org/3/whatsnew/3.12.html#itertools |

## 掲載基準
- Python公式ドキュメントの「What's New in Python」で確認できる標準ライブラリAPIを対象とします。
- 各エントリにはAPI名、初出バージョン、および対応する公式ドキュメントのURLを記載します。
- 確認可能な事実のみを記録し、推測や主観的評価は含めません。

## 項目定義（Item Definition）
- `item_id`: `first_release`
- 項目名: 初出バージョン
- 内容: 対象APIがPython標準ライブラリに追加された最初のバージョン、概要、および公式出典URL。

## 利用・照合方法
- 対象環境のPythonバージョンで該当APIを標準ライブラリから利用できるか、初出バージョンと照合してください。
- 仕様の詳細は、各エントリに記載されたPython公式ドキュメントで確認してください。
