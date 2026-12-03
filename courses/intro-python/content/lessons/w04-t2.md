# Week 4: Parameters and return values

**Introduction to Programming in Python** · Functions and data

The functions in the last lesson printed things. That is useful, but most functions in real programs work more like a calculator than a loudspeaker: you hand them some values, and they hand back an answer that the rest of the program can use. This lesson shows how to get a value back from a function with `return`, and why that is usually better than printing.

## return

A `return` statement ends the function and sends a value back to wherever the function was called.

```python
def area(width, height):
    return width * height

print(area(3, 4))
```

```text
12
```

The call `area(3, 4)` is an expression, just like `3 * 4`, and its value is whatever the function returns. That means you can use it anywhere you could use a number: in a calculation, in an `if` condition, or stored in a variable.

```python
room = area(12, 10) + area(8, 6)
print(room)
```

```text
168
```

## Parameters, in more detail

A function can have any number of parameters, separated by commas. Arguments are matched to parameters by position: in `area(12, 10)`, `width` gets 12 and `height` gets 10. Passing the wrong number of arguments is an error.

```text
TypeError: area() missing 1 required positional argument: 'height'
```

You can also name the parameters in the call. These **keyword arguments** can come in any order, and they make a call with several numbers easier to read.

```python
area(height=10, width=12)
```

## return versus print

Beginners often write functions that print their answer instead of returning it. Here is the difference.

```python
def show_area(width, height):
    print(width * height)

result = show_area(3, 4)
print(result)
```

```text
12
None
```

The first line, `12`, was printed **inside** the function. But the function did not return anything, so the call's value is `None`, Python's special value meaning "nothing here". The answer appeared on the screen, and then it was gone: the program cannot add it to anything or compare it with anything.

A good rule: **a function that calculates something should return it, and let the caller decide whether to print it.** Keep printing and input in one place, usually the main part of the program, and keep the calculations in functions that return values. You will see this week why this makes functions so much easier to test.

## Returning early

`return` ends the function immediately, so a function can have several returns, one for each case.

```python
def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

print(letter_grade(85))
```

```text
B
```

Make sure every path through the function reaches a `return`. If one branch forgets, the function quietly returns `None` for those inputs, which tends to cause a confusing error somewhere else.

A function can also return a Boolean, which makes it read well inside an `if`.

```python
def is_even(n):
    return n % 2 == 0

if is_even(10):
    print("Even!")
```

## Default values

A parameter can be given a **default value**, which is used when the call leaves that argument out.

```python
def add_tip(bill, percent=18):
    return bill * (1 + percent / 100)

print(f"{add_tip(50):.2f}")
print(f"{add_tip(50, 25):.2f}")
```

```text
59.00
62.50
```

Parameters with defaults must come after those without. You have already used a default without knowing it: `print()` has a parameter `end` whose default is a new line, which is why `print(x, end="\t")` worked in Week 3.

## Exercise: temperature conversion

Write a function `c_to_f(celsius)` that returns the temperature in degrees Fahrenheit, using F = C × 9/5 + 32. Do not print inside the function. Then call it for 100, -40, and 37, and print the results. They should be 212.0, -40.0, and about 98.6.

:::solution Show a sample solution
```python
def c_to_f(celsius):
    return celsius * 9 / 5 + 32

print(c_to_f(100))
print(c_to_f(-40))
print(c_to_f(37))
```
:::

## Exercise: fix the function

This function should return the larger of two numbers, but `print(larger(3, 8) + 1)` crashes with `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`. Why, and how do you fix it?

```python
def larger(a, b):
    if a > b:
        print(a)
    else:
        print(b)
```

:::solution Show the fix
The function prints the larger number but returns nothing, so the call's value is `None`, and `None + 1` is an error. Replace both `print` calls with `return`:

```python
def larger(a, b):
    if a > b:
        return a
    else:
        return b
```
:::

## Key terms

- **Return value**: The value a function sends back to the place it was called, using `return`.
- **None**: Python's value meaning "nothing", returned by a function that has no `return` statement.
- **Keyword argument**: An argument passed by naming its parameter, as in `area(width=3, height=4)`.
- **Default value**: A value given to a parameter in the `def` line, used when the call leaves that argument out.
