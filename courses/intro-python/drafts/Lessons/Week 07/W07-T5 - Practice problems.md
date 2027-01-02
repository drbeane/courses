# Week 7: Practice problems

**Introduction to Programming in Python** · Building larger programs

These four short problems give you more practice with this week's Python. Each one asks for one function that handles or raises an error, or uses a module, and most take only a few lines. They are meant to be quick: if a lab is a full workout, these are the warm-up.

## How to check your answers

Write all four answers in one file named `practice.py`, in your `cosc-python-week7` repository, using the exact names given below. Your repository also has a file named `check_week7.py`, which calls your functions and compares the results with the right answers. Run it in the terminal whenever you like.

```bash
python check_week7.py
```

```text
Problem 1: passed
Problem 2: not yet. to_number('n/a') should give None, but gave 0
Problem 3: not started (practice.py has no check_age)
Problem 4: not started (practice.py has no hypotenuse)
1 of 4 problems passed.
```

The checker looks at what your functions **return**, so they should not print or call `input()`. Give each one a docstring. If `check_week7.py` is missing from your repository, [download it here](/files/check_week7.py) and drag it into the Explorer.

Try each problem before you open its sample solution. Commit `practice.py` as you finish each one.

> **Instructor note**: Practice problems were added on 2027-01-02. The check file is `content/files/check_week7.py`, and the starter repository for this week should include a copy. It prints a pass count but reports nothing to Canvas, so whether these count toward a grade, and how, is not decided.

## Problem 1: text to a number

Write `to_number(text)`, which returns `text` converted to a float. If `text` is not a number, return `None` instead of letting the program crash. For example, `to_number("3.5")` returns `3.5`, and `to_number("n/a")` returns `None`.

:::solution Show a sample solution
```python
def to_number(text):
    """Return text as a float, or None if it is not a number."""
    try:
        return float(text)
    except ValueError:
        return None
```
:::

## Problem 2: safe division

Write `safe_divide(a, b)`, which returns `a / b`, or `None` if `b` is 0. Use `try` and `except` with the right kind of error.

:::solution Show a sample solution
```python
def safe_divide(a, b):
    """Return a divided by b, or None if b is 0."""
    try:
        return a / b
    except ZeroDivisionError:
        return None
```
An `if b == 0` test would also work. The `try` version is practice in naming the exact error to catch.
:::

## Problem 3: checking an age

Write `check_age(age)`, which returns `age` unchanged if it is from 0 to 150. For any other value, it raises a `ValueError` with a message of your choice.

:::solution Show a sample solution
```python
def check_age(age):
    """Return age, or raise a ValueError if it is not from 0 to 150."""
    if age < 0 or age > 150:
        raise ValueError("age must be from 0 to 150")
    return age
```
:::

## Problem 4: a right triangle

Write `hypotenuse(a, b)`, which returns the length of the longest side of a right triangle whose two shorter sides are `a` and `b`. That length is the square root of `a` squared plus `b` squared. Import the `math` module and use `math.sqrt()`. For example, `hypotenuse(3, 4)` returns `5.0`.

:::solution Show a sample solution
```python
import math


def hypotenuse(a, b):
    """Return the longest side of a right triangle whose other sides are a and b."""
    return math.sqrt(a ** 2 + b ** 2)
```
The `import` line goes at the top of `practice.py`.
:::
