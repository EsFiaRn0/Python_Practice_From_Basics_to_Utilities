"""
Example of exception notes (Python 3.11+).
"""


def format_message(value: object) -> str:
    # This will raise IndexError because there are no arguments to format().
    return "text with format {}".format()


try:
    print(format_message("ignored"))
except Exception as exc:
    exc.add_note("A formatting error occurred.")
    exc.add_note("Tip: pass a value to format() or use f-strings.")
    print("Notes:", exc.__notes__)
    raise
