# check_week7.py: checks your answers to the Week 7 practice problems.
# Run it in the terminal with:  python check_week7.py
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


def raises_value_error(function, argument):
    """Return True if calling function(argument) raises a ValueError."""
    try:
        function(argument)
    except ValueError:
        return True
    return False


def problem1(p):
    return (expect('to_number("3.5")', p.to_number("3.5"), 3.5)
            or expect('to_number("12")', p.to_number("12"), 12.0)
            or expect('to_number("n/a")', p.to_number("n/a"), None)
            or expect('to_number("")', p.to_number(""), None))


def problem2(p):
    return (expect("safe_divide(10, 4)", p.safe_divide(10, 4), 2.5)
            or expect("safe_divide(10, 0)", p.safe_divide(10, 0), None))


def problem3(p):
    message = expect("check_age(30)", p.check_age(30), 30) or expect("check_age(0)", p.check_age(0), 0)
    if message:
        return message
    for age in [-1, 151]:
        if not raises_value_error(p.check_age, age):
            return f"check_age({age}) should raise a ValueError"
    return None


def problem4(p):
    return (expect("hypotenuse(3, 4)", p.hypotenuse(3, 4), 5.0)
            or expect("hypotenuse(1, 1)", p.hypotenuse(1, 1), 1.41421356))


PROBLEMS = [
    (["to_number"], problem1),
    (["safe_divide"], problem2),
    (["check_age"], problem3),
    (["hypotenuse"], problem4),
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
