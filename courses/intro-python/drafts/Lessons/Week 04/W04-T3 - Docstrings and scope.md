# Week 4: Docstrings and scope

**Introduction to Programming in Python** · Functions and data

A function is a promise: give me these values, and I will hand back that answer. This lesson covers how to write that promise down, with a **docstring**, and how Python keeps each function's variables separate from the rest of the program, which is called **scope**. It ends with a standard layout for a program built from functions, which you will use in every program from now on.

## Docstrings

A **docstring** is a string written as the first line of a function's body. It says what the function does, what it expects, and what it returns. It is written with three double quotes, so it can span several lines.

```python
def add_tip(bill, percent=18):
    """Return the total of a bill after adding a tip.

    bill: the amount before the tip, in dollars.
    percent: the tip as a percent of the bill (default 18).
    """
    return bill * (1 + percent / 100)
```

A docstring is not just a comment. Python keeps it with the function, and tools can show it. Run `help(add_tip)` in the Python shell and you will see your docstring, exactly as `help(print)` shows the one for `print`. In VS Code, hover the mouse over any call to `add_tip` and the docstring pops up.

A good docstring answers the questions someone calling the function would ask:

- **What does it return?** Start with a verb: "Return the total…", "Return True if…".
- **What do the parameters mean?** Especially their units and allowed values. Is `percent` 18 or 0.18?
- **Anything surprising?** Such as what happens when an argument is 0.

It does **not** explain how the function works inside. That is what the code, and the occasional comment, is for. Write the docstring before the body, and you will find it helps you decide what the function should do.

## Local variables

A variable created inside a function is **local** to that function. It exists only while the function runs, and the rest of the program cannot see it.

```python
def make_greeting(name):
    message = f"Hello, {name}!"
    return message

make_greeting("Ada")
print(message)
```

```text
NameError: name 'message' is not defined
```

The variable `message` was created when the function ran and disappeared when it returned. The same is true of parameters: `name` is a local variable too. The only way to get a value out of a function is to `return` it.

This separation is a good thing. Because each function has its own variables, you can use names like `total` or `count` in many functions without them interfering with each other.

```python
x = 10

def change_x():
    x = 5
    return x

print(change_x())
print(x)
```

```text
5
10
```

The `x` inside `change_x` is a new local variable that happens to share a name with the one outside. Assigning to it leaves the outer `x` alone.

## Global variables

A variable created outside any function is **global**. A function can read a global variable, but relying on that makes the function harder to understand, because its answer then depends on something that is not in its parameters. Pass values in as arguments and get results out with `return`. Then you can understand each function by reading it alone.

The one common exception is a **constant**: a value set once and never changed, such as a tax rate. By convention, constants are named in capital letters, like `SALES_TAX = 0.0825`, and placed near the top of the file.

## A layout for programs

From now on, write programs in this order.

```python
# tip.py: work out a restaurant bill with tip
# Your name

DEFAULT_TIP = 18


def add_tip(bill, percent=DEFAULT_TIP):
    """Return the total of a bill after adding a tip."""
    return bill * (1 + percent / 100)


def main():
    bill = float(input("Bill before tip: "))
    total = add_tip(bill)
    print(f"Total: ${total:,.2f}")


if __name__ == "__main__":
    main()
```

1. **A header comment**, as before.
2. **Constants**, if there are any.
3. **Functions** that calculate things. They take parameters and return values, and they do not use `input()` or `print()`.
4. **A function named `main`** that runs the program: it asks for input, calls the other functions, and prints the results.
5. **The two lines at the bottom**, which call `main()`.

The line `if __name__ == "__main__":` looks strange. For now, treat it as a recipe: it means "run `main()` when this file is run as a program". In Week 7 you will learn what it means, and why it lets other files, including test files, use your functions without the program starting up and asking for input. (Two blank lines between functions is the PEP 8 convention, and ruff will remind you about it if you use it.)

## Exercise: write the docstrings

Add a docstring to each of these functions. Then hover over a call to each in VS Code to check that it shows up.

```python
def c_to_f(celsius):
    return celsius * 9 / 5 + 32


def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```

:::solution Show sample docstrings
```python
def c_to_f(celsius):
    """Return a temperature in degrees Fahrenheit.

    celsius: the temperature in degrees Celsius.
    """
    return celsius * 9 / 5 + 32


def is_leap_year(year):
    """Return True if year is a leap year in the Gregorian calendar.

    A year is a leap year if it is divisible by 4, except years
    divisible by 100, which are leap years only if divisible by 400.
    """
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```
:::

## Exercise: reorganize a program

Rewrite last week's `times.py` (or this short version of it) in the layout above, with a function `times_line(n, i)` that **returns** a string like `"7 x 3 = 21"`, and a `main()` that does the input and printing.

```python
n = int(input("Times table for: "))
for i in range(1, 13):
    print(f"{n} x {i} = {n * i}")
```

:::solution Show a sample solution
```python
# times.py: print a times table


def times_line(n, i):
    """Return one line of the times table for n, such as '7 x 3 = 21'."""
    return f"{n} x {i} = {n * i}"


def main():
    n = int(input("Times table for: "))
    for i in range(1, 13):
        print(times_line(n, i))


if __name__ == "__main__":
    main()
```
:::

## Key terms

- **Docstring**: A string at the start of a function's body that describes what the function does, its parameters, and what it returns.
- **Scope**: The part of a program where a variable can be used.
- **Local variable**: A variable created inside a function, which exists only while that function runs.
- **Global variable**: A variable created outside any function.
- **Constant**: A value set once and never changed, named in capital letters by convention.
- **main()**: By convention, the function that runs a program by handling input, calling other functions, and printing the results.
