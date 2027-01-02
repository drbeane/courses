# Week 4: Docstrings and scope

**Introduction to Programming in Python** · Functions and data

A function is a promise: give me these values, and I will hand back that answer. This lesson covers how to write that promise down, with a **docstring**, and how Python keeps each function's variables separate from the rest of the program, which is called **scope**. It ends with a standard layout for a program built from functions, which you will use in every program from now on, and a way to plan which functions a program needs.

## Docstrings

A **docstring** is a string written as the first line of a function's body. It says what the function does, what it expects, and what it returns. It is written with three double quotes, so it can span several lines.

```python
def add_tip(bill, percent=18):
    """Return the total of a bill after adding a tip.

    bill: the amount before the tip, in dollars.
    percent: the tip as a percent of the bill (default 18).
    """
    return bill * (1 + percent / 100)
```

A docstring is not just a comment. Python keeps it with the function, and tools can show it. Run `help(add_tip)` in the Python shell and you will see your docstring, exactly as `help(print)` shows the one for `print`. In VS Code, hover the mouse over any call to `add_tip` and the docstring pops up.

A good docstring answers the questions someone calling the function would ask:

- **What does it return?** Start with a verb: "Return the total…", "Return True if…".
- **What do the parameters mean?** Especially their units and allowed values. Is `percent` 18 or 0.18?
- **Anything surprising?** Such as what happens when an argument is 0.

It does **not** explain how the function works inside. That is what the code, and the occasional comment, is for. Write the docstring before the body, and you will find it helps you decide what the function should do.

## Local variables

A variable created inside a function is **local** to that function. It exists only while the function runs, and the rest of the program cannot see it.

```python
def make_greeting(name):
    message = f"Hello, {name}!"
    return message

make_greeting("Ada")
print(message)
```

```text
NameError: name 'message' is not defined
```

The variable `message` was created when the function ran and disappeared when it returned. The same is true of parameters: `name` is a local variable too. The only way to get a value out of a function is to `return` it.

This separation is a good thing. Because each function has its own variables, you can use names like `total` or `count` in many functions without them interfering with each other.

```python
x = 10

def change_x():
    x = 5
    return x

print(change_x())
print(x)
```

```text
5
10
```

The `x` inside `change_x` is a new local variable that happens to share a name with the one outside. Assigning to it leaves the outer `x` alone.

## Global variables

A variable created outside any function is **global**. A function can read a global variable, but relying on that makes the function harder to understand, because its answer then depends on something that is not in its parameters. Pass values in as arguments and get results out with `return`. Then you can understand each function by reading it alone.

The one common exception is a **constant**: a value set once and never changed, such as a tax rate. By convention, constants are named in capital letters, like `SALES_TAX = 0.0825`, and placed near the top of the file.

## A layout for programs

From now on, write programs in this order.

```python
# tip.py: work out a restaurant bill with tip
# Your name

DEFAULT_TIP = 18


def add_tip(bill, percent=DEFAULT_TIP):
    """Return the total of a bill after adding a tip."""
    return bill * (1 + percent / 100)


def main():
    bill = float(input("Bill before tip: "))
    total = add_tip(bill)
    print(f"Total: ${total:,.2f}")


if __name__ == "__main__":
    main()
```

1. **A header comment**, as before.
2. **Constants**, if there are any.
3. **Functions** that calculate things. They take parameters and return values, and they do not use `input()` or `print()`.
4. **A function named `main`** that runs the program: it asks for input, calls the other functions, and prints the results.
5. **The two lines at the bottom**, which call `main()`.

The line `if __name__ == "__main__":` looks strange. For now, treat it as a recipe: it means "run `main()` when this file is run as a program". In Week 7 you will learn what it means, and why it lets other files, including test files, use your functions without the program starting up and asking for input. (Two blank lines between functions is the PEP 8 convention, and ruff will remind you about it if you use it.)

## Planning a program before you write it

The layout above says where functions go. It does not say which functions to write, and that is often the harder question. Breaking a problem into smaller pieces that can each be solved on their own is called **decomposition**. It is worth doing on paper, or in a comment, before you write any code, because a plan is much quicker to change than a program.

Suppose you are asked for this program: "A van rental company charges $39.95 a day, plus 89 cents for each mile after the first 100. Ask for the number of days and miles, and print the mileage charge and the total with 8 percent tax." You can plan it in four steps, in this order.

1. **Write down the input and the output.** The program takes in days and miles. It prints a mileage charge and a total.
2. **List the jobs in between.** The program has to work out the mileage charge, then add the daily charge, then add the tax.
3. **Turn the jobs into functions.** For each one, choose a name, its parameters, and what it returns.
4. **Check the plan.** Use the questions below, and change the plan until you are happy with the answers.

Here is a plan for the van rental program.

| Function | Parameters | Returns |
|---|---|---|
| `mileage_charge` | `miles` | The charge for miles after the first 100, in dollars |
| `rental_total` | `days`, `miles` | The full cost with tax, in dollars |
| `main` | none | Nothing. It asks for the input, calls the other two, and prints the results. |

The daily charge and the tax are each a single multiplication, so this plan leaves them inside `rental_total`. Giving each its own function would also be reasonable. A problem usually has more than one good plan, and these questions help you tell a good one from a poor one.

