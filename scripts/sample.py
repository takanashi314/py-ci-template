# src/でもtests/でもないscripts/配下が
# mypyで検査されないことを確認するためのコード。
from datetime import datetime
from zoneinfo import ZoneInfo


# 型の誤りを含む
def show_migrated_at(name: str) -> str:
    now = datetime.now(ZoneInfo("Asia/Tokyo"))
    print(f"[{now:%H:%M:%S %Z}] {name} migrated!")
