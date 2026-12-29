# py-ci-template

> [!IMPORTANT]
>
> In Development

## Tools

> [!NOTE]
>
> バッククォートは、コマンド、設定名、ファイル名に付ける。ツール名には付けない。

### uv

- Version: 0.13.13
- Python: cpython-3.15.2-linux-x86_64-gnu

### uv_build

- Version: 0.13.13
  - uvに同梱されており、原則としてuvと同じバージョン番号でリリースされる。

> [!NOTE]
>
> - `uv init`実行時には、使用しているuvのバージョンがuv_buildのバージョン要件の下限に設定される。
> - ビルド時のuv_buildのバージョンは`pyproject.toml`の`build-system.requires`で解決される。
> - 今回は開発途中にローカル環境で`uv self update`を実行したため、それに合わせてuv_buildのバージョン要件も更新した。
> - [Astral公式ドキュメント](https://docs.astral.sh/uv/concepts/build-backend/)
> - [Astral公式リポジトリのバージョン更新設定](https://github.com/astral-sh/uv/blob/0.14.0/pyproject.toml#L66-L77)

### Ruff

- Version: 0.17.7

### mypy

- Version: 2.5.0

> [!NOTE]
>
> `scripts/`は簡易スクリプトを書くために用意しているので、型注釈を略せるようにmypyの対象外にしている。

### pytest

- Version: 9.2.0

### Tombi

- Version: 1.12.0

### pre-commit

- Version: 4.7.0

### pre-commit-hooks

- Version: 6.0.0

> [!NOTE]
>
> pre-commit-hooksは依存関係に追加していない。
>
> `rev`に指定したバージョンをpre-commitが取得して使う。
