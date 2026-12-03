# Week 4: Habit: checking your work with assert

**Introduction to Programming in Python** · Functions and data

So far you have tested your programs by running them, typing some input, and looking at what comes out. That works, but it is slow, and it is easy to skip once a program seems to work. Worse, when you change the program later, you have to type all the tests again to be sure you did not break anything. This week's habit is writing the checks down as code, so that Python can run them for you in an instant, as often as you like.

## assert

An `assert` statement checks that something is true. If it is, nothing happens. If it is not, the program stops with an `AssertionError`.

```python
assert 2 + 2 == 4      # Fine: nothing happens
assert 2 + 2 == 5      # Stops the program
```

```text
Traceback (most recent call last):
  File "/workspaces/cosc-python-week4/check.py", line 2, in <module>
    assert 2 + 2 == 5      # Stops the program
           ^^^^^^^^^^
AssertionError
```

On its own, that is not very exciting. But combined with functions that return values, it gives you a way to state exactly what a function should do, and have Python check it.

## Checking a function

Each check calls the function with some input and compares the result with the answer you worked out yourself. These checks for `letter_grade` from earlier this week each test one case.

```python
def letter_grade(score):
    if score > 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"


assert letter_grade(95) == "A"
assert letter_grade(85) == "B"
assert letter_grade(90) == "A"
```

```text
Traceback (most recent call last):
  File "/workspaces/cosc-python-week4/grades.py", line 13, in <module>
    assert letter_grade(90) == "A"
           ^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```

The first two checks pass. The third fails, and the traceback points straight at it: a score of exactly 90 should be an A, but the function says otherwise. Look at the first condition: `score > 90` should be `score >= 90`. Fix that, run the file again, and if nothing is printed, every check passed.

Silence is the good outcome with `assert`. You can add a message to make a failure easier to understand, after a comma:

```python
assert letter_grade(90) == "A", "90 should be an A"
```

This is the payoff for keeping calculations in functions that return values. You cannot easily `assert` anything about a function that prints its answer, or one that asks for input in the middle.

## Choosing what to check

You cannot check every possible input, so choose a few that are most likely to catch mistakes.

- **Typical cases.** One ordinary input for each kind of result: a B, a C, an F.
- **Boundaries.** Values at the edge between two results, like 90, 80, and 70. Off-by-one mistakes, such as `>` in place of `>=`, live here, and only a boundary check can find them.
- **Special values.** Inputs that might need different handling: 0, a negative number, an empty string.
- **Cases you can check by hand.** Every expected answer has to come from somewhere other than the function itself. Work it out on paper, with a calculator, or from a source you trust. Running the function and copying its output into an `assert` checks nothing.

## Checking floats

You met float rounding in Week 1: `0.1 + 0.2` is `0.30000000000000004`, not `0.3`. That means a check like this fails even though the function is correct.

```python
assert 0.1 + 0.2 == 0.3    # AssertionError
```

The simple fix is to round to as many decimal places as you care about before comparing. For money, that is usually 2.

```python
def add_tip(bill, percent=18):
    return bill * (1 + percent / 100)


assert round(add_tip(50), 2) == 59.00
assert round(add_tip(19.99), 2) == 23.59
assert round(add_tip(100, 0), 2) == 100.00
```

`add_tip(19.99)` is actually `23.588199999999997`, which rounds to `23.59`, the same answer a calculator gives.

## Where to put the checks

For now, put your checks in a function of their own, named `run_checks()`, and call it at the start of `main()`.

```python
def run_checks():
    assert round(add_tip(50), 2) == 59.00
    assert round(add_tip(19.99), 2) == 23.59
    assert round(add_tip(100, 0), 2) == 100.00


def main():
    run_checks()
    bill = float(input("Bill before tip: "))
    print(f"Total: ${add_tip(bill):,.2f}")
```

Now, every time you run the program, the checks run first. If you change `add_tip` and break it, you find out at once. In Week 5 you will move checks like these into a separate test file, run by a tool called pytest, which is how professional programmers do it. The idea is the same: a test is a small piece of code that states what the right answer is.

## Exercise: test a leap year function

Here is `is_leap_year` from the docstring exercise. Write a `run_checks()` function with at least five `assert` checks, including a year divisible by 4, an ordinary year, and both kinds of century year. Then break the function on purpose, for example by deleting `or year % 400 == 0`, and check that one of your asserts catches it.

```python
def is_leap_year(year):
    """Return True if year is a leap year in the Gregorian calendar."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```

:::solution Show sample checks
```python
def run_checks():
    assert is_leap_year(2024)          # Divisible by 4
    assert not is_leap_year(2023)      # Ordinary year
    assert not is_leap_year(1900)      # Century, not divisible by 400
    assert is_leap_year(2000)          # Century divisible by 400
    assert not is_leap_year(2100)      # Another century
```
For a function that returns a Boolean, `assert is_leap_year(2024)` reads more naturally than `assert is_leap_year(2024) == True`. Deleting `or year % 400 == 0` makes the check for 2000 fail.
:::

## Key terms

- **assert**: A statement that stops the program with an `AssertionError` if its condition is false, and does nothing if it is true.
- **Test case**: One input to a function, together with the answer it should give.
- **Boundary case**: A test case at the edge between two kinds of result, such as a score of exactly 90.
- **Regression**: A bug introduced into code that used to work, which re-running old checks can catch.
