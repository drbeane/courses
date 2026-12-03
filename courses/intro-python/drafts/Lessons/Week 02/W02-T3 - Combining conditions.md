# Week 2: Combining conditions

**Introduction to Programming in Python** · Control flow

Many decisions depend on more than one thing. A student can register if they have paid **and** have no holds. A park is free for children **or** seniors. This lesson introduces Python's three **logical operators**, `and`, `or`, and `not`, which combine Booleans into larger conditions.

## and

`A and B` is `True` only when both `A` and `B` are true.

```python
gpa = 3.6
credits = 64

if gpa >= 3.5 and credits >= 60:
    print("Eligible for the honors program.")
```

```text
Eligible for the honors program.
```

## or

`A or B` is `True` when at least one of `A` and `B` is true. It is only false when both are false.

```python
age = 70

if age < 12 or age >= 65:
    print("Admission is free.")
else:
    print("Admission is $15.")
```

```text
Admission is free.
```

Note that Python's `or` means "one or the other, or both". In everyday English, "or" sometimes means "one but not both", as in "soup or salad". In Python it never does.

## not

`not` flips a Boolean: `not True` is `False`, and `not False` is `True`.

```python
is_raining = False

if not is_raining:
    print("No umbrella needed.")
```

## Truth tables

A **truth table** lists the result of an operator for every combination of inputs. These two are worth knowing by heart.

| A | B | A and B | A or B |
|---|---|---|---|
| `True` | `True` | `True` | `True` |
| `True` | `False` | `False` | `True` |
| `False` | `True` | `False` | `True` |
| `False` | `False` | `False` | `False` |

## Order of operations

When a condition mixes operators, Python works out comparisons first, then `not`, then `and`, then `or`. So the condition below is read as `(is_member and total > 50) or has_coupon`.

```python
if is_member and total > 50 or has_coupon:
    print("Discount applied.")
```

Few people remember these rules reliably, and nobody reading your code should have to. When a condition uses both `and` and `or`, add parentheses to make your meaning plain.

```python
if (is_member and total > 50) or has_coupon:
    print("Discount applied.")
```

## A classic mistake

Suppose you want to check whether a user typed "y" or "yes". This looks right, but it is wrong.

```python
answer = input("Continue? ")
if answer == "y" or "yes":      # Wrong
    print("Continuing.")
```

It prints `Continuing.` whatever the user types, even `no`. Python reads the condition as `(answer == "y") or ("yes")`, and a non-empty string such as `"yes"` counts as true on its own. Each side of `or` must be a complete condition.

```python
if answer == "y" or answer == "yes":      # Right
    print("Continuing.")
```

Python never reports an error for the wrong version, which is what makes it dangerous. You only catch it by testing with an input that should fail.

## Simplifying nested ifs

The logical operators often replace nesting. These two programs do the same thing.

```python
if temperature > 60:
    if not is_raining:
        print("Let's walk to lunch.")
```

```python
if temperature > 60 and not is_raining:
    print("Let's walk to lunch.")
```

The second is shorter and reads almost like the English sentence it came from. Nesting is still the right choice when each level has its own `else` to handle, as in the ticket example in the last lesson.

## Checking whether text contains something

The `in` operator checks whether one string appears inside another, and gives a Boolean.

```text
>>> "@" in "ada@maryville.edu"
True
>>> "py" in "Python"
False
```

The second is `False` because `in` is case sensitive. `not in` checks the opposite. In Week 5, you will use `in` with lists as well.

```python
email = input("Email: ")
if "@" not in email or "." not in email:
    print("That does not look like an email address.")
```

## Exercise: leap years

A year is a leap year if it is divisible by 4, except that years divisible by 100 are not leap years, unless they are also divisible by 400. So 2024 and 2000 were leap years, but 1900 was not.

Write `leap.py`, which asks for a year, stores it in `year`, and prints whether it is a leap year. Use a single `if`/`else` with a combined condition. Test it with 2024, 2023, 2000, and 1900.

:::solution Show a sample solution
```python
year = int(input("Year: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
```
:::

## Exercise: fix the condition

This program is supposed to accept passwords that are at least 8 characters long and are not the word "password". Find and fix the mistake, and test your fix with `pass`, `password`, and `correcthorse`.

```python
pw = input("Choose a password: ")
if len(pw) >= 8 or pw != "password":
    print("Password accepted.")
else:
    print("Please choose a different password.")
```

:::solution Show the fix
With `or`, the short password `pass` is accepted, because it is not equal to `"password"`. Both requirements must hold, so the condition needs `and`.

```python
if len(pw) >= 8 and pw != "password":
```
:::

## Key terms

- **Logical operator**: One of `and`, `or`, and `not`, which combine or flip Boolean values.
- **and**: Gives `True` only when both conditions are true.
- **or**: Gives `True` when at least one condition is true.
- **not**: Flips a Boolean value.
- **Truth table**: A table listing the result of a logical operator for every combination of inputs.
- **in**: An operator that checks whether one value appears inside another, such as a character in a string.
