from typing import Union

Number = Union[int, float]


def calculate_perimeter(side: Number) -> Number:
    """Return the perimeter of a square given one side."""
    return 4 * side


if __name__ == "__main__":
    print(calculate_perimeter(side=5.1))
