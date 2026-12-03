# Week 5: Lists

**Introduction to Programming in Python** · Functions and data

Every variable so far has held one value: one score, one price, one name. But real programs work with collections: all the scores in a class, every item in a shopping cart, the lines of a file. A **list** holds any number of values, in order, under a single name. Lists are the most used data structure in Python, and this week you will use them in nearly every program.

## Making a list

A list is written as values separated by commas, inside square brackets.

```python
colors = ["red", "green", "blue"]
scores = [88, 92.5, 79]
empty = []
print(colors)
```

```text
['red', 'green', 'blue']
```

Each value in a list is called an **item** or **element**. A list can hold any type of value, and can even mix types, though in practice a list usually holds one kind of thing. `len()` gives the number of items, just as it gives the number of characters in a string.

```python
print(len(colors))
print(len(empty))
```

```text
3
0
```

## Indexing

Each item has a position, called its **index**. As with `range()`, counting starts at 0. You get an item by putting its index in square brackets after the list.

```python
colors = ["red", "green", "blue"]
print(colors[0])
print(colors[2])
```

```text
red
blue
```

Negative indexes count from the end: `colors[-1]` is the last item, `colors[-2]` the second to last. This saves you from writing `colors[len(colors) - 1]`.

Asking for an index that does not exist is an error. The list above has indexes 0, 1, and 2, so `colors[3]` stops the program with

```text
IndexError: list index out of range
```

When you see this error, the usual cause is an off-by-one mistake: a list of 3 items has no item 3.

## Changing a list

Unlike numbers and strings, a list can be changed after it is created. Lists are **mutable**. You can replace an item by assigning to its index.

```python
colors[0] = "purple"
print(colors)
```

```text
['purple', 'green', 'blue']
```

Lists also have **methods**, functions that belong to the list and are called with a dot after its name. These are the ones you will use most.

| Method | What it does | Example |
|---|---|---|
| `append(x)` | Add `x` to the end | `colors.append("yellow")` |
| `insert(i, x)` | Insert `x` at index `i`, moving later items along | `colors.insert(1, "orange")` |
| `remove(x)` | Remove the first item equal to `x` | `colors.remove("green")` |
| `pop()` | Remove the last item and return it | `last = colors.pop()` |
| `sort()` | Sort the list in place, smallest first | `scores.sort()` |

```python
colors = ["red", "green", "blue"]
colors.append("yellow")
colors.insert(1, "orange")
colors.remove("green")
print(colors)
```

```text
['red', 'orange', 'blue', 'yellow']
```

`append` is by far the most common. A very frequent pattern is to start with an empty list and append to it in a loop, which you will see in the next lesson.

## Checking for an item

The `in` operator, which you used with strings, also works with lists.

```python
if "blue" in colors:
    print("We have blue.")
```

`remove(x)` raises a `ValueError` if `x` is not in the list, so it is common to check with `in` first.

## Slicing

A **slice** gets part of a list as a new list. `nums[start:stop]` gives the items from index `start` up to, but not including, `stop`, the same rule as `range()`. Leave out `start` to begin at the start, or `stop` to go to the end.

```python
nums = [5, 3, 9, 1, 7]
print(nums[1:3])
print(nums[:2])
print(nums[2:])
```

```text
[3, 9]
[5, 3]
[9, 1, 7]
```

## Sorting

There are two ways to sort. The `sort()` method changes the list itself. The `sorted()` function returns a new sorted list and leaves the original alone.

```python
nums = [5, 3, 9, 1, 7]
print(sorted(nums))
print(nums)
```

```text
[1, 3, 5, 7, 9]
[5, 3, 9, 1, 7]
```

Use `sorted()` when you still need the original order. A common mistake is to write `nums = nums.sort()`. The `sort()` method changes the list and returns `None`, so this leaves `nums` set to `None`.

## Useful built-in functions

Python has built-in functions for the most common questions about a list of numbers.

```python
nums = [5, 3, 9, 1, 7]
print(sum(nums), min(nums), max(nums))
```

```text
25 1 9
```

`min()` and `max()` of an empty list are errors, and so is dividing `sum()` by `len()` of an empty list, so check for an empty list before you use them.

## Exercise: a to-do list

Write `todo.py`, which starts with an empty list named `tasks`. Use a `while` loop to ask the user for a task, appending each one to `tasks`, until the user presses Enter without typing anything. Then print how many tasks there are, the first one, and the last one.

:::solution Show a sample solution
```python
tasks = []
task = input("Task (Enter to finish): ")
while task != "":
    tasks.append(task)
    task = input("Task (Enter to finish): ")

print(f"You have {len(tasks)} tasks.")
if len(tasks) > 0:
    print(f"First: {tasks[0]}")
    print(f"Last: {tasks[-1]}")
```
The `if` avoids an `IndexError` when the user enters no tasks at all.
:::

## Key terms

- **List**: An ordered collection of values, written in square brackets, that can be changed after it is created.
- **Item**: One value in a list, also called an element.
- **Index**: The position of an item in a list, counting from 0. Negative indexes count from the end.
- **Mutable**: Able to be changed after it is created. Lists are mutable; numbers and strings are not.
- **Method**: A function that belongs to a value and is called with a dot, such as `colors.append("red")`.
- **Slice**: Part of a list or string, written `[start:stop]`, which includes `start` but not `stop`.
