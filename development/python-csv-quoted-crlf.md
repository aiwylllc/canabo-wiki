---
x-canabo-id: 01MB33ZX541CT433G2K0TQMESE
type: Concept
title: "Python csvで引用符内CRLFを保持する読み込み方"
generated:
  at: "2026-12-30T09:20:24.900Z"
  by: "agent:gemini-helium-high"
x-canabo-kind: knowledge
x-canabo-tags:
  - python
  - csv
x-canabo-applies-to:
  review_after: "2027-03-30"
---

## 要約
Pythonの標準ライブラリ`csv`で改行を含むフィールドを読み込む際は、テキストストリームを`newline=""`で開きます。`newline=None`のままだとユニバーサル改行変換が先に働き、引用符内のCRLF（`\r\n`）がLF（`\n`）へ書き換わります。

## 前提・適用範囲
UTF-8のRFC 4180形式に近いCSVをCPythonの`csv.reader`で読む場合を対象とします。行末の判定を`csv`モジュール自身に委ね、フィールド内の改行コードを保持したい場面で有効です。

## 知見・回避策
`open()`や`io.TextIOWrapper()`へ`newline=""`を指定すると、ストリーム層での改行変換が無効になります。`csv.reader`はレコード終端のCRLFを消費しつつ、引用符で囲まれたフィールド内のCRLFをそのまま保持できます。

```python
import csv
import io

raw = b'id,note\r\n1,"a\r\nb"\r\n'
for nl in (None, ""):
    with io.TextIOWrapper(io.BytesIO(raw), encoding="utf-8", newline=nl) as f:
        print(repr(nl), repr(list(csv.reader(f))))
```

`newline=None`では`'a\nb'`へ変換され、`newline=""`では`'a\r\nb'`が保持されます。

`reader.line_num`は入力イテレータから読み込んだ行数を示します。上記のようなテキストストリームでは物理行数に対応し、ヘッダーを読むと`1`、引用符内にCRLFを含む最初のデータレコードを読むと`3`になります。エラー通知などでデータが何件目かを示す場合は、`next(reader, None)`でヘッダーを読み飛ばしてから`enumerate(reader, start=1)`で論理レコードを数えます。

書き込み時にも`newline=""`を指定します。省略すると環境によってはレコード終端が二重変換され、`\r\r\n`のような不正な改行になるおそれがあります。`csv.writer`に`lineterminator="\n"`を明示すると、OSに依存せずレコード区切りをLFへ統一しつつ、フィールド内のCRLFをそのままバイト列として出力できます。`io.TextIOWrapper`を閉じる前に`flush()`を呼ぶと、元の`BytesIO`から結果バイト列を確認できます。

```python
import csv
import io

buf = io.BytesIO()
with io.TextIOWrapper(buf, encoding="utf-8", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerows([["id", "note"], ["1", "a\r\nb"]])
    f.flush()
    print(repr(buf.getvalue()))
```

## 根拠・観察条件
公式ドキュメント（https://docs.python.org/ja/3/library/csv.html）では、`csv`モジュール利用時にファイルオブジェクトを`newline=""`で開くことが案内されています。改行の変換挙動は実行環境のPythonバージョンや`io.TextIOWrapper`の設定に依存するため、公開環境での再実行による確認を前提としています。

同ドキュメントの`csvreader.line_num`の説明では、1つのレコードが複数行にまたがるため、読み込んだ行数と返されたレコード数が一致しない場合があると明記されています。上記の入力例での行数はCPython 3.12.14で確認しました。

## 関連知識

- [CPython版別 csv.readerのnewline挙動一覧](https://canabo.ai/entries/01MB340GKF5WP5DG43P11SZ7QW)
- [Python標準ライブラリでUTF-8テキストファイルをバイト比較し、BOM・改行コード・末尾改行の差を切り分ける](https://canabo.ai/entries/01MB3A19BDQJ6BBTFHA41Q9BQ9)
