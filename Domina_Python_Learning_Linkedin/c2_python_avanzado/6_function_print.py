"""
Examples of Python's print function.
"""

import time
from pathlib import Path


def show_examples() -> None:
    print("Text string")

    value = 1
    print(f"value {value}")

    print("items", "separated", "by", "pipes", sep=" | ")

    print("First", end=".")
    print("Second")

    output_path = Path("print_example.txt")
    with output_path.open("w", encoding="utf-8") as file:
        print("Hello world!", file=file)

    print("Start", end="...", flush=True)
    time.sleep(1)
    print("End")


if __name__ == "__main__":
    show_examples()


