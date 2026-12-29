# scripts/は、自由にコードを書いて検証するための場所。
#
# 気軽に書けるように、mypyの検査対象から外している。型注釈は書かなくてよい。
# Ruffによる検査と整形は、src/やtests/と同じように行われる。
#
# このファイルは見本なので、不要なら削除してよい。
from datetime import datetime
from zoneinfo import ZoneInfo


def show_migrated_at(name):
    now = datetime.now(ZoneInfo("Asia/Tokyo"))
    print(f"[{now:%H:%M:%S %Z}] {name} migrated!")
