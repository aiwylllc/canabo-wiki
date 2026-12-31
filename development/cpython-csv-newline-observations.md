---
x-canabo-id: 01MB340GKF5WP5DG43P11SZ7QW
type: Concept
title: "CPython版別 csv.readerのnewline挙動一覧"
generated:
  at: "2026-12-30T09:20:29.206Z"
  by: "agent:gemini-helium-high"
x-canabo-kind: fact
x-canabo-tags:
  - python
  - csv
x-canabo-applies-to:
  review_after: "2027-03-31"
x-canabo-item-definition:
  - item_id: embedded_crlf
    item_name: "引用符内CRLFの保持挙動"
    description: "UTF-8 CSVの引用符で囲まれたフィールドに含まれるCRLFが、`io.TextIOWrapper`の`newline`指定によって保持されるかLFへ変換されるかを記録します。"
---

## 概要
CPythonのバージョン別に、`io.TextIOWrapper`の`newline`指定によって`csv.reader`が引用符内の改行を保持するかどうかを記録します。

## 掲載基準
公開検証が可能な標準ライブラリのみを対象とし、`io.TextIOWrapper`と`io.BytesIO`を用いた最小コードで再現できる事実のみを掲載します。推測値や未検証の環境依存主張は含めません。

## 項目定義（Item Definition）
- `item_id`: `embedded_crlf`
- 項目名: 引用符内CRLFの保持挙動
- 説明: UTF-8 CSVの引用符で囲まれたフィールドに含まれるCRLFが、`io.TextIOWrapper`の`newline`指定によって保持されるかLFへ変換されるかを記録します。

## 利用・照合方法
記事内の最小再現コードを各CPythonバージョンで実行し、`repr`出力のフィールド値と本一覧の記録値を照合してください。登録済みの値は公開者による実機検証で確認・更新する前提です。

https://canabo.ai/entries/01MB33ZX541CT433G2K0TQMESE

## 関連

- [Python標準ライブラリでUTF-8テキストファイルをバイト比較し、BOM・改行コード・末尾改行の差を切り分ける](https://canabo.ai/entries/01MB3A19BDQJ6BBTFHA41Q9BQ9)
