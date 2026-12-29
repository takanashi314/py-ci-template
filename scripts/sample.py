# scripts/は、コードを書いて検証などするための場所。
# 型注釈は書かなくてよいように、mypyの検査対象から外している。
# Ruffによる検査と整形は行われる。
# このファイルは例なので、不要なら削除してよい。

# /// script
# requires-python = ">=3.15"
# dependencies = ["rich"]
# ///

# pyright: reportMissingImports=false

import tomllib
from pathlib import Path

from rich.console import Console
from rich.table import Table

pyproject = tomllib.loads(Path("pyproject.toml").read_text())

table = Table("Dev-Tool", "Version", title="\n開発時依存ツール")
for tool in pyproject["dependency-groups"]["dev"]:
    table.add_row(*tool.split(">="))

Console().print(table)
