# migrations/がRuffの検査と整形、mypyの検査から除外されることを確認するためのファイル。
# 以下の違反、書式の崩れ、型の誤りは意図的なものなので、修正しない。

# 検査の違反。importの順番が逆で、jsonは未使用。
from zoneinfo import ZoneInfo
from datetime import datetime
import json


# 書式の崩れ。余分な空白、一重引用符、不要な改行がある。
# 型の誤り。戻り値の型注釈はstrだが、何も返さない。
def show_migrated_at( name:str )->str:
    now = datetime.now(ZoneInfo('Asia/Tokyo'))
    print(
        f"[{now:%H:%M:%S %Z}] {name} migrated!"
    )
