# check_week1.py: checks your answers to the Week 1 practice problems.
# Run it in the terminal with:  python check_week1.py
# It runs practice1.py to practice4.py with sample inputs and looks at what they print.
# You do not need to read or change this file.

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

PROBLEMS = [
    ("practice1.py", [(["3", "5"], "Area: 15.00"), (["2.5", "4"], "Area: 10.00")]),
    ("practice2.py", [(["200"], "3 minutes and 20 seconds"), (["59"], "0 minutes and 59 seconds")]),
    ("practice3.py", [(["212"], "100.0 C"), (["98.6"], "37.0 C")]),
    ("practice4.py", [(["19.99", "8"], "Total: $21.59"), (["5", "0"], "Total: $5.00")]),
]


def run_program(filename, inputs):
    """Run a program, typing each of the inputs, and return what it printed."""
    typed = "".join(str(value) + "\n" for value in inputs)
    result = subprocess.run(
        [sys.executable, os.path.join(HERE, filename)],
        input=typed, capture_output=True, text=True, timeout=10,
    )
    return result.stdout + result.stderr


def check(number, filename, cases):
    """Check one program against a list of (inputs, expected text) cases."""
    if not os.path.exists(os.path.join(HERE, filename)):
        print(f"Problem {number}: not started (no file named {filename})")
        return False
    for inputs, expected in cases:
        try:
            output = run_program(filename, inputs)
        except subprocess.TimeoutExpired:
            print(f"Problem {number}: not yet. With the inputs {inputs}, the program did not finish.")
            print("  It may be waiting for more input, or stuck in a loop.")
            return False
        if expected not in output:
            print(f"Problem {number}: not yet. With the inputs {inputs},")
            print(f"  the output should include: {expected}")
            print("  Your program printed:")
            for line in output.strip().splitlines()[-8:]:
                print(f"    {line}")
            return False
    print(f"Problem {number}: passed")
    return True


def main():
    passed = 0
    for number, (filename, cases) in enumerate(PROBLEMS, start=1):
        if check(number, filename, cases):
            passed += 1
    print(f"{passed} of {len(PROBLEMS)} problems passed.")


if __name__ == "__main__":
    main()
