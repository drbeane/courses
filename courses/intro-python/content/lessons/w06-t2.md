# Week 6: Tuples and sets

**Introduction to Programming in Python** · Functions and data

Lists and dictionaries do most of the work in Python programs, but two smaller collections turn up often enough that you should recognize them. A **tuple** is a short, fixed group of values, and a **set** is a collection with no duplicates. This lesson is a brief introduction to both. The aim is for you to read them comfortably and to use them in a few common situations, not to learn every method they have.

## Tuples

A tuple is written as values separated by commas, usually inside parentheses.

```python
point = (3, 4)
birthday = ("Ada", 12, 10)
print(point[0])
print(len(birthday))
```

```text
3
3
```

Indexing, slicing, `len()`, `in`, and `for` loops all work on a tuple exactly as they do on a list. The difference is that a tuple cannot be changed after it is created. Tuples are **immutable**, so there is no `append`, and assigning to an index is an error.

```python
point[0] = 5
```

```text
TypeError: 'tuple' object does not support item assignment
```

That limit is the purpose of a tuple. A list is for a collection that grows, shrinks, or gets sorted, such as the scores in a class. A tuple is for a few values that belong together and whose positions have fixed meanings, such as an x and a y, or a name, a month, and a day.

## Unpacking

You can assign the items of a tuple to separate variables in one line, which is called **unpacking**.

```python
x, y = point
print(x + y)
```

```text
7
```

You have already used tuples and unpacking without the name. Each time around the loop below, `items()` produces a tuple of a key and a value, and `for item, price` unpacks it. `enumerate()` works the same way.

```python
menu = {"coffee": 3.50, "bagel": 2.25}
for item, price in menu.items():
    print(item, price)
```

## Returning two values

The most common place you will write a tuple yourself is a `return` statement. A function can return two results by separating them with a comma, and the caller can unpack them.

```python
def min_and_max(nums):
    """Return the smallest and largest numbers in nums, as a tuple."""
    return min(nums), max(nums)


low, high = min_and_max([5, 3, 9, 1, 7])
print(low, high)
```

```text
1 9
```

The parentheses are optional here. It is the comma that makes a tuple.

## Sets

A set is an unordered collection in which each value appears at most once. It is written in curly braces, like a dictionary without the values.

```python
colors = {"red", "green", "blue", "red"}
print(colors)
print(len(colors))
```

```text
{'green', 'blue', 'red'}
3
```

The second `"red"` was dropped, because a set keeps only one copy of each value. The order in which a set prints can differ from the order you wrote, and from one run to the next, because a set does not keep its items in any order. For the same reason, a set has no indexes, so `colors[0]` is an error.

The most common use of a set is removing duplicates. `set()` turns a list into a set, and `len()` then counts the different values.

```python
words = ["the", "cat", "saw", "the", "other", "cat"]
different = set(words)
print(len(words), len(different))
print(sorted(different))
```

```text
6 4
['cat', 'other', 'saw', 'the']
```

`sorted()` gives a sorted list of a set's items, which is the usual way to print a set in a predictable order.

## Adding to a set and checking membership

A set is mutable. `add()` puts a value in, and adding a value that is already there does nothing. An empty set is written `set()`, because `{}` is an empty dictionary.

```python
seen = set()
seen.add("Ada")
seen.add("Grace")
seen.add("Ada")
print(len(seen))
print("Grace" in seen)
```

```text
2
True
```

Checking `in` on a set is very fast, even when the set holds millions of items, which makes a set a good way to remember what a program has already seen.

## Comparing two sets

Sets can be combined with operators that answer everyday questions about two groups.

```python
monday = {"Ada", "Grace", "Alan"}
tuesday = {"Grace", "Alan", "Edsger"}

print(sorted(monday & tuesday))     # In both
print(sorted(monday | tuesday))     # In either
print(sorted(monday - tuesday))     # In the first but not the second
```

```text
['Alan', 'Grace']
['Ada', 'Alan', 'Edsger', 'Grace']
['Ada']
```

## Which collection?

You now know four collections. The table below lists what each one is for, in the order you learned them.

| Collection | Written | Use it when |
|---|---|---|
| List | `[1, 2, 3]` | The order matters, and the collection will change. |
| Dictionary | `{"a": 1}` | You look values up by a key. |
| Tuple | `(1, 2)` | A few values belong together and will not change. |
| Set | `{1, 2, 3}` | You care only whether a value is present, with no duplicates. |

## Exercise: who was here?

A club keeps a list of everyone who signed in at each of two meetings. Some people signed in twice at the same meeting.

```python
first = ["Ada", "Grace", "Ada", "Alan"]
second = ["Grace", "Edsger", "Grace"]
```

Write a function `attendance(first, second)` that returns two values: the number of different people who came to at least one meeting, and a sorted list of the people who came to both.

:::solution Show a sample solution
```python
def attendance(first, second):
    """Return how many different people came, and a sorted list of who came to both."""
    first_set = set(first)
    second_set = set(second)
    return len(first_set | second_set), sorted(first_set & second_set)


count, both = attendance(["Ada", "Grace", "Ada", "Alan"], ["Grace", "Edsger", "Grace"])
assert count == 4
assert both == ["Grace"]
```
The function returns a tuple, and the caller unpacks it into `count` and `both`.
:::

## Key terms

- **Tuple**: An ordered collection of values, usually written in parentheses, that cannot be changed after it is created.
- **Immutable**: Not able to be changed after it is created. Tuples, strings, and numbers are immutable.
- **Unpacking**: Assigning the items of a tuple to separate variables in one statement, such as `x, y = point`.
- **Set**: An unordered collection of values with no duplicates, written in curly braces.