- **Does each function do one job?** Try to describe it in one sentence. If the sentence needs "and then", the function may really be two functions.
- **Does each function get what it needs through its parameters?** Every value it uses should be a parameter, a constant, or something it works out itself.
- **Does each result get used?** Here, `rental_total` calls `mileage_charge`, and `main` prints both results.
- **Could you check each function on its own?** You should be able to name an input and work out the right answer by hand. For example, `mileage_charge(150)` should be 44.50.

Once the plan holds up, write the functions one at a time, starting with one that does not depend on the others, and try each one before you start the next. You may find that the plan needs to change as you go. That is normal, and changing it is part of the work.

## Exercise: write the docstrings

Add a docstring to each of these functions. Then hover over a call to each in VS Code to check that it shows up.

```python
def c_to_f(celsius):
    return celsius * 9 / 5 + 32


def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```

:::solution Show sample docstrings
```python
def c_to_f(celsius):
    """Return a temperature in degrees Fahrenheit.

    celsius: the temperature in degrees Celsius.
    """
    return celsius * 9 / 5 + 32


def is_leap_year(year):
    """Return True if year is a leap year in the Gregorian calendar.

    A year is a leap year if it is divisible by 4, except years
    divisible by 100, which are leap years only if divisible by 400.
    """
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```
:::

## Exercise: reorganize a program

Rewrite last week's `times.py` (or this short version of it) in the layout above, with a function `times_line(n, i)` that **returns** a string like `"7 x 3 = 21"`, and a `main()` that does the input and printing.

```python
n = int(input("Times table for: "))
for i in range(1, 13):
    print(f"{n} x {i} = {n * i}")
```

:::solution Show a sample solution
```python
# times.py: print a times table


def times_line(n, i):
    """Return one line of the times table for n, such as '7 x 3 = 21'."""
    return f"{n} x {i} = {n * i}"


def main():
    n = int(input("Times table for: "))
    for i in range(1, 13):
        print(times_line(n, i))


if __name__ == "__main__":
    main()
```
:::

## Exercise: plan a program, then write it

Plan a program for this problem before you write any of it.

> You are ordering pizza for a party. Each pizza has 8 slices, and you can only order whole pizzas. Delivery costs $5.00, but it is free if the pizzas cost $50.00 or more. Ask for the number of guests, how many slices each guest will eat, and the price of one pizza. Print how many pizzas to order, the total cost, and each guest's equal share of the cost.

Make a table like the one for the van rental, with one row for each function, and check it against the four questions. Then write the program from your plan, in a file named `pizza.py`.

```text
Guests: 10
Slices per guest: 3
Price of one pizza: 14.50
Pizzas to order: 4
Total cost: $58.00
Each guest pays: $5.80
```

With 5 guests, 2 slices each, and the same price, you should order 2 pizzas for $34.00, and each guest pays $6.80.

:::solution Show a sample plan and program
Here is one plan. Yours may divide the work differently and still be a good one.

| Function | Parameters | Returns |
|---|---|---|
| `pizzas_needed` | `guests`, `slices_each` | The number of whole pizzas to order |
| `order_cost` | `pizzas`, `price` | The cost of the order with any delivery charge, in dollars |
| `main` | none | Nothing. It handles the input and the printing. |

```python
# pizza.py: work out a pizza order for a party

SLICES_PER_PIZZA = 8
DELIVERY = 5.00
FREE_DELIVERY_AT = 50.00


def pizzas_needed(guests, slices_each):
    """Return how many whole pizzas give every guest enough slices."""
    slices = guests * slices_each
    pizzas = slices // SLICES_PER_PIZZA
    if slices % SLICES_PER_PIZZA > 0:
        pizzas += 1
    return pizzas


def order_cost(pizzas, price):
    """Return the cost of an order in dollars, with any delivery charge."""
    cost = pizzas * price
    if cost < FREE_DELIVERY_AT:
        cost += DELIVERY
    return cost


def main():
    guests = int(input("Guests: "))
    slices_each = int(input("Slices per guest: "))
    price = float(input("Price of one pizza: "))

    pizzas = pizzas_needed(guests, slices_each)
    cost = order_cost(pizzas, price)
    print(f"Pizzas to order: {pizzas}")
    print(f"Total cost: ${cost:,.2f}")
    print(f"Each guest pays: ${cost / guests:,.2f}")


if __name__ == "__main__":
    main()
```
Each guest's share is one division, so this plan leaves it in `main`. The two rules that are easy to get wrong, rounding up to whole pizzas and free delivery, each have their own function, so each can be checked separately.
:::

## Key terms

- **Docstring**: A string at the start of a function's body that describes what the function does, its parameters, and what it returns.
- **Scope**: The part of a program where a variable can be used.
- **Local variable**: A variable created inside a function, which exists only while that function runs.
- **Global variable**: A variable created outside any function.
- **Constant**: A value set once and never changed, named in capital letters by convention.
- **Decomposition**: Breaking a problem into smaller pieces that can each be solved, and checked, on their own.
- **main()**: By convention, the function that runs a program by handling input, calling other functions, and printing the results.
