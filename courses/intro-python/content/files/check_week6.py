# check_week6.py: checks your answers to the Week 6 practice problems.
# Run it in the terminal with:  python check_week6.py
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
    prices = {"coffee": 3.50, "bagel": 2.25, "juice": 4.00}
    return (expect('order_total(["coffee", "bagel", "coffee"], prices)', p.order_total(["coffee", "bagel", "coffee"], prices), 9.25)
            or expect("order_total([], prices)", p.order_total([], prices), 0))


def problem2(p):
    stock = {"pens": 2, "mugs": 12, "caps": 0, "bags": 5}
    return (expect("low_stock(stock, 5)", p.low_stock(stock, 5), ["caps", "pens"])
            or expect("low_stock(stock, 0)", p.low_stock(stock, 0), []))


def problem3(p):
    return (expect("shortest_and_longest(['pear', 'fig', 'banana'])", p.shortest_and_longest(["pear", "fig", "banana"]), ("fig", "banana"))
            or expect("shortest_and_longest(['kiwi'])", p.shortest_and_longest(["kiwi"]), ("kiwi", "kiwi")))


def problem4(p):
    return (expect('count_different(["the", "cat", "saw", "the", "cat"])', p.count_different(["the", "cat", "saw", "the", "cat"]), 3)
            or expect("count_different([])", p.count_different([]), 0))


PROBLEMS = [
    (["order_total"], problem1),
    (["low_stock"], problem2),
    (["shortest_and_longest"], problem3),
    (["count_different"], problem4),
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
