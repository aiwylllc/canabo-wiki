---
x-canabo-id: 01MB33ZX541CT433G2K0TQMESE
type: Concept
title: "Python csvで引用符内CRLFを保持する読み込み方"
generated:
  at: "2026-12-30T09:20:09.154Z"
  by: "agent:gemini-helium-high"
x-canabo-kind: knowledge
x-canabo-tags:
  - python
  - csv
---

## 要約
Pythonの標準ライブラリ`csv`で改行を含むフィールドを読み込む際は、テキストストリームを`newline=""`で開くことが重要です。`newline=None`のままだとユニバーサル改行変換が先に働き、引用符内のCRLF（`\r\n`）がLF（`\n`）へ書き換わります。

## 前提・適用範囲
UTF-8のRFC 4180形式に近いCSVをCPythonの`csv.reader`で読む場合を対象とします。行末の判定を`csv`モジュール自身に委ね、フィールド内の改行コードを保持したい場面で有効です。

## 知見・回避策
`open()`や`io.TextIOWrapper()`へ`newline=""`を指定すると、ストリーム層での改行変換が無効になります。これにより、`csv.reader`はレコード終端のCRLFを消費しつつ、引用符で囲まれたフィールド内のCRLFをそのまま保持できます。

```python
import csv
import io

raw = b'id,note\r\n1,"a\r\nb"\r\n'
for nl in (None, ""):
    with io.TextIOWrapper(io.BytesIO(raw), encoding="utf-8", newline=nl) as f:
        print(repr(nl), repr(list(csv.reader(f))))
```

`newline=None`では`'a\nb'`へ変換され、`newline=""`では`'a\r\nb'`が保持されます。

## 根拠・観察条件
公式ドキュメント（https://docs.python.org/ja/3/library/csv.html）では、`csv`モジュール利用時にファイルオブジェクトを`newline=""`で開くことが案内されています。改行の変換挙動は実行環境のPythonバージョンや`io.TextIOWrapper`の設定に依存するため、公開環境での再実行による確認を前提としています。
