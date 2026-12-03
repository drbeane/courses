# Week 7: Handling errors with try and except

**Introduction to Programming in Python** · Building larger programs

Since Week 1, a user typing `twelve` where your program expected a number has crashed it with a `ValueError`. So far that has been acceptable, because the only user was you. But real programs are used by people who make typos, open files that are not there, and leave fields blank. A program should not fall over when that happens. This lesson shows how to **catch** an error and decide what to do about it, instead of letting it stop the program.

## Exceptions

When Python hits an error while a program is running, it **raises an exception**: an object describing what went wrong, such as a `ValueError` or a `FileNotFoundError`. Every traceback you have read ends with the exception's type and message.

```text
ValueError: invalid literal for int() with base 10: 'twelve'
```

If nothing catches the exception, the program stops and Python prints the traceback. A `try` statement lets you catch it.

## try and except

Put the code that might fail in a `try` block, and what to do if it fails in an `except` block.

```python
text = input("Age: ")
try:
    age = int(text)
    print(f"Next year you will be {age + 1}.")
except ValueError:
    print("That is not a whole number.")
```

Python runs the `try` block. If it finishes without an error, the `except` block is skipped. If a `ValueError` is raised anywhere in the `try` block, Python jumps straight to the `except` block, skipping the rest of the `try` block, and then carries on after the whole statement. The program does not crash.

Always name the exception you expect, as in `except ValueError:`. A bare `except:` catches **every** error, including ones caused by your own bugs, such as a misspelled variable name. It hides the problems you most need to see.

## Asking until the input is valid

The most common use of `try` in a beginner's program is asking again until the user types something valid. Put it in a function, and you can use it in every program you write.

```python
def get_int(prompt):
    """Ask the user for a whole number until they enter one, and return it."""
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print("Please enter a whole number.")
```

```text
Age: twelve
Please enter a whole number.
Age: 12.5
Please enter a whole number.
Age: 12
```

`while True:` is a loop whose condition is always true, so it runs until something inside stops it. Here, that is the `return`, which ends the function, and the loop with it, as soon as `int(text)` succeeds. Compare this with the input-checking loops from Week 3, which had to ask once before the loop and again at the end of it.

## Catching other errors

Each kind of problem has its own exception type. These are the ones you will meet most often.

| Exception | Typical cause |
|---|---|
| `ValueError` | Converting a string that is not a number, like `int("twelve")` or `float("")` |
| `ZeroDivisionError` | Dividing by zero |
| `FileNotFoundError` | Opening a file that does not exist |
| `KeyError` | Looking up a key that is not in a dictionary |
| `IndexError` | Using an index past the end of a list |
| `TypeError` | Using a value of the wrong type, like `"3" + 4` |

A missing file is the classic case for `try`, since nothing in your code can prevent it.

```python
filename = input("File to read: ")
try:
    with open(filename) as file:
        text = file.read()
except FileNotFoundError:
    print(f"Could not find {filename}.")
```

## When not to use try

`try` is for problems you cannot prevent: what a user types, whether a file exists, whether a network is up. It is not a way to hide bugs. If your own code divides by zero because a list was empty, the fix is an `if` that checks for the empty list, as you did in Week 5, not a `try` that pretends it did not happen. A good question to ask is: "Could I have checked this in advance?" If yes, check it.

Keep `try` blocks short, too. Wrap only the line that can fail, so that you do not accidentally catch an error from somewhere you did not expect.

## Raising your own exceptions

Your own functions can raise exceptions, with `raise`, when they are given an argument they cannot work with.

```python
def check_age(age):
    """Return age, or raise ValueError if it is negative."""
    if age < 0:
        raise ValueError("age cannot be negative")
    return age
```

Raising an exception is better than returning a strange value like -1 or `None`, which the caller might not notice. An exception cannot be ignored: either something catches it or the program stops with a clear message. You can get the message with `as`:

```python
try:
    check_age(-3)
except ValueError as err:
    print(f"Error: {err}")
```

```text
Error: age cannot be negative
```

## Testing that a function raises

pytest can check that a function raises an exception when it should. Import `pytest` at the top of the test file, and put the call inside `with pytest.raises(...)`.

```python
import pytest
from ages import check_age


def test_negative_age_raises():
    with pytest.raises(ValueError):
        check_age(-3)
```

The test passes if `check_age(-3)` raises a `ValueError`, and fails if it does not. That is how you test the "what happens with bad input" part of a specification.

## Exercise: a safe average

Write a program that asks for the name of a file containing one number per line, and prints their average. It should print a friendly message, rather than crashing, if the file does not exist. It should also skip any line that is not a number, printing a message such as `Skipping line 3: 'n/a'`.

:::solution Show a sample solution
```python
def main():
    filename = input("File of numbers: ")
    try:
        with open(filename) as file:
            lines = file.read().splitlines()
    except FileNotFoundError:
        print(f"Could not find {filename}.")
        return

    numbers = []
    for number, line in enumerate(lines, start=1):
        try:
            numbers.append(float(line))
        except ValueError:
            print(f"Skipping line {number}: {line!r}")

    if len(numbers) == 0:
        print("No numbers found.")
    else:
        print(f"Average: {sum(numbers) / len(numbers):.2f}")


if __name__ == "__main__":
    main()
```
The `!r` in `{line!r}` shows the string with quotes around it, so that an empty line shows up as `''` instead of as nothing at all. Notice the empty-list check is an `if`, not a `try`: it could be checked in advance.
:::

## Key terms

- **Exception**: An object Python creates when an error happens while a program runs, such as a `ValueError`.
- **Raise**: To signal an error by creating an exception, either by Python itself or with a `raise` statement.
- **try statement**: A statement that runs a block of code and, if a named exception is raised, runs an `except` block instead of stopping the program.
- **Catch**: To handle an exception with an `except` block, so that the program can continue.
- **pytest.raises**: A pytest tool for checking that a piece of code raises a particular exception.
