# Week 3: while loops

**Introduction to Programming in Python** · Control flow

Computers are at their best doing the same thing many times, quickly and without getting bored. A **loop** runs a block of code over and over. This lesson covers the `while` loop, which repeats as long as a condition stays true, and shows its most common uses: counting, adding up, and asking again until the user gets it right.

## The while loop

A `while` loop looks like an `if` statement, and it works like one that keeps going back to the top.

```python
count = 1
while count <= 5:
    print(count)
    count = count + 1
print("Done!")
```

```text
1
2
3
4
5
Done!
```

Python checks the condition. If it is true, Python runs the indented body, then goes back and checks the condition again. When the condition is false, Python skips the body and carries on after the loop. Each pass through the body is called an **iteration**.

Let's trace the program above. `count` starts at 1. The condition `1 <= 5` is true, so the body prints 1 and sets `count` to 2. The condition is checked again, and so on, until `count` reaches 6. Then `6 <= 5` is false, the loop ends, and `Done!` is printed.

## Updating the loop variable

The line `count = count + 1` is what makes the loop end. Adding to a variable like this is so common that Python has a shortcut for it.

```python
count += 1      # the same as count = count + 1
```

There are matching shortcuts for the other operators: `-=`, `*=`, and `/=`.

## Infinite loops

If nothing in the body ever makes the condition false, the loop runs forever. This is an **infinite loop**.

```python
count = 1
while count <= 5:
    print(count)
    # Oops: count is never changed.
```

This program prints `1` endlessly. If one of your programs seems to hang, or fills the terminal with output, click in the terminal and press **Ctrl+C** to stop it. Then look for the line that should have moved the loop toward its end.

Every programmer writes an infinite loop now and then. It does no harm; Ctrl+C is the fix.

## Adding up with a loop

A variable that collects a running total is called an **accumulator**. It starts at zero before the loop, and each iteration adds to it.

```python
total = 0
n = 1
while n <= 100:
    total += n
    n += 1
print(f"The sum of 1 to 100 is {total}.")
```

```text
The sum of 1 to 100 is 5050.
```

(The mathematician Carl Friedrich Gauss is said to have found this sum in his head as a schoolboy, faster than his teacher expected. You are allowed to use a computer.)

## Loops that wait for the user

`while` is the right loop when you do not know in advance how many times to repeat. A common case is asking for input until the user types something valid.

```python
age = int(input("Age: "))
while age < 0 or age > 120:
    print("Please enter an age between 0 and 120.")
    age = int(input("Age: "))
print(f"Thank you. You entered {age}.")
```

```text
Age: -4
Please enter an age between 0 and 120.
Age: 200
Please enter an age between 0 and 120.
Age: 34
Thank you. You entered 34.
```

The program asks once before the loop, and again inside the loop for as long as the answer is out of range. A valid first answer skips the loop entirely.

Another common pattern keeps reading values until the user types a special value, called a **sentinel**, that means "stop".

```python
total = 0
price = float(input("Item price (0 to finish): "))
while price != 0:
    total += price
    price = float(input("Item price (0 to finish): "))
print(f"Total: ${total:.2f}")
```

```text
Item price (0 to finish): 4.50
Item price (0 to finish): 12
Item price (0 to finish): 0.99
Item price (0 to finish): 0
Total: $17.49
```

## break

A `break` statement ends a loop immediately, wherever it appears in the body. It is often paired with `while True`, a loop whose condition is always true and which therefore stops only at a `break`.

```python
while True:
    command = input("Command (type quit to exit): ").strip().lower()
    if command == "quit":
        break
    print(f"You typed {command}.")
print("Goodbye.")
```

This version asks for input in only one place, which some programmers find clearer than asking once before the loop and again inside it. Use `break` sparingly, though. A loop with one clear condition at the top is easier to understand than one that can stop in several places.

## Exercise: countdown

Write `countdown.py`, which asks for a whole number `start` and counts down from it to 1, one number per line, then prints `Liftoff!`. Test it with 5 and with 1. What does it print with 0?

:::solution Show a sample solution
```python
start = int(input("Count down from: "))
n = start
while n >= 1:
    print(n)
    n -= 1
print("Liftoff!")
```
With 0, the condition is false from the start, so the loop body never runs and only `Liftoff!` is printed.
:::

## Exercise: doubling

A rumor is shared by 1 person on day 1, and the number of people who know it doubles every day. Write `rumor.py`, which uses a `while` loop to find the first day on which at least 1,000,000 people know the rumor. Use the variables `day` and `people`.

:::solution Show a sample solution
```python
day = 1
people = 1
while people < 1_000_000:
    day += 1
    people *= 2
print(f"Day {day}: {people:,} people")
```

```text
Day 21: 1,048,576 people
```
Python lets you write underscores in long numbers, as in `1_000_000`, to make them easier to read.
:::

## Key terms

- **Loop**: A statement that runs a block of code repeatedly.
- **while loop**: A loop that repeats its body as long as its condition is true.
- **Iteration**: One pass through the body of a loop.
- **Infinite loop**: A loop whose condition never becomes false. Stop one with Ctrl+C.
- **Accumulator**: A variable that collects a running total as a loop runs.
- **Sentinel**: A special input value, such as 0 or "quit", that tells a loop to stop.
- **break**: A statement that ends the loop it is in immediately.
