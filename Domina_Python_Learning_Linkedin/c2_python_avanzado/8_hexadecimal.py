"""
Hexadecimal numbers in Python (ints and strings).
"""


def show_examples() -> None:
    # Hex literals (ints)
    hex_1997 = 0x7CD
    hex_2023 = 0x7E7
    result_int = hex_2023 - hex_1997

    print("Hex literals (ints)")
    print(hex(hex_1997), hex(hex_2023), hex(result_int))

    # Hex strings
    hex_15 = "0xf"
    hex_26 = "0x1a"
    result_str = int(hex_15, 16) + int(hex_26, 16)

    print("\nHex strings")
    print(hex_15, hex_26, result_str, hex(result_str))

    # Formatting
    value = 255
    print("\nFormatting")
    print(f"{value} -> {value:x}")
    print(f"{value} -> {value:X}")
    print(f"{value} (4-digit) -> {value:04x}")


if __name__ == "__main__":
    show_examples()
