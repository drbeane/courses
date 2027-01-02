# Week 1: Practice problems

**Introduction to Programming in Python** · Getting started

These four short problems give you more practice with this week's Python. Each one is a small program of its own, and most take only a few lines. They are meant to be quick: if a lab is a full workout, these are the warm-up.

## How to check your answers

Write each answer in its own file in your `cosc-python-week1` repository, using the file names given below. Your repository also has a file named `check_week1.py`, which runs each of your programs with sample inputs and looks at what it prints. Run it in the terminal whenever you like.

```bash
python check_week1.py
```

```text
Problem 1: passed
Problem 2: not yet. With the inputs ['200'],
  the output should include: 3 minutes and 20 seconds
  Your program printed:
    3.3333333333333335 minutes
Problem 3: not started (no file named practice3.py)
Problem 4: not started (no file named practice4.py)
1 of 4 problems passed.
```

The checker looks only for the text shown in each problem's example, so the wording of your `input()` prompts is up to you. Ask for the inputs in the order the problem gives them, and match the example output exactly, including capital letters and punctuation. If `check_week1.py` is missing from your repository, [download it here](/files/check_week1.py) and drag it into the Explorer.

Try each problem before you open its sample solution. Commit your answers as you finish them.

> **Instructor note**: Practice problems were added on 2027-01-02. The check file is `content/files/check_week1.py`, and the starter repository for this week should include a copy. It prints a pass count but reports nothing to Canvas, so whether these count toward a grade, and how, is not decided.

## Problem 1: area of a rectangle

In `practice1.py`, ask for the width and then the length of a rectangle, as floats. Print the area with two decimal places.

```text
Width: 3
Length: 5
Area: 15.00
```


:::solution Show a sample solution
```python
# practice1.py: area of a rectangle
width = float(input("Width: "))
length = float(input("Length: "))
area = width * length
print(f"Area: {area:.2f}")
```
:::

## Problem 2: minutes and seconds

In `practice2.py`, ask for a whole number of seconds, and print it as minutes and seconds.

```text
Seconds: 200
3 minutes and 20 seconds
```


:::solution Show a sample solution
```python
# practice2.py: seconds as minutes and seconds
total_seconds = int(input("Seconds: "))
minutes = total_seconds // 60
seconds = total_seconds % 60
print(f"{minutes} minutes and {seconds} seconds")
```
The `//` operator gives the whole minutes, and `%` gives the seconds left over.
:::

## Problem 3: Fahrenheit to Celsius

In `practice3.py`, ask for a temperature in degrees Fahrenheit, as a float. Print it in degrees Celsius with one decimal place. To convert, subtract 32, then multiply by 5 and divide by 9.

```text
Temperature in Fahrenheit: 98.6
37.0 C
```


:::solution Show a sample solution
```python
# practice3.py: Fahrenheit to Celsius
fahrenheit = float(input("Temperature in Fahrenheit: "))
celsius = (fahrenheit - 32) * 5 / 9
print(f"{celsius:.1f} C")
```
:::

## Problem 4: sales tax

In `practice4.py`, ask for a price and then a sales tax rate as a percent, both as floats. Print the total with the tax added, as dollars and cents.

```text
Price: 19.99
Sales tax percent: 8
Total: $21.59
```


:::solution Show a sample solution
```python
# practice4.py: price with sales tax
price = float(input("Price: "))
tax_percent = float(input("Sales tax percent: "))
total = price + price * tax_percent / 100
print(f"Total: ${total:.2f}")
```
:::
