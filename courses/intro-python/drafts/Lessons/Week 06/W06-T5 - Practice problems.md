# Week 6: Practice problems

**Introduction to Programming in Python** · Functions and data

These four short problems give you more practice with this week's Python. Each one asks for one function that works with a dictionary, a tuple, or a set, and most take only a few lines. They are meant to be quick: if a lab is a full workout, these are the warm-up.

## How to check your answers

Write all four answers in one file named `practice.py`, in your `cosc-python-week6` repository, using the exact names given below. Your repository also has a file named `check_week6.py`, which calls your functions and compares the results with the right answers. Run it in the terminal whenever you like.

```bash
python check_week6.py
```

```text
Problem 1: passed
Problem 2: not yet. low_stock(stock, 5) should give ['caps', 'pens'], but gave ['pens', 'caps']
Problem 3: not started (practice.py has no shortest_and_longest)
Problem 4: not started (practice.py has no count_different)
1 of 4 problems passed.
```

The checker looks at what your functions **return**, so they should not print or call `input()`. Give each one a docstring. Problems 3 and 4 use the tuples and sets from this week's second lesson. If `check_week6.py` is missing from your repository, [download it here](/files/check_week6.py) and drag it into the Explorer.

Try each problem before you open its sample solution. Commit `practice.py` as you finish each one.

> **Instructor note**: Practice problems were added on 2027-01-02. The check file is `content/files/check_week6.py`, and the starter repository for this week should include a copy. It prints a pass count but reports nothing to Canvas, so whether these count toward a grade, and how, is not decided.

## Problem 1: an order total

Write `order_total(order, prices)`. `order` is a list of item names, and `prices` is a dictionary that maps each item name to its price. Return the total price of the order. For example, with `prices = {"coffee": 3.50, "bagel": 2.25}`, `order_total(["coffee", "bagel", "coffee"], prices)` returns `9.25`.

:::solution Show a sample solution
```python
def order_total(order, prices):
    """Return the total price of the items in the list order."""
    total = 0
    for item in order:
        total += prices[item]
    return total
```
:::

## Problem 2: low stock

Write `low_stock(stock, minimum)`. `stock` is a dictionary that maps each item to the number in stock. Return a list, in alphabetical order, of the items with fewer than `minimum` in stock. For example, `low_stock({"pens": 2, "mugs": 12, "caps": 0}, 5)` returns `["caps", "pens"]`.

:::solution Show a sample solution
```python
def low_stock(stock, minimum):
    """Return a sorted list of the items with fewer than minimum in stock."""
    low = []
    for item, count in stock.items():
        if count < minimum:
            low.append(item)
    return sorted(low)
```
:::

## Problem 3: shortest and longest

Write `shortest_and_longest(words)`, which takes a list of at least one word and returns two values, as a tuple: the shortest word and the longest word. If two words tie, use the one that comes first in the list. For example, `shortest_and_longest(["pear", "fig", "banana"])` returns `("fig", "banana")`.

:::solution Show a sample solution
```python
def shortest_and_longest(words):
    """Return the shortest and the longest word in words, as a tuple."""
    shortest = words[0]
    longest = words[0]
    for word in words:
        if len(word) < len(shortest):
            shortest = word
        if len(word) > len(longest):
            longest = word
    return shortest, longest
```
The comma in the `return` statement makes the tuple.
:::

## Problem 4: different words

Write `count_different(words)`, which returns how many different words are in a list. For example, `count_different(["the", "cat", "saw", "the", "cat"])` returns `3`.

:::solution Show a sample solution
```python
def count_different(words):
    """Return how many different words are in the list words."""
    return len(set(words))
```
:::
