# check_week8.py: checks your answers to the Week 8 practice problems.
# Run it in the terminal with:  python check_week8.py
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
    box = p.Rectangle(3, 4)
    return (expect("Rectangle(3, 4).width", box.width, 3)
            or expect("Rectangle(3, 4).height", box.height, 4)
            or expect("Rectangle(3, 4).area()", box.area(), 12))


def problem2(p):
    box = p.Rectangle(3, 4)
    return (expect("Rectangle(3, 4).perimeter()", box.perimeter(), 14)
            or expect("str(Rectangle(3, 4))", str(box), "3 by 4 rectangle"))


def problem3(p):
    light = p.Light()
    message = expect("Light().is_on", light.is_on, False)
    if message:
        return message
    light.toggle()
    message = expect("is_on after one toggle()", light.is_on, True)
    if message:
        return message
    light.toggle()
    return expect("is_on after two toggle() calls", light.is_on, False)


def problem4(p):
    first = p.Playlist("Road trip")
    second = p.Playlist("Study")
    message = expect('Playlist("Road trip").name', first.name, "Road trip") or expect("count() for a new playlist", first.count(), 0)
    if message:
        return message
    first.add("Song A")
    first.add("Song B")
    return (expect("count() after adding two songs", first.count(), 2)
            or expect("songs after adding two songs", first.songs, ["Song A", "Song B"])
            or expect("count() for a second playlist that has no songs", second.count(), 0))


PROBLEMS = [
    (["Rectangle"], problem1),
    (["Rectangle"], problem2),
    (["Light"], problem3),
    (["Playlist"], problem4),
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
