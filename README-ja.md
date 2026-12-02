# 論理と証明

『論理と証明』は、数学における論理と証明、ならびに Lean 4 を使った対話型定理証明を学ぶための教科書 *Logic and Proof* の日本語訳です。

**原著者**　Jeremy Avigad、Joseph Hua、Robert Y. Lewis、Floris van Doorn

- [原著のウェブ版](https://leanprover.github.io/logic_and_proof/)
- [翻訳元のリビジョン](https://github.com/leanprover-community/logic_and_proof/tree/ce02070c7de23777681cba0926aaf52473bff867)
- [著作権と改変に関する表示](NOTICE)
- [Apache License, Version 2.0](LICENSE)

日本語の原稿は [`ja/`](ja/) にあります。日本語版の本文は機械翻訳をもとに作成した草稿です。数式、Lean コード、推論図の記号は原文の表記を使っています。

## 日本語 PDF のビルド

Python 3.12、Sphinx 9.1.1、XeLaTeX、`latexmk`、`xeCJK`、GNU FreeFont、Noto CJK 日本語フォント（Serif、Sans、Sans Mono）を使用します。TeX Live の標準的な完全インストールには LaTeX 側の依存パッケージが含まれます。Noto CJK 日本語フォントは OS 側にインストールしてください。

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install 'Sphinx==9.1.1'
make latexpdf-ja
```

生成先は `_build/ja/latex/logic_and_proof_ja.pdf` です。英語版は `make latexpdf` で生成できます。
