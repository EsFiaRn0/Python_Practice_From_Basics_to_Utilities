"""
Binary numbers in Python (ints and strings).
"""


def show_examples() -> None:
    # Binary literals (ints)
    bin_5 = 0b101
    bin_10 = 0b1010
    result_int = bin_5 + bin_10

    print("Binary literals (ints)")
    print(bin_5)
    print(bin_10)
    print(result_int)
    print(bin(result_int))

    # Binary strings
    bin_7 = "0b111"
    bin_12 = "0b1100"
    result_str = int(bin_7, 2) + int(bin_12, 2)

    print("\nBinary strings")
    print(bin_7)
    print(bin_12)
    print(result_str)
    print(bin(result_str))

    # Format integers as binary (without 0b)
    value = 25
    print("\nFormatting")
    print(f"{value} -> {value:b}")
    print(f"{value} (8-bit) -> {value:08b}")


if __name__ == "__main__":
    show_examples()

