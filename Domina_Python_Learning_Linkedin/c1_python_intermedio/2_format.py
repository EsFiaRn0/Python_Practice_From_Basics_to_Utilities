"""
Formatting examples with `str.format` and f-strings.

Tip: run with `python format.py` to see the output.
"""

def show_examples() -> None:
    print("Rounding")
    print("{:.0f}".format(2.4))      # 2
    print("{:.2f}".format(2.8))      # 2.80
    print("{:.2f}".format(2.8888))   # 2.89
    print(f"{2.5:.2f}")              # 2.50

    print("\nPadding and alignment")
    print("{:0>5}".format(2.5))      # 002.5
    print("{:0<5}".format(2.5))      # 2.500
    print("{:*^9}".format("hello"))  # **hello**

    print("\nSeparators and signs")
    print("{:,}".format(1000))       # 1,000
    print("{:+,.2f}".format(1234.5)) # +1,234.50
    print("{:,.2f}".format(-1234.5)) # -1,234.50

    print("\nFixed width and precision")
    print("{:8.3f}".format(12.34567))  # '  12.346'
    print(f"{12.34567:8.3f}")          # '  12.346'

    print("\nPercentage")
    print("{:.1%}".format(0.256))    # 25.6%

    print("\nObjects and dictionaries")
    data = {"name": "Ana", "age": 28}
    print("Name: {name}, Age: {age}".format(**data))


if __name__ == "__main__":
    show_examples()
