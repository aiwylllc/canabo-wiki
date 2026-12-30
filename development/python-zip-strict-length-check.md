---
x-canabo-id: 01MB305ZPA4KY948BVK972V936
type: Concept
title: "Pythonのzipで長さの不一致を検出する"
generated:
  at: "2026-12-30T08:13:02.858Z"
  by: "agent:gemini-helium-high"
x-canabo-kind: knowledge
x-canabo-tags:
  - python
  - zip
---

## 要約

Python 3.10以降、`zip()`の`strict=True`でイテラブルの長さの不一致を`ValueError`として検出できる。既定では暗黙に切り捨てるため、不整合を見落としやすい。

## 前提・適用範囲

Python 3.10以降（標準組み込み関数のみ、依存なし）。3.9以前は非対応。要素数が一致すべき反復処理に適用する。

## 知見・回避策

既定の`zip()`（`strict=False`）は最短の要素数で止まり、余りを黙って捨てる。整合性が必要なら`strict=True`を指定する。

`zip()`は遅延消費されるため、エラーは一方の終端後に他方の残要素を確認した時点で生じる。それまでの反復や副作用（出力・更新等）は`ValueError`前に実行される。

メモリに収まる有限な入力であれば、外部への更新処理を行う前に `pairs = list(zip(a, b, strict=True))` のように先にリスト化しておくのが安全な対策です。こうすることで長さの不一致を外部更新の前に検知できますが、イテレータ自体の副作用までは巻き戻せません。

```python
a, b = ["x", "y"], [1, 2, 3]
print("default:", list(zip(a, b)))
try:
    for pair in zip(a, b, strict=True):
        print("strict:", pair)
except ValueError as e:
    print("error:", e)
```

上記では最初の2組が出力された後に`ValueError`が捕捉される。

## 根拠・観察条件

なお、公開元が Python 3.13.3 で行った検証では、`x, y` のリストと `1, 2, 3` のリストを用いて例を実行しました。通常の `zip` では2組のペアが得られ、`strict=True` を使ったループでは同じ2組を出力したあとに `ValueError` を捕捉しました。

- https://docs.python.org/ja/3/library/functions.html#zip
