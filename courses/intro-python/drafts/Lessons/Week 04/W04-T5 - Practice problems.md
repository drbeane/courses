# Week 4: Practice problems

**Introduction to Programming in Python** · Functions and data

These four short problems give you more practice with this week's Python. Each one asks for one function that returns a value, and most take only a few lines. They are meant to be quick: if a lab is a full workout, these are the warm-up.

## How to check your answers

Write all four answers in one file named `practice.py`, in your `cosc-python-week4` repository, using the exact names given below. Your repository also has a file named `check_week4.py`, which calls your functions and compares the results with the right answers. Run it in the terminal whenever you like.

```bash
python check_week4.py
```

```text
Problem 1: passed
Problem 2: not yet. is_even(7) should give False, but gave None
Problem 3: not started (practice.py has no count_letter)
Problem 4: not started (practice.py has no sum_to)
1 of 4 problems passed.
```

The checker calls your functions and looks at what they **return**, so a function that prints its answer will not pass. Your functions should not call `input()`. Give each one a docstring. If `check_week4.py` is missing from your repository, [download it here](/files/check_week4.py) and drag it into the Explorer.

Try each problem before you open its sample solution. Commit `practice.py` as you finish each one.

> **Instructor note**: Practice problems were added on 2027-01-02. The check file is `content/files/check_week4.py`, and the starter repository for this week should include a copy. It prints a pass count but reports nothing to Canvas, so whether these count toward a grade, and how, is not decided.

## Problem 1: area of a rectangle

Write `rectangle_area(width, length)`, which returns the area of a rectangle. For example, `rectangle_area(3, 5)` returns `15`.

:::solution Show a sample solution
```python
def rectangle_area(width, length):
    """Return the area of a rectangle."""
    return width * length
```
:::

## Problem 2: even numbers

Write `is_even(number)`, which returns `True` if `number` is even and `False` if it is odd. For example, `is_even(10)` returns `True`.

:::solution Show a sample solution
```python
def is_even(number):
    """Return True if number is even, and False if it is odd."""
    return number % 2 == 0
```
The comparison is already `True` or `False`, so it can be returned directly, without an `if`.
:::

## Problem 3: counting a letter

Write `count_letter(text, letter)`, which returns how many times `letter` appears in `text`. For example, `count_letter("banana", "a")` returns `3`. Use a loop.

:::solution Show a sample solution
```python
def count_letter(text, letter):
    """Return how many times letter appears in text."""
    count = 0
    for character in text:
        if character == letter:
            count += 1
    return count
```
:::

## Problem 4: adding up

Write `sum_to(n)`, which returns the sum of the whole numbers from 1 to `n`. For example, `sum_to(10)` returns `55`, and `sum_to(0)` returns `0`.

:::solution Show a sample solution
```python
def sum_to(n):
    """Return the sum of the whole numbers from 1 to n."""
    total = 0
    for number in range(1, n + 1):
        total += number
    return total
```
:::
