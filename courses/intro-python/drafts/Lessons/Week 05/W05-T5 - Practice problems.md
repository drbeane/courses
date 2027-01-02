# Week 5: Practice problems

**Introduction to Programming in Python** · Functions and data

These four short problems give you more practice with this week's Python. Each one asks for one function that works with a list or a string, and most take only a few lines. They are meant to be quick: if a lab is a full workout, these are the warm-up.

## How to check your answers

Write all four answers in one file named `practice.py`, in your `cosc-python-week5` repository, using the exact names given below. Your repository also has a file named `check_week5.py`, which calls your functions and compares the results with the right answers. Run it in the terminal whenever you like.

```bash
python check_week5.py
```

```text
Problem 1: passed
Problem 2: not yet. evens([1, 3]) should give [], but gave None
Problem 3: not started (practice.py has no reverse_words)
Problem 4: not started (practice.py has no largest_gap)
1 of 4 problems passed.
```

The checker looks at what your functions **return**, so they should not print or call `input()`. Give each one a docstring. If `check_week5.py` is missing from your repository, [download it here](/files/check_week5.py) and drag it into the Explorer.

Try each problem before you open its sample solution. Commit `practice.py` as you finish each one.

> **Instructor note**: Practice problems were added on 2027-01-02. The check file is `content/files/check_week5.py`, and the starter repository for this week should include a copy. It prints a pass count but reports nothing to Canvas, so whether these count toward a grade, and how, is not decided.

## Problem 1: long words

Write `count_long(words, length)`, which takes a list of strings and returns how many of them have more than `length` characters. For example, `count_long(["a", "tree", "sky", "house"], 3)` returns `2`.

:::solution Show a sample solution
```python
def count_long(words, length):
    """Return how many of the words have more than length letters."""
    count = 0
    for word in words:
        if len(word) > length:
            count += 1
    return count
```
:::

## Problem 2: even numbers

Write `evens(nums)`, which returns a new list of the even numbers in `nums`, in the same order. For example, `evens([4, 7, 10, 1, 6])` returns `[4, 10, 6]`. The list you are given should not be changed.

:::solution Show a sample solution
```python
def evens(nums):
    """Return a new list of the even numbers in nums."""
    return [n for n in nums if n % 2 == 0]
```
This solution uses a list comprehension. The filter loop, with an empty list and `append`, is just as good.
:::

## Problem 3: words in reverse

Write `reverse_words(text)`, which returns the words of `text` in the opposite order, separated by single spaces. For example, `reverse_words("one two three")` returns `"three two one"`.

:::solution Show a sample solution
```python
def reverse_words(text):
    """Return text with its words in the opposite order."""
    words = text.split()
    return " ".join(words[::-1])
```
The slice `[::-1]` gives a reversed copy of the list of words.
:::

## Problem 4: the largest gap

Write `largest_gap(nums)`, which returns the difference between the largest and smallest numbers in a list. For example, `largest_gap([5, 3, 9, 1, 7])` returns `8`. For a list with fewer than two numbers, return `0`.

:::solution Show a sample solution
```python
def largest_gap(nums):
    """Return the largest number minus the smallest, or 0 for fewer than two numbers."""
    if len(nums) < 2:
        return 0
    return max(nums) - min(nums)
```
:::
