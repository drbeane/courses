# Week 6: Dictionaries

**Introduction to Programming in Python** · Functions and data

A list keeps items in order, and you find an item by its position. But often position is not what you care about. You want the price of a coffee, the phone number for a name, or the number of times a word appears. A **dictionary** stores pairs of values, each a **key** and its **value**, and lets you look up a value by its key. Together with lists, dictionaries can represent almost any data a program needs.

## Making a dictionary

A dictionary is written in curly braces, as `key: value` pairs separated by commas.

```python
menu = {"coffee": 3.50, "bagel": 2.25, "juice": 4.00}
print(menu)
```

```text
{'coffee': 3.5, 'bagel': 2.25, 'juice': 4.0}
```

The keys here are strings and the values are floats. Keys are usually strings or numbers, and each key can appear only once. Values can be anything, including lists. An empty dictionary is `{}`, and `len()` gives the number of pairs.

## Looking things up

To get a value, put its key in square brackets, just as you would put an index after a list.

```python
print(menu["bagel"])
```

```text
2.25
```

Asking for a key that is not there is an error.

```python
menu["muffin"]
```

```text
KeyError: 'muffin'
```

There are two ways to avoid this. Check first with `in`, which for a dictionary checks the keys. Or use the `get()` method, which returns `None`, or a default you choose, instead of raising an error.

```python
print("tea" in menu)
print(menu.get("tea"))
print(menu.get("tea", 0))
```

```text
False
None
0
```

## Adding, changing, and removing

Assigning to a key adds the pair if the key is new, or replaces the value if the key is already there. `del` removes a pair.

```python
menu["muffin"] = 3.00     # New key: adds a pair
menu["coffee"] = 3.75     # Existing key: changes its value
del menu["juice"]
print(menu)
```

```text
{'coffee': 3.75, 'bagel': 2.25, 'muffin': 3.0}
```

Like lists, dictionaries are mutable, and the same warning applies to functions that change a dictionary they were given.

## Looping over a dictionary

A `for` loop over a dictionary gives you its keys, in the order they were added. To get the keys and values together, loop over `items()`.

```python
for item, price in menu.items():
    print(f"{item}: ${price:.2f}")
```

```text
coffee: $3.75
bagel: $2.25
muffin: $3.00
```

To loop in alphabetical order, use `sorted(menu)`, which returns a sorted list of the keys.

## Lists and dictionaries together

Lists and dictionaries are often used together. Here a list of what was ordered is totaled using the prices in the dictionary.

```python
order = ["coffee", "bagel", "coffee"]
total = 0
for item in order:
    total += menu[item]
print(f"Total: ${total:.2f}")
```

```text
Total: $9.75
```

A dictionary's values can be lists, too, such as each student's quiz scores: `{"Ada": [88, 92], "Alan": [79, 85]}`. Then `grades["Ada"].append(95)` adds a score for Ada.

## Counting with a dictionary

One of the most useful patterns in programming is counting how many times each thing appears. It is the counting pattern from Week 3, with a separate counter for every key.

```python
def count_letters(word):
    """Return a dictionary mapping each letter of word to how often it appears."""
    counts = {}
    for letter in word:
        counts[letter] = counts.get(letter, 0) + 1
    return counts


print(count_letters("mississippi"))
```

```text
{'m': 1, 'i': 4, 's': 4, 'p': 2}
```

The line `counts[letter] = counts.get(letter, 0) + 1` does all the work. The first time a letter is seen, `get` returns the default 0, so its count becomes 1. After that, `get` returns its current count, which goes up by 1. Without `get`, you would need an `if` to check whether the letter is already a key.

## List or dictionary?

- Use a **list** when the order matters, or the items are all the same kind of thing and you will mostly go through them one after another: the scores in a class, the lines of a file.
- Use a **dictionary** when you will look things up by a name or label: prices by item, phone numbers by person, counts by word.

## Exercise: phone book

Write `phones.py` with a dictionary of three names and phone numbers, stored as strings. Use a `while` loop to ask for a name until the user presses Enter without typing anything. For each name, print the number, or `No number for <name>.` if the name is not in the dictionary.

:::solution Show a sample solution
```python
phones = {"Ada": "555-0101", "Grace": "555-0199", "Alan": "555-0142"}

name = input("Name (Enter to quit): ")
while name != "":
    if name in phones:
        print(phones[name])
    else:
        print(f"No number for {name}.")
    name = input("Name (Enter to quit): ")
```
Phone numbers are strings, not ints, because you never do arithmetic on them and they can contain dashes and leading zeros.
:::

## Exercise: most common letter

Write a function `most_common(counts)` that takes a dictionary like the one `count_letters` returns and returns the key with the largest count. If two keys tie, either is fine. Hint: this is the largest-value pattern from Week 3, looping over the keys.

:::solution Show a sample solution
```python
def most_common(counts):
    """Return the key in counts with the largest value, or None if counts is empty."""
    best = None
    for key in counts:
        if best is None or counts[key] > counts[best]:
            best = key
    return best


assert most_common({"m": 1, "i": 4, "p": 2}) == "i"
assert most_common({}) is None
```
Starting with `best = None` and checking `best is None` makes the first key the starting value, the same idea as reading the first temperature before the loop in Week 3.
:::

## Key terms

- **Dictionary**: A collection of key-value pairs, written in curly braces, in which each value is looked up by its key.
- **Key**: The part of a pair used to look up a value. Each key in a dictionary is unique.
- **Value**: The data stored with a key in a dictionary.
- **KeyError**: The error raised when a program asks a dictionary for a key it does not have.
- **get()**: A dictionary method that returns the value for a key, or a default if the key is missing.
