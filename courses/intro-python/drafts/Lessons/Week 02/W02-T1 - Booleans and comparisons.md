# Week 2: Booleans and comparisons

**Introduction to Programming in Python** · Control flow

So far, every program you have written runs the same lines in the same order, whatever the input. Real programs make decisions: charge shipping only on small orders, warn when a password is too short, pass a student who scores 70 or more. Every decision starts with a question that has a yes or no answer. This lesson shows how Python asks those questions, with comparisons that produce the values `True` and `False`.

## True and False

In Week 1 you met the `bool` type, which has exactly two values: `True` and `False`. They are named after George Boole, a nineteenth-century mathematician who worked out the algebra of true and false statements, long before there were computers to use it.

```text
>>> type(True)
<class 'bool'>
```

Note the capital letters. `True` and `False` are Python keywords, and `true` without a capital is just an undefined name.

You rarely type `True` or `False` directly. Usually they come from asking a question about other values.

## Comparison operators

A **comparison operator** compares two values and gives back a Boolean.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | Equal to | `5 == 5` | `True` |
| `!=` | Not equal to | `5 != 5` | `False` |
| `<` | Less than | `3 < 5` | `True` |
| `>` | Greater than | `3 > 5` | `False` |
| `<=` | Less than or equal to | `5 <= 5` | `True` |
| `>=` | Greater than or equal to | `4 >= 5` | `False` |

A comparison is an expression like any other, so you can store its result in a variable.

```python
score = 82
passed = score >= 70
print(passed)
```

```text
True
```

## = is not ==

This is the most common mistake in all of beginning programming, so it gets its own section. A single `=` is **assignment**: it gives a name to a value. A double `==` is a **comparison**: it asks whether two values are equal.

```python
x = 10     # x now refers to 10
x == 10    # asks "is x equal to 10?" and gives True
```

Read `=` as "gets" and `==` as "is equal to", and you will rarely mix them up. Luckily, if you use `=` where Python expects a comparison, it usually stops with a syntax error and even suggests the fix, as you will see in this week's lesson on tracebacks.

## Comparing numbers

Comparisons between numbers work as you would expect, and integers and floats can be compared with each other: `5 == 5.0` is `True`.

Python also lets you chain comparisons the way you would in math. To check whether a value is between two others, write it like this.

```python
temperature = 72
comfortable = 65 <= temperature <= 78
print(comfortable)
```

```text
True
```

One caution: because floats are stored in binary, two calculations that should give the same float sometimes differ in the last digit. Recall that `0.1 + 0.2` is `0.30000000000000004`, so `0.1 + 0.2 == 0.3` is `False`. When you compare floats that come from arithmetic, compare them after rounding, as in `round(0.1 + 0.2, 2) == 0.3`, which is `True`.

## Comparing strings

`==` and `!=` work on strings too, but the strings must match exactly, character by character. Capital letters count.

```text
>>> "yes" == "yes"
True
>>> "Yes" == "yes"
False
>>> "yes " == "yes"
False
```

This matters when you compare user input. A user who types `Yes`, or `yes` with a space after it, will not match `"yes"`. Two string **methods**, functions that belong to a value and are written after a dot, help here. `.lower()` gives back a lowercase copy of a string, and `.strip()` removes spaces from both ends.

```python
answer = input("Continue? ")
print(answer.strip().lower() == "yes")
```

```text
Continue?  YES
True
```

You will learn many more string methods in Week 5.

Strings can also be compared with `<` and `>`, which puts them in alphabetical order, roughly: `"apple" < "banana"` is `True`. The catch is that every capital letter comes before every lowercase letter, so `"Zebra" < "apple"` is also `True`. Convert both strings to lowercase first if you need true alphabetical order.

## Values that are not equal

Comparing values of different kinds does not cause an error with `==`. It simply gives `False`.

```text
>>> 42 == "42"
False
```

This is a classic bug with `input()`, which always gives back a string. If a program compares the raw input to a number, the answer is always `False`, and nothing reports an error. Convert first, as you learned in Week 1.

```python
guess = int(input("Guess a number: "))
print(guess == 7)
```

## Exercise: comparisons

Predict the result of each comparison, then check your answers in the Python shell.

```python
10 >= 10
"cat" != "Cat"
7 / 2 == 3.5
3 < 5 < 4
"10" == 10
```

:::solution Show the answers
`True`, `True`, `True`, `False`, and `False`. The fourth is `False` because a chained comparison is true only if every link is true, and `5 < 4` is not. The last is `False` because a string is never equal to a number.
:::

## Exercise: old enough to vote

Write a program, `vote.py`, that asks for the user's age, stores it as an integer in `age`, and prints `True` or `False` depending on whether the user is old enough to vote in the United States (18 or older). Store the result in a variable named `can_vote` before printing it.

:::solution Show a sample solution
```python
age = int(input("How old are you? "))
can_vote = age >= 18
print(can_vote)
```
:::

## Key terms

- **Boolean**: A value of type `bool`, either `True` or `False`.
- **Comparison operator**: An operator such as `==`, `!=`, `<`, or `>=` that compares two values and gives a Boolean.
- **Condition**: An expression whose value is `True` or `False`, used to make a decision.
- **Method**: A function that belongs to a value and is called with a dot, as in `answer.lower()`.
