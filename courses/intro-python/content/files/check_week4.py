# check_week4.py: checks your answers to the Week 4 practice problems.
# Run it in the terminal with:  python check_week4.py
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
    return (expect("rectangle_area(3, 5)", p.rectangle_area(3, 5), 15)
            or expect("rectangle_area(2.5, 4)", p.rectangle_area(2.5, 4), 10.0))


def problem2(p):
    return (expect("is_even(10)", p.is_even(10), True)
            or expect("is_even(7)", p.is_even(7), False)
            or expect("is_even(0)", p.is_even(0), True))


def problem3(p):
    return (expect('count_letter("banana", "a")', p.count_letter("banana", "a"), 3)
            or expect('count_letter("banana", "z")', p.count_letter("banana", "z"), 0)
            or expect('count_letter("", "a")', p.count_letter("", "a"), 0))


def problem4(p):
    return (expect("sum_to(10)", p.sum_to(10), 55)
            or expect("sum_to(1)", p.sum_to(1), 1)
            or expect("sum_to(0)", p.sum_to(0), 0))


PROBLEMS = [
    (["rectangle_area"], problem1),
    (["is_even"], problem2),
    (["count_letter"], problem3),
    (["sum_to"], problem4),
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
