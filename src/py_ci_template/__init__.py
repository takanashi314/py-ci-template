from datetime import datetime
from zoneinfo import ZoneInfo


def hello_with_time_stamp() -> None:
    now = datetime.now(ZoneInfo("Asia/Tokyo"))
    print(f"[{now:%H:%M:%S %Z}] Hello from py-ci-template!")


def hello_to_name(user_name: str) -> None:
    print(f"Hello, {user_name}!")


def main() -> None:
    print("Hello from py-ci-template!")
