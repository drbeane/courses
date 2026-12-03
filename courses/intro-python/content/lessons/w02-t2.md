# Week 2: if, elif, and else

**Introduction to Programming in Python** · Control flow

A comparison gives a yes or no answer. An `if` statement acts on it: it runs some lines only when a condition is true. This lesson covers `if`, `else`, and `elif`, and introduces one of the most important ideas in Python's syntax, indentation.

## The if statement

Here is a program that only sometimes prints a warning.

```python
balance = float(input("Account balance: "))

if balance < 0:
    print("Warning: your account is overdrawn.")

print("Thank you for banking with us.")
```

```text
Account balance: -25
Warning: your account is overdrawn.
Thank you for banking with us.
```

```text
Account balance: 300
Thank you for banking with us.
```

An `if` statement has three parts:

1. The keyword `if`, followed by a condition.
2. A colon at the end of that line.
3. One or more **indented** lines below it, called the **body** or **block**. They run only when the condition is `True`.

After the body, the program carries on with the first line that is not indented, whether or not the condition was true.

## Indentation matters

In many languages, indentation is just a matter of neatness. In Python, it is part of the meaning of the program. The indented lines are the ones that belong to the `if`. Compare these two programs.

```python
age = 15
if age >= 18:
    print("You can vote.")
    print("Remember to register.")
```

```python
age = 15
if age >= 18:
    print("You can vote.")
print("Remember to register.")
```

The first prints nothing. The second prints `Remember to register.`, because that line is not indented and so runs every time.

The standard indentation is four spaces. VS Code inserts four spaces when you press Tab in a Python file, and indents the next line for you after a line that ends in a colon. Every line in a block must be indented by the same amount.

## else: the other way

Often you want one thing to happen if a condition is true and something else if it is not. An `else` clause handles the second case.

```python
number = int(input("Enter a whole number: "))

if number % 2 == 0:
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")
```

```text
Enter a whole number: 7
7 is odd.
```

Exactly one of the two blocks runs, never both and never neither. `else` has no condition of its own. It lines up with its `if` and ends with a colon.

## elif: more than two choices

When there are more than two possibilities, use `elif`, which is short for "else if". Here is a program that turns a score into a letter grade.

```python
score = float(input("Score: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")
```

```text
Score: 84.5
Grade: B
```

Python checks the conditions in order, from the top, and runs the block of the **first** one that is true. Then it skips the rest of the chain. A score of 84.5 fails the first test, passes the second, and gets a B; Python never asks whether 84.5 is at least 70.

That is why the order matters. Suppose the tests were written the other way around, starting with `score >= 60`. A score of 95 would pass that first test and get a D. When a chain checks overlapping ranges, put the most demanding test first.

You can have as many `elif` clauses as you need. The final `else` is optional. Without it, the whole chain may do nothing, which is sometimes exactly what you want.

## Nested if statements

A block can contain another `if` statement. This is called **nesting**.

```python
has_ticket = input("Do you have a ticket? (yes/no) ") == "yes"
age = int(input("Age: "))

if has_ticket:
    if age >= 21:
        print("Enjoy the show. The bar is to your left.")
    else:
        print("Enjoy the show.")
else:
    print("Please visit the box office.")
```

Each level of nesting adds another four spaces of indentation. Nesting is useful, but code that is nested four or five levels deep is hard to follow. In the next lesson, you will see how to combine conditions so that fewer levels are needed.

## Planning before coding

When a program makes several decisions, it helps to work out the cases before you write any code. List every case and what should happen in each, and pick a test value for each one, including the values right at the edges. For the grade program, good test scores are 95, 90, 89.9, 70, 60, 59, and 0. A score of exactly 90 should be an A; if it comes out a B, you have used `>` where you meant `>=`.

Mistakes right at a boundary are called **off-by-one errors**, and they are among the most common bugs in programming. Testing the edges is the way to catch them.

## Exercise: shipping cost

An online store charges $5.99 shipping on orders under $35 and ships larger orders free. Write `shipping.py`, which asks for the order total, stores it in `order_total`, sets `shipping` to the right amount, and prints the shipping cost and the amount due. Test it with $20, $34.99, $35, and $50.

:::solution Show a sample solution
```python
order_total = float(input("Order total: $"))

if order_total < 35:
    shipping = 5.99
else:
    shipping = 0

print(f"Shipping: ${shipping:.2f}")
print(f"Amount due: ${order_total + shipping:.2f}")
```
An order of exactly $35.00 ships free, because `35 < 35` is `False`.
:::

## Exercise: what does it print?

For each value of `x` below, predict what the program prints. Then run it to check.

```python
x = 15
if x > 10:
    print("big")
elif x > 5:
    print("medium")
if x > 12:
    print("very")
else:
    print("small")
```

Try `x = 15`, `x = 8`, and `x = 3`.

:::solution Show the answers
For 15 it prints `big` then `very`. For 8 it prints `medium` then `small`. For 3 it prints only `small`. There are two separate `if` statements here, not one chain: the second `if` starts a new decision, so its test runs no matter what happened in the first.
:::

## Key terms

- **if statement**: A statement that runs its block only when its condition is `True`.
- **Block**: A group of indented lines that belong together, such as the body of an `if`. Also called the body.
- **Indentation**: The spaces at the start of a line. In Python, indentation shows which lines belong to which block.
- **else clause**: The part of an `if` statement that runs when none of the conditions above it were true.
- **elif clause**: A further condition in an `if` statement, checked only when the conditions above it were false.
- **Nesting**: Placing one `if` statement, or other block, inside another.
- **Off-by-one error**: A bug at a boundary, such as using `>` where `>=` was meant.
