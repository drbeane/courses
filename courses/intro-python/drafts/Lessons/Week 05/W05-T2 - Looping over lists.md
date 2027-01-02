# Week 5: Looping over lists

**Introduction to Programming in Python** · Functions and data

A list is only useful if you can do something with every item in it, and that is what `for` loops were made for. In Week 3 you looped over the characters of a string and the numbers from `range()`. Looping over a list works the same way, and every loop pattern you learned then, counting, totals, largest and smallest, searching, works on lists too. This lesson also shows how to build a new list from an old one, and how to pass lists to functions. It ends the first of these with a brief look at list comprehensions, a shortcut you will meet in other people's code.

## for and lists

A `for` loop runs its body once for each item in a list, in order.

```python
scores = [88, 92.5, 79, 64, 95]
for score in scores:
    print(score)
```

```text
88
92.5
79
64
95
```

Name the loop variable as the singular of the list's name, like `score` in `scores` or `name` in `names`. Then `for score in scores` reads almost like English.

## The old patterns, with lists

The loop patterns from Week 3 carry straight over. Here is the accumulator, finding the total and average.

```python
total = 0
for score in scores:
    total += score
print(total / len(scores))
```

```text
83.7
```

For this particular job, Python's built-ins are shorter: `sum(scores) / len(scores)` gives the same answer. Counting and searching have no built-in, so you write the loop.

```python
count = 0
for score in scores:
    if score >= 90:
        count += 1
print(count)
```

```text
2
```

## Building a new list

A very common pattern is to start with an empty list and append to it inside a loop. This **filters** a list, keeping only the items that pass a test.

```python
passing = []
for score in scores:
    if score >= 70:
        passing.append(score)
print(passing)
```

```text
[88, 92.5, 79, 95]
```

And this **transforms** a list, making a new item from each old one.

```python
prices = [19.99, 5.25, 12.00]
with_tax = []
for price in prices:
    with_tax.append(round(price * 1.08, 2))
print(with_tax)
```

```text
[21.59, 5.67, 12.96]
```

Both follow the same before, inside, after shape as the other patterns. Before: an empty list. Inside: `append` when appropriate. After: the new list holds the result.

## A shortcut: list comprehensions

Filtering and transforming are so common that Python has a shorter way to write them, called a **list comprehension**. A comprehension builds a new list in a single line, by putting the loop inside the square brackets. The transform loop above becomes the line below.

```python
with_tax = [round(price * 1.08, 2) for price in prices]
```

Read it from the middle: "for each `price` in `prices`, put `round(price * 1.08, 2)` in the new list". Adding an `if` at the end filters, so this line builds the same `passing` list as the filter loop.

```python
passing = [score for score in scores if score >= 70]
```

A comprehension does nothing that the loop does not do. You will see comprehensions often in other people's Python, so it is worth being able to read one. In this course, you may write either form, and nothing is graded on whether you use comprehensions. When a comprehension gets hard to read, the loop is the better choice.

## Positions as well as items

Sometimes you need each item's position as well as its value, for example to number a list. `enumerate()` gives you both. Each time around, it hands you an index and an item.

```python
names = ["Ada", "Grace", "Alan"]
for i, name in enumerate(names, start=1):
    print(f"{i}. {name}")
```

```text
1. Ada
2. Grace
3. Alan
```

Without `start=1`, the count begins at 0. You may also see `for i in range(len(names)):`, followed by `names[i]` in the body. That works too, and you need it when you want to **change** the items, because assigning to the loop variable does not change the list.

```python
nums = [1, 2, 3]
for n in nums:
    n = n * 2           # Changes n, not the list
print(nums)

for i in range(len(nums)):
    nums[i] = nums[i] * 2
print(nums)
```

```text
[1, 2, 3]
[2, 4, 6]
```

## Lists and functions

A list can be passed to a function like any other value, and a function can return one. This is where lists and functions come together: a function that takes a list and returns a single answer, or a new list, is easy to understand and easy to check.

```python
def average(nums):
    """Return the average of a list of numbers, or 0 for an empty list."""
    if len(nums) == 0:
        return 0
    return sum(nums) / len(nums)


def count_above(nums, cutoff):
    """Return how many numbers in nums are greater than cutoff."""
    count = 0
    for n in nums:
        if n > cutoff:
            count += 1
    return count


print(average(scores))
print(count_above(scores, 90))
```

```text
83.7
2
```

Notice the docstring of `average` says what happens with an empty list. Deciding that, and writing it down, is part of designing the function.

One warning: because lists are mutable, a function that calls `append`, `remove`, or `sort` on a list it was given changes the caller's list too. Unless that is the function's whole purpose, build and return a new list instead, as the filter and transform patterns above do.

## Exercise: above average

Write a function `above_average(nums)` that returns a new list of the numbers in `nums` that are greater than the average of `nums`. Use the `average` function above. For `[88, 92.5, 79, 64, 95]`, it should return `[88, 92.5, 95]`.

:::solution Show a sample solution
```python
def above_average(nums):
    """Return a new list of the numbers in nums that are above their average."""
    avg = average(nums)
    result = []
    for n in nums:
        if n > avg:
            result.append(n)
    return result


assert above_average([88, 92.5, 79, 64, 95]) == [88, 92.5, 95]
assert above_average([]) == []
```
Working out the average once, before the loop, is faster than calling `average(nums)` inside it on every iteration.
:::

## Key terms

- **Filter**: A loop pattern that builds a new list from the items of another list that pass a test.
- **Transform**: A loop pattern that builds a new list by changing each item of another list.
- **List comprehension**: A one-line way to build a new list from another, such as `[n * 2 for n in nums]`.
- **enumerate()**: A function used in a `for` loop that gives each item's position as well as the item.
