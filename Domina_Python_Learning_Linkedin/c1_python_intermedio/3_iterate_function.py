"""
Looping examples: iterating objects and using zip().

Tip: run with `python iterate_function.py` to see the output.
"""

from itertools import zip_longest


def show_examples() -> None:
    # Basic for-loop over a list
    names = ["Ana", "Paco", "Javier", "Emilio"]
    ages = [25, 27, 25, 26]

    print("Simple iteration")
    for name in names:
        print(name)

    print("\nZip creates an iterator of tuples")
    data_zip = zip(names, ages)
    print(data_zip)  # Shows the zip object (memory position)
    print(list(data_zip))  # Consumes the iterator and shows tuples

    print("\nZip pairs items (stops at the shortest list)")
    for name, age in zip(names, ages):
        print(name, age)

    print("\nHandling different lengths with zip_longest")
    extra_ages = [25, 27]
    for name, age in zip_longest(names, extra_ages, fillvalue="N/A"):
        print(name, age)

    print("\nEnumerate adds an index")
    for index, name in enumerate(names, start=1):
        print(index, name)

    print("\nNested loops (pairs of names)")
    for first in names:
        for second in names:
            if first != second:
                print(first, "-", second)


if __name__ == "__main__":
    show_examples()
