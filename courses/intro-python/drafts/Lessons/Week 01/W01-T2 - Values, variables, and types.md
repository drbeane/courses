# Week 1: Values, variables, and types

**Introduction to Programming in Python** · Getting started

Programs work with data: prices, names, scores, dates. This lesson introduces the basic kinds of data in Python, the arithmetic you can do with numbers, and variables, which let a program remember a value and use it later.

## Trying things in the Python shell

So far you have written programs in files and run them. Python also has an interactive mode, called the **Python shell**, which is handy for trying things out. Type `python` in the terminal and press Enter. The prompt changes to `>>>`, which means Python is waiting for a line of code. Type an expression and press Enter, and Python shows its value right away.

```text
>>> 7 + 5
12
>>> "data" + "base"
'database'
```

When you are done, type `exit()` and press Enter to get back to the ordinary terminal. Examples in this course that start with `>>>` are meant to be typed in the shell. Examples without it are meant to go in a file.

One difference matters. The shell shows the value of each line automatically, but a program in a file shows only what you `print()`. A file containing just the line `7 + 5` runs without complaint and shows nothing at all.

## Values and types

Every piece of data in Python is a **value**, and every value has a **type**, which says what kind of data it is. You will use four types constantly.

| Type | Name in Python | Examples |
|---|---|---|
| Integer | `int` | `42`, `0`, `-7` |
| Floating-point number | `float` | `3.14`, `0.5`, `-2.0` |
| String | `str` | `"hello"`, `'Maryville'`, `"42"` |
| Boolean | `bool` | `True`, `False` |

An **integer** is a whole number. A **float** is a number with a decimal point, even when the part after the point is zero. A **string** is text, written in either double or single quotes. A **Boolean** is one of the two values `True` or `False`; you will use them a lot in Week 2.

The `type()` function reports the type of a value.

```text
>>> type(42)
<class 'int'>
>>> type(42.0)
<class 'float'>
>>> type("42")
<class 'str'>
```

Notice that `"42"` is a string, not a number. To Python, it is just two characters that happen to be digits.

## Arithmetic

Python can be used as a very capable calculator. The table below lists the arithmetic **operators**.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Addition | `7 + 2` | `9` |
| `-` | Subtraction | `7 - 2` | `5` |
| `*` | Multiplication | `7 * 2` | `14` |
| `/` | Division | `7 / 2` | `3.5` |
| `//` | Floor division (divide, then round down) | `7 // 2` | `3` |
| `%` | Remainder | `7 % 2` | `1` |
| `**` | Exponent (power) | `7 ** 2` | `49` |

A few details are worth knowing.

- The `/` operator always gives a float, even when the division comes out even: `6 / 3` is `2.0`.
- `//` and `%` go together. If 17 students form teams of 5, then `17 // 5` gives 3 full teams and `17 % 5` gives the 2 students left over.
- Python follows the usual order of operations: exponents first, then multiplication and division, then addition and subtraction. Use parentheses when you want a different order, or simply to make your meaning clear. `(2 + 3) * 4` is `20`, while `2 + 3 * 4` is `14`.

Floats are stored in binary, so a few decimal values cannot be stored exactly. This leads to a famous surprise.

```text
>>> 0.1 + 0.2
0.30000000000000004
```

This is not a bug in Python; every programming language does it. In the next lesson, you will see how to round numbers when you display them.

## Variables

A **variable** is a name that refers to a value. You create one with an **assignment statement**, which puts a name on the left of an `=` sign and a value on the right.

```python
price = 4.50
quantity = 3
total = price * quantity
print(total)
```

```text
13.5
```

Python works out the right side first, then attaches the name on the left to the result. Read `total = price * quantity` as "total gets price times quantity", not "total equals price times quantity". The `=` sign in Python is an instruction, not a statement of fact.

That is why the line below makes sense to Python, even though it would be nonsense in algebra.

```python
count = 10
count = count + 1
print(count)
```

```text
11
```

The second line takes the current value of `count`, adds 1, and makes `count` refer to the result. A variable can be **reassigned** as many times as you like, and it always refers to the last value it was given.

Using a variable before it has been assigned is an error. Python stops with an error message whose last line reads:

