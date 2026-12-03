# Week 3: Loop patterns: counting, totals, and searching

**Introduction to Programming in Python** · Control flow

Most loops you will ever write follow one of a handful of patterns. Once you recognize them, you can write a new loop by deciding which pattern fits and filling in the details. This lesson covers the four most common: counting, totaling, finding the largest or smallest, and searching.

Each pattern has the same three parts: something you set up **before** the loop, something you do **inside** it, and a result you use **after** it.

## Counting

To count how many items meet some condition, start a counter at zero and add one each time the condition is true.

```python
# How many numbers from 1 to 100 are divisible by 7?
count = 0
for n in range(1, 101):
    if n % 7 == 0:
        count += 1
print(count)
```

```text
14
```

- **Before:** set `count = 0`.
- **Inside:** if the item matches, `count += 1`.
- **After:** `count` holds the answer.

## Totals and averages

You have already met the accumulator. To find an average, keep a total and a count together, then divide after the loop.

```python
num_scores = int(input("How many scores? "))
total = 0
for i in range(num_scores):
    score = float(input(f"Score {i + 1}: "))
    total += score
average = total / num_scores
print(f"Average: {average:.1f}")
```

```text
How many scores? 3
Score 1: 88
Score 2: 92.5
Score 3: 79
Average: 86.5
```

Notice `i + 1` in the prompt. The loop variable counts from 0, but people count from 1.

What if the user says there are 0 scores? The loop never runs and the division fails with a `ZeroDivisionError`. A careful version checks for this with an `if` before dividing. Thinking about the case where a loop runs zero times is a good habit.

## Largest and smallest

To find the largest value, keep track of the largest one seen so far, and replace it whenever a bigger one comes along.

```python
num_days = int(input("How many days? "))
highest = float(input("Temperature on day 1: "))
for day in range(2, num_days + 1):
    temp = float(input(f"Temperature on day {day}: "))
    if temp > highest:
        highest = temp
print(f"Highest: {highest}")
```

```text
How many days? 4
Temperature on day 1: 61
Temperature on day 2: 74
Temperature on day 3: 68
Temperature on day 4: 70
Highest: 74.0
```

The first value is read before the loop and becomes the starting `highest`. Starting at 0 instead would be a mistake: if every temperature were below zero, as in a Minnesota January, the program would report 0 as the highest. Starting from the first real value works whatever the data.

The smallest value works the same way, with `<` in place of `>`.

## Searching

To find out whether any item meets a condition, use a Boolean **flag**. Start it as `False`, and set it to `True` when you find a match.

```python
password = input("Choose a password: ")
has_digit = False
for ch in password:
    if ch in "0123456789":
        has_digit = True
if has_digit:
    print("Password accepted.")
else:
    print("Your password must contain at least one digit.")
```

Once a match is found, there is no need to keep looking. Adding `break` after `has_digit = True` stops the loop early. With a short password this makes no visible difference, but with a million items it can.

A common mistake is to set the flag back to `False` when an item does not match.

```python
for ch in password:
    if ch in "0123456789":
        has_digit = True
    else:
        has_digit = False      # Wrong
```

Now the flag only reports on the **last** character. `abc1` is accepted and `1abc` is rejected. The flag should change only when a match is found.

To find **where** a match is, keep the position as well. The loop below finds the first space in a sentence, using `range(len(...))` to loop over positions instead of characters. The expression `sentence[i]` gives the character at position `i`, counting from 0; you will learn more about this in Week 5.

```python
sentence = "Hello there, world"
position = -1
for i in range(len(sentence)):
    if sentence[i] == " ":
        position = i
        break
print(position)
```

```text
5
```

A starting value of `-1` is a common way to mean "not found", since no real position is negative.

## Exercise: grade report

Write `grades.py`, which asks how many students there are, then asks for each student's score. After the loop, print the average score, the highest score, and how many students scored below 70.

Test it with the scores 85, 62, 91, 70, and 55. The average should be 72.6, the highest 91, and 2 students below 70.

:::solution Show a sample solution
```python
num_students = int(input("How many students? "))
total = 0
below_70 = 0
highest = 0

for i in range(num_students):
    score = float(input(f"Score for student {i + 1}: "))
    total += score
    if score < 70:
        below_70 += 1
    if i == 0 or score > highest:
        highest = score

print(f"Average: {total / num_students:.1f}")
print(f"Highest: {highest}")
print(f"Below 70: {below_70}")
```
The condition `i == 0 or score > highest` makes the first score the starting value for `highest`, so the program works even if every score is 0.
:::

## Key terms

- **Counter**: A variable that starts at 0 and goes up by 1 each time a loop finds a match.
- **Flag**: A Boolean variable that records whether something has happened, such as finding a match.
- **Loop pattern**: A common way of structuring a loop, with a setup before it, an action inside it, and a result after it.
