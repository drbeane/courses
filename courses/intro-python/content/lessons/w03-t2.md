# Week 3: for loops and range

**Introduction to Programming in Python** · Control flow

A `while` loop repeats until a condition changes. Very often, though, you know exactly what you want to loop over: the numbers from 1 to 10, or each character in a word. The `for` loop handles these cases with less code and less room for mistakes. This lesson introduces `for` and the `range()` function that usually goes with it.

## Looping over a string

A `for` loop takes each item of a sequence in turn and runs its body once for each one. A string is a sequence of characters, so this loop runs once per character.

```python
for letter in "Python":
    print(letter)
```

```text
P
y
t
h
o
n
```

`letter` is the **loop variable**. On the first iteration it refers to `"P"`, on the second to `"y"`, and so on. You choose its name, just as with any variable. The loop ends on its own after the last item. There is no condition to write and no counter to update, which means no chance of an infinite loop.

## range()

To loop a set number of times, use `range()`, which produces a sequence of whole numbers.

```python
for i in range(5):
    print(i)
```

```text
0
1
2
3
4
```

Two things surprise almost everyone at first. `range(5)` starts at 0, and it stops **before** 5. It gives exactly five numbers, 0 through 4. Counting from zero is a convention in Python and most other languages, and you will see it again with lists in Week 5.

`range()` can take up to three numbers.

| Call | Numbers produced | Meaning |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | From 0 up to, but not including, 5 |
| `range(2, 6)` | 2, 3, 4, 5 | From 2 up to, but not including, 6 |
| `range(0, 20, 5)` | 0, 5, 10, 15 | From 0 up to 20, in steps of 5 |
| `range(10, 0, -3)` | 10, 7, 4, 1 | Counting down, in steps of 3 |

The stop value is never included. To count from 1 to 10, write `range(1, 11)`.

## Using the loop variable

The loop variable can be used in the body like any other variable.

```python
for n in range(1, 6):
    print(f"{n} squared is {n ** 2}")
```

```text
1 squared is 1
2 squared is 4
3 squared is 9
4 squared is 16
5 squared is 25
```

If you only need to repeat something and do not use the number, the convention is to name the loop variable `_`, an underscore, which tells readers the value is not used.

```python
for _ in range(3):
    print("Hip hip hooray!")
```

## for or while?

Both loops can do the same jobs, but each is better suited to some of them. Here is the sum of 1 to 100 with each.

```python
total = 0
n = 1
while n <= 100:
    total += n
    n += 1
```

```python
total = 0
for n in range(1, 101):
    total += n
```

The `for` version is shorter and cannot forget to update `n`. A good rule of thumb:

- Use **for** when you know what you are looping over: a range of numbers, the characters of a string, and later the items in a list or the lines of a file.
- Use **while** when you are waiting for something to happen and do not know how many iterations it will take, such as valid input or a balance reaching a goal.

## Nested loops

A loop's body can contain another loop. The inner loop runs completely for each iteration of the outer loop.

```python
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end="\t")
    print()
```

```text
1	2	3
2	4	6
3	6	9
```

The `end="\t"` puts a tab after each number instead of starting a new line, and the empty `print()` after the inner loop ends each row. This prints a small multiplication table: 3 rows, and 3 numbers in each.

## Exercise: times table

Write `times.py`, which asks for a whole number `n` and prints its times table from 1 to 12, in the format `7 x 1 = 7`.

:::solution Show a sample solution
```python
n = int(input("Times table for: "))
for i in range(1, 13):
    print(f"{n} x {i} = {n * i}")
```
:::

## Exercise: vowels

Write `vowels.py`, which asks for a word and uses a `for` loop to count how many vowels (a, e, i, o, u) it contains, in either case. Use an accumulator named `vowel_count`. Test it with `Mississippi`, which has 4, and `AEIOU`, which has 5.

:::solution Show a sample solution
```python
word = input("Word: ")
vowel_count = 0
for letter in word.lower():
    if letter in "aeiou":
        vowel_count += 1
print(f"{word} has {vowel_count} vowels.")
```
:::

## Key terms

- **for loop**: A loop that runs its body once for each item in a sequence.
- **Loop variable**: The variable in a `for` loop that refers to the current item on each iteration.
- **range()**: A function that produces a sequence of whole numbers, starting at 0 by default and stopping before its stop value.
- **Nested loop**: A loop inside the body of another loop.
