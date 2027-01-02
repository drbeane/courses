# Week 2: Practice problems

**Introduction to Programming in Python** · Control flow

These four short problems give you more practice with this week's Python. Each one is a small program of its own, and most take only a few lines. They are meant to be quick: if a lab is a full workout, these are the warm-up.

## How to check your answers

Write each answer in its own file in your `cosc-python-week2` repository, using the file names given below. Your repository also has a file named `check_week2.py`, which runs each of your programs with sample inputs and looks at what it prints. Run it in the terminal whenever you like.

```bash
python check_week2.py
```

```text
Problem 1: passed
Problem 2: not yet. With the inputs ['4', '4'],
  the output should include: Equal
  Your program printed:
    Larger: 4
Problem 3: not started (no file named practice3.py)
Problem 4: not started (no file named practice4.py)
1 of 4 problems passed.
```

The checker looks only for the text shown in each problem's example, so the wording of your `input()` prompts is up to you. Ask for the inputs in the order the problem gives them, and match the example output exactly, including capital letters and punctuation. If `check_week2.py` is missing from your repository, [download it here](/files/check_week2.py) and drag it into the Explorer.

Try each problem before you open its sample solution. Commit your answers as you finish them.

> **Instructor note**: Practice problems were added on 2027-01-02. The check file is `content/files/check_week2.py`, and the starter repository for this week should include a copy. It prints a pass count but reports nothing to Canvas, so whether these count toward a grade, and how, is not decided.

## Problem 1: even or odd

In `practice1.py`, ask for a whole number. Print `even` if it is even and `odd` if it is not. A number is even when the remainder after dividing it by 2 is 0.

```text
Whole number: 7
odd
```


:::solution Show a sample solution
```python
# practice1.py: even or odd
number = int(input("Whole number: "))
if number % 2 == 0:
    print("even")
else:
    print("odd")
```
:::

## Problem 2: the larger number

In `practice2.py`, ask for two whole numbers. Print the larger one in the form shown, or print `Equal` if they are the same.

```text
First number: 3
Second number: 8
Larger: 8
```


:::solution Show a sample solution
```python
# practice2.py: the larger of two numbers
first = int(input("First number: "))
second = int(input("Second number: "))
if first > second:
    print(f"Larger: {first}")
elif second > first:
    print(f"Larger: {second}")
else:
    print("Equal")
```
:::

## Problem 3: ice, liquid, or steam

In `practice3.py`, ask for a temperature in degrees Celsius, as a float. Print `ice` if it is 0 or below, `steam` if it is 100 or above, and `liquid` for anything in between.

```text
Temperature in Celsius: 25
liquid
```


:::solution Show a sample solution
```python
# practice3.py: the state of water
temperature = float(input("Temperature in Celsius: "))
if temperature <= 0:
    print("ice")
elif temperature < 100:
    print("liquid")
else:
    print("steam")
```
Test the boundaries: exactly 0 should print `ice`, and exactly 100 should print `steam`.
:::

## Problem 4: tall enough to ride

A roller coaster allows riders who are at least 48 inches tall and at least 8 years old. In `practice4.py`, ask for a height in inches and then an age. Print `You can ride.` if the rider meets both rules, and `Sorry, not this time.` if not.

```text
Height in inches: 50
Age: 9
You can ride.
```


:::solution Show a sample solution
```python
# practice4.py: who can go on the ride
height = float(input("Height in inches: "))
age = int(input("Age: "))
if height >= 48 and age >= 8:
    print("You can ride.")
else:
    print("Sorry, not this time.")
```
:::
