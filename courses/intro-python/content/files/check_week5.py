# check_week5.py: checks your answers to the Week 5 practice problems.
# Run it in the terminal with:  python check_week5.py
# It calls the functions in practice.py and looks at what they return.
# You do not need to read or change this file.

import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def expect(call, actual, expected):
    """Return a message if actual is not the expected value, or None if it is."""
    if isinstance(expected, bool) or expected is None:
        same = actual is expected
    elif isinstance(expected, (int, float)):
        is_number = isinstance(actual, (int, float)) and not isinstance(actual, bool)
        same = is_number and abs(actual - expected) < 0.005
    else:
        same = type(actual) == type(expected) and actual == expected
    if same:
        return None
    return f"{call} should give {expected!r}, but gave {actual!r}"


def problem1(p):
    return (expect('count_long(["a", "tree", "sky", "house"], 3)', p.count_long(["a", "tree", "sky", "house"], 3), 2)
            or expect("count_long([], 3)", p.count_long([], 3), 0))


def problem2(p):
    nums = [4, 7, 10, 1, 6]
    message = expect("evens([4, 7, 10, 1, 6])", p.evens(nums), [4, 10, 6])
    if message is None and nums != [4, 7, 10, 1, 6]:
        message = "evens changed the list it was given. Build and return a new list."
    return message or expect("evens([1, 3])", p.evens([1, 3]), [])


def problem3(p):
    return (expect('reverse_words("one two three")', p.reverse_words("one two three"), "three two one")
            or expect('reverse_words("hello")', p.reverse_words("hello"), "hello")
            or expect('reverse_words("")', p.reverse_words(""), ""))


def problem4(p):
    return (expect("largest_gap([5, 3, 9, 1, 7])", p.largest_gap([5, 3, 9, 1, 7]), 8)
            or expect("largest_gap([4])", p.largest_gap([4]), 0)
            or expect("largest_gap([])", p.largest_gap([]), 0))


PROBLEMS = [
    (["count_long"], problem1),
    (["evens"], problem2),
    (["reverse_words"], problem3),
    (["largest_gap"], problem4),
]


def main():
    try:
        practice = importlib.import_module("practice")
    except ModuleNotFoundError:
        print("No file named practice.py was found next to this one.")
        return
    passed = 0
    for number, (names, test) in enumerate(PROBLEMS, start=1):
        missing = [name for name in names if not hasattr(practice, name)]
        if missing:
            print(f"Problem {number}: not started (practice.py has no {missing[0]})")
            continue
        try:
            message = test(practice)
        except Exception as error:
            message = f"Your code raised {type(error).__name__}: {error}"
        if message:
            print(f"Problem {number}: not yet. {message}")
        else:
            print(f"Problem {number}: passed")
            passed += 1
    print(f"{passed} of {len(PROBLEMS)} problems passed.")


if __name__ == "__main__":
    main()
