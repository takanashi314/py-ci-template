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
  - `uv self update`でビルドシステムも更新されたので、uvのバージョンと同一である。

### Ruff

- Version: 0.17.7

### mypy

- Version: 2.5.0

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
