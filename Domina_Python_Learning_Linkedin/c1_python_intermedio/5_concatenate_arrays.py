"""
List concatenation examples.

Tip: run with `python concatenate_arrays.py` to see the output.
"""

from itertools import chain


def show_examples() -> None:
    numbers = [1, 2, 3]
    letters = ["a", "b", "c"]

    print("Using + creates a new list")
    combined = numbers + letters
    print(combined)

    print("\nappend adds the whole list as one element")
    list_append = numbers.copy()
    list_append.append(letters)
    print(list_append)  # [1, 2, 3, ['a', 'b', 'c']]

    print("\nextend adds elements one by one")
    list_extend = numbers.copy()
    list_extend.extend(letters)
    print(list_extend)  # [1, 2, 3, 'a', 'b', 'c']

    print("\ninsert places the list at a specific index")
    list_insert = numbers.copy()
    list_insert.insert(1, letters)
    print(list_insert)  # [1, ['a', 'b', 'c'], 2, 3]

    print("\nUnpacking with *")
    list_unpack = [*numbers, *letters]
    print(list_unpack)

    print("\nUsing itertools.chain (works with any iterables)")
    list_chain = list(chain(numbers, letters))
    print(list_chain)


if __name__ == "__main__":
    show_examples()
