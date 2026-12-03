# Week 7: Modules and imports

**Introduction to Programming in Python** · Building larger programs

Your programs have grown from a few lines to a few dozen, with several functions and a test file. Real programs run to thousands of lines, and nobody puts them in one file. They are split into **modules**: files of related functions that other files can **import**. You have imported your own functions into test files since Week 5. This lesson explains how that works, introduces some of the modules that come with Python, and finally explains the `if __name__ == "__main__":` line you have been writing since Week 4.

## A module is a file

Every Python file is a module, and its name is the file name without `.py`. When one file says `import geometry`, Python finds `geometry.py` in the same folder, runs it from top to bottom, and makes everything it defined available under the name `geometry`.

```python
# geometry.py: functions for shapes
import math


def circle_area(radius):
    """Return the area of a circle with the given radius."""
    return math.pi * radius ** 2
```

```python
# main.py
import geometry

print(round(geometry.circle_area(2), 2))
```

```text
12.57
```

Splitting a program this way keeps each file small and focused, and lets several programs share the same functions without copying them.

## Ways to import

There are three common forms.

| Form | Then you write | Use it when |
|---|---|---|
| `import math` | `math.sqrt(16)` | Usually. The module name shows where each function came from. |
| `from math import sqrt` | `sqrt(16)` | You use one or two functions a lot, as in a test file. |
| `import statistics as stats` | `stats.mean(scores)` | The module name is long. |

Put all your imports at the top of the file, after the header comment. Avoid `from math import *`, which imports everything at once. It makes it impossible to tell where a name came from, and it can quietly replace one of your own functions with one of the module's.

## The standard library

Python comes with hundreds of modules, together called the **standard library**. You do not need to install anything to use them. A few you will find useful right away:

```python
import math

print(math.sqrt(16))
print(math.ceil(4.2), math.floor(4.8))
print(round(math.pi, 4))
```

```text
4.0
5 4
3.1416
```

```python
import statistics

scores = [88, 92.5, 79]
print(statistics.mean(scores), statistics.median(scores))
```

```text
86.5 88
```

```python
import random

roll = random.randint(1, 6)                         # A whole number from 1 to 6
move = random.choice(["rock", "paper", "scissors"])  # A random item from a list
```

Others to know about: `datetime` for dates and times, `csv` for spreadsheet files, and `os` and `pathlib` for working with files and folders. Before writing a function to do something common, it is worth searching to see whether the standard library already has one. It usually does, and it has been tested far more thoroughly than anything you or I will write this week.

Modules that do not come with Python, like pytest, are installed with `pip`, from the Python Package Index. You will meet more of them in later courses.

Two errors you may see: `ModuleNotFoundError: No module named 'maths'` means Python could not find a module with that name (check the spelling, and that your own module is in the same folder). `AttributeError: module 'math' has no attribute 'squareroot'` means the module exists, but has nothing by that name.

## What `__name__` means

Python gives every module a variable called `__name__`. When you **run** a file, its `__name__` is set to `"__main__"`. When a file is **imported**, its `__name__` is set to the module's name. Add this line to the bottom of `geometry.py` to see it:

```python
print(f"__name__ is {__name__}")
```

Running `python geometry.py` prints `__name__ is __main__`. Running `main.py`, which imports `geometry`, prints `__name__ is geometry`.

Now the familiar lines make sense.

```python
if __name__ == "__main__":
    main()
```

They mean "call `main()` only if this file is being run, not imported." When you run `python words.py`, the program starts. When `test_words.py` imports `words`, the functions are defined but `main()` is not called, so the tests run without the program stopping to wait for input. Every file that has a `main()` should end with these two lines.

## Organizing a program

A good way to split a small program is:

- **One module of functions** that do the real work. They take parameters and return values, never use `input()` or `print()`, and have tests.
- **One test file** for that module.
- **A `main()`** that handles input and output, either at the bottom of the functions module or in a short file of its own.

That is the layout you have been using, so the only change for larger programs is that the functions can be split across several modules, each with its own test file.

## Exercise: a dice module

Write a module `dice.py` with a function `roll(sides)` that returns a random whole number from 1 to `sides`, and a function `roll_many(count, sides)` that returns a list of `count` rolls. Then write `game.py`, which imports `dice` and prints the total of five six-sided dice. Run `game.py` a few times.

Since the results are random, how could you test `roll`? Write a test that checks something that is always true of its result.

:::solution Show a sample solution
```python
# dice.py: functions for rolling dice
import random


def roll(sides):
    """Return a random whole number from 1 to sides."""
    return random.randint(1, sides)


def roll_many(count, sides):
    """Return a list of count rolls of a die with the given number of sides."""
    rolls = []
    for _ in range(count):
        rolls.append(roll(sides))
    return rolls
```

```python
# game.py: roll five dice
import dice

rolls = dice.roll_many(5, 6)
print(f"You rolled {rolls}, for a total of {sum(rolls)}.")
```

```python
# test_dice.py
from dice import roll, roll_many


def test_roll_in_range():
    for _ in range(1000):
        result = roll(6)
        assert 1 <= result <= 6


def test_roll_many_length():
    assert len(roll_many(5, 6)) == 5
```
You cannot predict a random result, but you can check its properties: the right range, the right length. Rolling 1,000 times makes it very likely that a mistake like `randint(0, sides)` would show up.
:::

## Key terms

- **Module**: A Python file whose functions and variables can be imported by other files.
- **import**: A statement that makes a module's contents available in another file.
- **Standard library**: The collection of modules that comes with Python, such as `math`, `random`, and `statistics`.
- **`__name__`**: A variable Python sets in every module: `"__main__"` when the file is run, or the module's name when it is imported.
- **pip**: The tool that installs modules that do not come with Python, from the Python Package Index.
