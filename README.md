# atcoder-py

AtCoder を Python で解くための作業リポジトリ。
AtCoder のジャッジ環境に入っている主要ライブラリを uv で揃え、
サンプルテスト（`t`）と提出（`s`）を短いコマンドで行えるようにしている。

## 環境

| 項目 | バージョン / 内容 |
|---|---|
| PyPy（既定） | 3.11（`.venv-pypy`、ジャッジの `Python (PyPy 3.11-v7.3.20)` に合わせる） |
| CPython | 3.13.7（`.venv`、`.python-version`、`requires-python >= 3.12`） |
| パッケージ管理 | [uv](https://docs.astral.sh/uv/) |
| テスト | [online-judge-tools](https://github.com/online-judge-tools/oj)（`oj`） |
| 提出・問題取得 | [atcoder-cli](https://github.com/Tatamo/atcoder-cli)（`acc`） |

### 主な依存ライブラリ

`ac-library-python`, `numpy`, `scipy`, `networkx`, `sortedcontainers`, `more-itertools`,
`sympy`, `gmpy2`, `mpmath`, `numba`, `bitarray`, `pandas`, `scikit-learn`, `pulp`, `shapely`

PyPy 用の `.venv-pypy` には pure Python の `ac-library-python`, `sortedcontainers`, `more-itertools` だけを入れている。
numpy などを使う問題は CPython で解く（後述の `ATCODER_PY=cpython`）。

### セットアップ

```bash
# ツールのインストール
uv tool install online-judge-tools   # oj
npm install -g atcoder-cli           # acc
uv tool install aclogin              # ログイン用

# 依存ライブラリ（CPython の .venv を作成）
uv sync

# PyPy の .venv-pypy を作成
# （requires-python >= 3.12 のため uv sync は使えず、別の venv にする）
uv python install pypy@3.11
uv venv --python pypy@3.11 .venv-pypy
uv pip install --python .venv-pypy ac-library-python sortedcontainers more-itertools

# ログイン（oj / acc 両方にクッキーを保存）
aclogin
```

#### ログイン（aclogin）

`oj login` / `acc login` は AtCoder の CAPTCHA で通らないため、
ブラウザのクッキーを [aclogin](https://github.com/key-moon/aclogin) で各ツールに渡す。

1. ブラウザで AtCoder にログインする
2. 開発者ツールのクッキー一覧（Chrome なら Application → Cookies → `https://atcoder.jp`）から
   `REVEL_SESSION` の値をコピーする
3. `aclogin` を実行し、聞かれたら値を貼り付ける

oj と acc は自動で検出される。片方だけ更新したいときは `aclogin --tools oj` のように指定する。
ログインが切れたら同じ手順をやり直す。

### acc テンプレート

`templates/acc/python/` に、入出力の書き方の雛形（`main.py`）を参考用として置いている。

練習のため、acc の設定にあるテンプレートの `main.py` は空にしてあり、
`acc new` で作られる `main.py` は空から始まる。
雛形を使いたくなったら、次のコマンドで acc の設定にコピーする。

```bash
cp -R templates/acc/python "$(acc config-dir)/"
acc config default-template python
```

### 提出コードの書き方

入出力ファイル（`tests/*.in`, `tests/*.out`）はコードから開かない。
`main.py` は **標準入力から読み、標準出力に `print` する** だけにする。
`t` では oj が、提出後は AtCoder のジャッジが標準入力にデータを流し込む。

## スクリプト

`scripts/` にある 2 つのスクリプトを使う。

### 対象の決まり方

どちらも引数を 1 つ取る（省略可）。

| 引数 | 対象の問題ディレクトリ |
|---|---|
| なし | カレントディレクトリ |
| `path/to/main.py` | そのファイルがあるディレクトリ |
| `path/to/問題dir` | そのディレクトリ |

問題ディレクトリに `main.py` がないとエラーで終了する。

### `t` — サンプルケースでテスト

```bash
t                    # カレントの main.py をテスト
t abc400/a           # ディレクトリ指定
t abc400/a/main.py   # ファイル指定
```

問題ディレクトリで次を実行する。

```bash
oj t -c "<repo>/.venv-pypy/bin/python main.py" -d ./tests/
```

- 問題ディレクトリの `tests/` にあるサンプル入出力で判定する
- リポジトリの `.venv-pypy` の PyPy を使うので、venv を有効化しなくてよい

### `s` — 提出

```bash
s                    # カレントの main.py を提出
s abc400/a
```

問題ディレクトリで `acc s main.py -- --guess-python-interpreter pypy` を実行し、PyPy で提出する。
（oj は何も指定しないと CPython で提出するため、言語を明示している）
提出先の問題は、`acc new` で作ったディレクトリの設定から acc が判断する。

### CPython を使う

`ATCODER_PY=cpython` を付けると、`t` は `.venv` の CPython で動かし、`s` は CPython で提出する。

```bash
ATCODER_PY=cpython t
ATCODER_PY=cpython s
```

### PATH の設定

`s` / `t` だけで呼ぶには `scripts/` を PATH に追加する。

```bash
# 例: ~/.zshrc
export PATH="$HOME/ghq/github.com/ki-mutaku/atcoder-py/scripts:$PATH"
```

PATH に追加しない場合は `./scripts/t` のようにパスを付けて実行する。
