# Week 1: Input and output

**Introduction to Programming in Python** · Getting started

Programs become useful when they can take in information and report back. This lesson covers how a program shows output with `print()`, how to format numbers neatly with f-strings, and how a program asks the user for input with `input()`. By the end, you will be able to write small programs that do a real job.

## More about print()

You have already used `print()` to show one value. It can show several at once, separated by commas, and it puts a space between them.

```python run profile.py
name = "Ada"
age = 36
print("Name:", name, "Age:", age)
```

```text
Name: Ada Age: 36
```

Unlike `+`, the commas work with values of any type, so there is no need to convert `age` to a string first.

Two optional settings change how `print()` behaves. `sep` sets what goes between the values, and `end` sets what goes after the last one. By default, `sep` is a space and `end` starts a new line.

```python run separators.py
print(2026, 12, 2, sep="-")
print("Loading", end="...")
print("done")
```

```text
2026-12-2
Loading...done
```

A `print()` with nothing in the parentheses prints an empty line, which is handy for spacing out output.

## f-strings

Building a sentence out of variables with commas or `+` gets clumsy quickly. An **f-string** is a cleaner way. Put the letter `f` just before the opening quote, then write the text with variables inside curly braces.

```python run notebook.py
item = "notebook"
price = 3.5
print(f"The {item} costs ${price}.")
```

```text
The notebook costs $3.5.
```

Python replaces each `{...}` with the value inside it. You can put any expression in the braces, not just a variable name.

```python
print(f"Three of them cost ${price * 3}.")
```

```text
Three of them cost $10.5.
```

### Formatting numbers

Prices should show two decimal places, not `3.5`. Inside the braces, a colon followed by a **format specifier** controls how a number is shown. The specifier `.2f` means "a float with 2 digits after the decimal point".

```python
print(f"The {item} costs ${price:.2f}.")
print(f"0.1 + 0.2 is about {0.1 + 0.2:.2f}")
```

```text
The notebook costs $3.50.
0.1 + 0.2 is about 0.30
```

A comma in the specifier adds thousands separators, and you can combine the two.

```python run population.py
population = 8336817
salary = 72500
print(f"Population: {population:,}")
print(f"Salary: ${salary:,.2f}")
```

```text
Population: 8,336,817
Salary: $72,500.00
```

Formatting changes only how the value is displayed. The variable itself is not changed or rounded.

## Asking for input

The `input()` function shows a message, waits for the user to type something and press Enter, and gives back what they typed as a string.

```python run greeting.py
name = input("What is your name? ")
print(f"Nice to meet you, {name}!")
```

```text typed="Grace"
What is your name? Grace
Nice to meet you, Grace!
```

Select **Run**, type a name after the question, and press Enter. What you type appears in a different color from the program's own output. Notice the space at the end of the prompt `"What is your name? "`. Without it, your typing would start right against the question mark.

When you run a program that uses `input()` in the terminal, the program pauses at that line until you type a response. If a program seems to hang, check whether it is waiting for you.

## Converting input to numbers

`input()` always gives back a string, even when the user types digits. This trips up nearly everyone at first.

```python
age = input("How old are you? ")
print(age + 1)
```

```text
How old are you? 19
Traceback (most recent call last):
  File "/workspaces/cosc-python-week1/age.py", line 2, in <module>
    print(age + 1)
          ~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

The last line of the error message says what went wrong. The variable `age` holds the string `"19"`, and Python will not add a number to a string. The fix is to convert the input with `int()` or `float()` as soon as you read it.

```python run age.py
age = int(input("How old are you? "))
print(f"Next year you will be {age + 1}.")
```

```text typed="19"
How old are you? 19
Next year you will be 20.
```

The inner function runs first: `input()` gets the text, and `int()` turns it into an integer. Use `int()` for whole numbers, such as a count of people, and `float()` for anything that might have a decimal point, such as a price or a distance.

If the user types something that is not a number, such as `nineteen`, the conversion fails with a `ValueError`. For now, assume that users type sensible values. In Week 7, you will learn how to handle bad input gracefully.

## Putting it together

Most small programs have the same three-part shape: get the input, do the calculation, show the output. Here is a complete program that converts a temperature.

```python run temperature.py
# temperature.py: convert a temperature from Fahrenheit to Celsius

# Input
temp_fahrenheit = float(input("Temperature in Fahrenheit: "))

# Calculation
temp_celsius = (temp_fahrenheit - 32) * 5 / 9

# Output
print(f"{temp_fahrenheit:.1f} F is {temp_celsius:.1f} C")
```

```text typed="98.6"
Temperature in Fahrenheit: 98.6
98.6 F is 37.0 C
```

The comments mark the three parts. In a program this short they are not strictly needed, but laying out a program this way makes it easy to read, and easy to find the right place when something goes wrong.

When you test a program like this, try a few inputs whose answers you already know. Water freezes at 32 F, which is 0 C, and boils at 212 F, which is 100 C. If those two come out right, you can be fairly confident in the formula. Checking a program against known answers is the start of a habit, testing, that you will build on all term.

## Exercise: tip calculator

Write a program, `tip.py`, that asks for the cost of a meal and the tip percentage, then prints the tip and the total, each with two decimal places. Use the variable names `meal_cost`, `tip_percent`, `tip`, and `total`. Test it with a meal of $40.00 and a tip of 20 percent, which should give a tip of $8.00 and a total of $48.00.

:::solution Show a sample solution
```python run tip.py
# tip.py: work out the tip and total for a meal

meal_cost = float(input("Cost of the meal: $"))
tip_percent = float(input("Tip percentage: "))

tip = meal_cost * tip_percent / 100
total = meal_cost + tip

print(f"Tip: ${tip:.2f}")
print(f"Total: ${total:.2f}")
```

```text typed="40|20"
Cost of the meal: $40
Tip percentage: 20
Tip: $8.00
Total: $48.00
```
:::

## Exercise: fix the bug

The program below is meant to print the area of a rectangle, but it does not work. Run it, read the error message, and fix it.

```python
width = input("Width: ")
height = input("Height: ")
area = width * height
print(f"The area is {area}.")
```

:::solution Show the fix
Both inputs are strings, and Python cannot multiply two strings, so the program stops with a `TypeError`. Convert each input to a number when you read it.

```python
width = float(input("Width: "))
height = float(input("Height: "))
area = width * height
print(f"The area is {area}.")
```
:::

## Key terms

- **Output**: Information a program shows to the user, usually with `print()`.
- **Input**: Information a program receives from the user, usually with `input()`, which always gives back a string.
- **f-string**: A string with an `f` before the opening quote, in which expressions inside curly braces are replaced by their values.
- **Format specifier**: Instructions after a colon inside an f-string's braces, such as `.2f`, that control how a value is displayed.
- **Type conversion**: Changing a value from one type to another with a function such as `int()`, `float()`, or `str()`.
