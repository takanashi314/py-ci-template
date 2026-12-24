# py-ci-template

## versions

> [!IMPORTANT]
>
> In Development

### uv

- version: 0.13.13
- Released: 2026-12-04
- Installed: cpython-3.15.2-linux-x86_64-gnu

### uv_build

- version: 0.13.13
  - `uv self upgrade`でビルドシステムも更新されたので、uvのバージョンと同一である。

### Ruff

- version: 0.17.7
- Released: 2026-12-10

### mypy

- version: 2.5.0

### pytest

- version: 9.2.0

### pre-commit

- version: 4.7.0

### pre-commit-hooks

- version: 6.0.0

> [!NOTE]
>
> `pre-commit-hooks`は依存関係に追加していない。
>
> `rev`に指定したバージョンを`pre-commit`が取得して使う。