```text
NameError: name 'score' is not defined
```

Python reads `score` as a name it has never seen. This error also appears when you misspell a variable's name, which is the most common cause by far.

## Naming variables

Variable names must follow a few rules.

- A name can contain letters, digits, and underscores, but cannot start with a digit. `total2` is allowed; `2total` is not.
- Names are case sensitive. `Total` and `total` are two different variables.
- A name cannot be one of Python's **keywords**, such as `if`, `for`, `True`, or `class`.

Beyond the rules, good names are one of the simplest habits that separate clear code from confusing code. Compare these two programs, which do exactly the same thing.

```python
a = 72
b = 1.8
c = a * b + 32
```

```python
temp_celsius = 72
scale_factor = 1.8
temp_fahrenheit = temp_celsius * scale_factor + 32
```

Python does not care which you write. The people reading your code, including your instructor and your future self, care a great deal. Choose names that say what a value means, and write them in **snake case**: lowercase words joined by underscores, as in `temp_celsius`. Snake case is the convention for variable names in Python's style guide, PEP 8.

## Working with strings

The `+` operator joins strings together, which is called **concatenation**, and `*` repeats a string.

```python
first = "Ada"
last = "Lovelace"
full_name = first + " " + last
print(full_name)
print("-" * 12)
```

```text
Ada Lovelace
------------
```

The `len()` function counts the characters in a string, including spaces.

```text
>>> len(full_name)
12
```

## Mixing and converting types

Python will not guess how to combine values of different types. Try `"Week " + 1` in the shell, and the last line of the error message reads:

```text
TypeError: can only concatenate str (not "int") to str
```

Python cannot know whether you meant to do arithmetic or to join text, so it refuses to choose. You can convert a value to another type with the functions `int()`, `float()`, and `str()`.

```text
>>> "Week " + str(1)
'Week 1'
>>> int("42") + 8
50
>>> float("3.5")
3.5
>>> int(3.99)
3
```

Note that `int()` does not round a float. It cuts off everything after the decimal point. And it can only convert strings that look like whole numbers: `int("hello")` and `int("3.5")` are both errors.

Python does mix integers and floats in arithmetic without complaint, and the result is a float: `2 + 0.5` is `2.5`.

## Exercise: minutes and hours

A movie runs 137 minutes. Write a program, `movie.py`, that stores this in a variable named `runtime_minutes`, then uses `//` and `%` to compute `hours` and `minutes`, and prints both. Then change `runtime_minutes` to 95 and run it again. You should not need to change any other line.

:::solution Show a sample solution
```python
runtime_minutes = 137
hours = runtime_minutes // 60
minutes = runtime_minutes % 60
print(hours)
print(minutes)
```

```text
2
17
```
With `runtime_minutes = 95`, the program prints `1` and `35`.
:::

## Exercise: predict, then check

Before running anything, write down what you think each line below produces. Then check your answers in the Python shell. If any answer surprised you, work out why.

```python
10 / 4
10 // 4
2 ** 3 ** 2
"3" * 3
int("7") + int(7.9)
```

:::solution Show the answers
`2.5`, `2`, `512`, `'333'`, and `14`. The third one surprises most people: `**` works from right to left, so `2 ** 3 ** 2` means `2 ** 9`, not `8 ** 2`. When in doubt, use parentheses.
:::

## Key terms

- **Value**: A single piece of data, such as `42` or `"hello"`.
- **Type**: The kind of data a value is, such as `int`, `float`, `str`, or `bool`.
- **Integer**: A whole number, of type `int`.
- **Float**: A number with a decimal point, of type `float`.
- **Boolean**: One of the two values `True` and `False`, of type `bool`.
- **Operator**: A symbol, such as `+` or `%`, that combines values.
- **Variable**: A name that refers to a value, created with an assignment statement.
- **Assignment statement**: A line such as `total = price * quantity`, which computes the right side and gives the result the name on the left.
- **Snake case**: The Python convention for naming variables: lowercase words joined by underscores.
- **Concatenation**: Joining strings end to end with `+`.
- **Python shell**: Python's interactive mode, started by typing `python` in the terminal, which runs one line at a time and shows each result.
