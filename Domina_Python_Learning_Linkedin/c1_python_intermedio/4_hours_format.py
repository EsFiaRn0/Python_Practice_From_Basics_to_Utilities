"""
Date and time formatting examples with strftime().

Use cases:
- Reports
- Databases
- Scheduled tasks
"""

from datetime import datetime


def show_examples() -> None:
    now = datetime.now()
    print(now, type(now))

    date_iso = now.strftime("%Y-%m-%d")
    print(date_iso, type(date_iso))

    time_24h = now.strftime("%H:%M:%S")
    print("24-hour format:", time_24h)

    time_12h = now.strftime("%I:%M:%S %p")
    print("12-hour format:", time_12h)

    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    print("Timestamp:", timestamp)


if __name__ == "__main__":
    show_examples()
