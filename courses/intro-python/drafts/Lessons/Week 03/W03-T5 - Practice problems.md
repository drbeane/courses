# Week 3: Practice problems

**Introduction to Programming in Python** · Control flow

These four short problems give you more practice with this week's Python. Each one is a small program of its own, and most take only a few lines. They are meant to be quick: if a lab is a full workout, these are the warm-up.

## How to check your answers

Write each answer in its own file in your `cosc-python-week3` repository, using the file names given below. Your repository also has a file named `check_week3.py`, which runs each of your programs with sample inputs and looks at what it prints. Run it in the terminal whenever you like.

```bash
python check_week3.py
```

```text
Problem 1: passed
Problem 2: not yet. With the inputs ['banana'],
  the output should include: Vowels: 3
  Your program printed:
    Vowels: 0
Problem 3: not started (no file named practice3.py)
Problem 4: not started (no file named practice4.py)
1 of 4 problems passed.
```

The checker looks only for the text shown in each problem's example, so the wording of your `input()` prompts is up to you. Ask for the inputs in the order the problem gives them, and match the example output exactly, including capital letters and punctuation. If `check_week3.py` is missing from your repository, [download it here](/files/check_week3.py) and drag it into the Explorer.

Try each problem before you open its sample solution. Commit your answers as you finish them.

> **Instructor note**: Practice problems were added on 2027-01-02. The check file is `content/files/check_week3.py`, and the starter repository for this week should include a copy. It prints a pass count but reports nothing to Canvas, so whether these count toward a grade, and how, is not decided.

## Problem 1: adding up

In `practice1.py`, ask for a whole number `n`, and print the sum of the whole numbers from 1 to `n`.

```text
n: 10
Sum: 55
```


:::solution Show a sample solution
```python
# practice1.py: add up the numbers from 1 to n
n = int(input("n: "))
total = 0
for number in range(1, n + 1):
    total += number
print(f"Sum: {total}")
```
:::

## Problem 2: counting vowels

In `practice2.py`, ask for a word, and print how many of its letters are vowels (a, e, i, o, or u). Count capital letters too.

```text
Word: banana
Vowels: 3
```


:::solution Show a sample solution
```python
# practice2.py: count the vowels in a word
word = input("Word: ")
count = 0
for letter in word.lower():
    if letter in "aeiou":
        count += 1
print(f"Vowels: {count}")
```
Calling `lower()` once, before the loop, means the test only needs the lowercase vowels.
:::

## Problem 3: the largest number

In `practice3.py`, keep asking for positive whole numbers until the user enters 0. Then print the largest number that was entered.

```text
Number (0 to stop): 4
Number (0 to stop): 9
Number (0 to stop): 2
Number (0 to stop): 0
Largest: 9
```


:::solution Show a sample solution
```python
# practice3.py: the largest number entered
largest = 0
number = int(input("Number (0 to stop): "))
while number != 0:
    if number > largest:
        largest = number
    number = int(input("Number (0 to stop): "))
print(f"Largest: {largest}")
```
Starting `largest` at 0 works here because every number entered is positive.
:::

## Problem 4: multiplying up

In `practice4.py`, ask for a whole number `n`, and print the product of the whole numbers from 1 to `n`. For 5, that is 1 × 2 × 3 × 4 × 5.

```text
n: 5
Product: 120
```


:::solution Show a sample solution
```python
# practice4.py: multiply the numbers from 1 to n
n = int(input("n: "))
product = 1
for number in range(1, n + 1):
    product *= number
print(f"Product: {product}")
```
This is the totals pattern with multiplication, so the starting value is 1 instead of 0.
:::
