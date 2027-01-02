# Week 6: Habit: writing the test first

**Introduction to Programming in Python** · Functions and data

Last week you wrote a function, then wrote tests for it. This week, try it the other way around: write the tests **first**, watch them fail, and only then write the function. This is called **test-driven development**, or TDD. It sounds backward, but it makes you decide exactly what the function should do before you get lost in how to do it, and it means every line of the function exists to make some test pass.

## The cycle

Test-driven development repeats three short steps, often called red, green, refactor, after the colors many test tools use.

1. **Red.** Write a test for one thing the function should do. Run it and watch it fail.
2. **Green.** Write the simplest code that makes the test pass. Run all the tests.
3. **Refactor.** Tidy the code up, if it needs it, without changing what it does. Run the tests again to make sure they still pass.

Then go back to step 1 with the next thing the function should do.

## The specification

Suppose an online shop charges for shipping by weight:

- packages under 1 pound cost $4.00,
- packages from 1 pound up to 5 pounds cost $7.50,
- heavier packages cost $7.50 plus $1.25 for each pound over 5.

Before any code, turn the rules into examples whose answers you work out by hand. Include the boundaries, because "up to 5 pounds" leaves you wondering whether exactly 5 counts. Decide now (here, it costs $7.50) and write the decision down as a test.

| Weight (pounds) | Cost | Why |
|---|---|---|
| 0.5 | 4.00 | Under 1 pound |
| 1 | 7.50 | Boundary: exactly 1 is not under 1 |
| 3 | 7.50 | Between 1 and 5 |
| 5 | 7.50 | Boundary: nothing over 5 yet |
| 9 | 12.50 | 7.50 + 4 × 1.25 |

## Red: write the tests

Create `test_shipping.py`, one test per row.

```python
from shipping import shipping_cost


def test_light_package():
    assert shipping_cost(0.5) == 4.00


def test_exactly_one_pound():
    assert shipping_cost(1) == 7.50


def test_medium_package():
    assert shipping_cost(3) == 7.50


def test_exactly_five_pounds():
    assert shipping_cost(5) == 7.50


def test_heavy_package():
    assert shipping_cost(9) == 12.50
```

Run `pytest`. There is no `shipping.py` yet, so pytest cannot even import the function.

```text
E   ModuleNotFoundError: No module named 'shipping'
```

That is a failure, but not a useful one yet. Create `shipping.py` with just enough to import: the function's `def` line and its docstring, returning 0.

```python
def shipping_cost(weight):
    """Return the shipping cost in dollars for a package of weight pounds."""
    return 0
```

Run `pytest` again. Now every test runs, and every test fails.

```text
FAILED test_shipping.py::test_light_package - assert 0 == 4.0
FAILED test_shipping.py::test_exactly_one_pound - assert 0 == 7.5
FAILED test_shipping.py::test_medium_package - assert 0 == 7.5
FAILED test_shipping.py::test_exactly_five_pounds - assert 0 == 7.5
FAILED test_shipping.py::test_heavy_package - assert 0 == 12.5
============================== 5 failed in 0.03s ===============================
```

Seeing the tests fail matters. A test that has never failed might not be testing anything. A misspelled function name or a forgotten `assert` makes a test pass no matter what the code does.

## Green: make them pass

Now write the function, aiming only to make the tests pass.

```python
def shipping_cost(weight):
    """Return the shipping cost in dollars for a package of weight pounds."""
    if weight < 1:
        return 4.00
    elif weight < 5:
        return 7.50
    else:
        return 7.50 + 1.25 * (weight - 5)
```

```text
5 passed in 0.01s
```

Five green tests. If one had stayed red, the test name would tell you which rule your code had wrong. In practice, you would usually work one test at a time: write `test_light_package`, make it pass, then write the next. Writing all five at once is fine for a function this small.

## Refactor: tidy up

The code works, but the rates are **magic numbers**, values in the code with no name to say what they mean. If the shop raises its prices, someone has to hunt for them. Move them into constants, and simplify the branches while you are at it.

```python
BASE_RATE = 7.50
LIGHT_RATE = 4.00
EXTRA_PER_POUND = 1.25


def shipping_cost(weight):
    """Return the shipping cost in dollars for a package of weight pounds."""
    if weight < 1:
        return LIGHT_RATE
    cost = BASE_RATE
    if weight > 5:
        cost += EXTRA_PER_POUND * (weight - 5)
    return cost
```

Run `pytest`: still 5 passed. This is the real reward of having tests. You can change code with confidence, because the tests tell you at once if you broke something. Without them, every tidy-up is a gamble.

## When the requirements change

The shop decides that packages over 20 pounds need freight, at a flat $40.00. With TDD, the change starts with a test, `assert shipping_cost(25) == 40.00`, which fails. Then you change the code until all six tests pass. The old tests make sure the new rule did not break the old ones.

## What to test first

When you sit down to write a new function, write tests for:

1. **The simplest ordinary case.** It gets the structure of the function in place.
2. **Each rule in the specification,** one test each.
3. **Every boundary,** where one rule hands over to the next.
4. **Unusual inputs,** such as 0, an empty list, or an empty string. Decide what should happen and write it down as a test.

If you find yourself unable to write a test because you do not know what the right answer is, you have found a hole in the specification. That is much better to discover now than after the code is written.

## Exercise: add the freight rule

Starting from the refactored `shipping.py` and `test_shipping.py` above, use the red, green, refactor cycle to add the freight rule: packages over 20 pounds cost $40.00. Write the test first and watch it fail. Is exactly 20 pounds freight? Decide, add a test for it, and say in the docstring what you decided.

:::solution Show a sample solution
Two new tests, written first:

```python
def test_freight():
    assert shipping_cost(25) == 40.00


def test_exactly_twenty_pounds_is_not_freight():
    assert shipping_cost(20) == 7.50 + 1.25 * 15
```

Then the code:

```python
FREIGHT_RATE = 40.00


def shipping_cost(weight):
    """Return the shipping cost in dollars for a package of weight pounds.

    Packages over 20 pounds (but not exactly 20) are sent by freight.
    """
    if weight > 20:
        return FREIGHT_RATE
    if weight < 1:
        return LIGHT_RATE
    cost = BASE_RATE
    if weight > 5:
        cost += EXTRA_PER_POUND * (weight - 5)
    return cost
```
Writing the expected value as `7.50 + 1.25 * 15` shows where the number comes from. Either decision about exactly 20 pounds is fine, as long as the test and the docstring agree.
:::

## Exercise: split a long function

Refactoring is also how you fix a function that has grown too long. The function below works, and its tests pass, but it does several jobs at once: it reads the lines, adds up the order, finds the most-ordered item, works out a discount, and builds the message. Save it as `orders.py`.

```python
# orders.py: summarize an online order


def order_summary(text):
    """Return a one-line summary of an order.

    text: one line per item, such as "mug,2,8.50", giving the item,
    the quantity, and the price of each.
    """
    units = 0
    subtotal = 0
    top_item = ""
    top_quantity = 0
    for line in text.splitlines():
        fields = line.split(",")
        quantity = int(fields[1])
        price = float(fields[2])
        units += quantity
        subtotal += quantity * price
        if quantity > top_quantity:
            top_item = fields[0]
            top_quantity = quantity
    if subtotal >= 100:
        discount = subtotal * 0.10
    else:
        discount = 0
    total = subtotal - discount
    return f"{units} items, mostly {top_item}: ${total:.2f}"
```

Save its tests as `test_orders.py`, and run `pytest` to check that all four pass.

```python
from orders import order_summary


def test_small_order():
    assert order_summary("mug,2,8.50\npen,6,1.50") == "8 items, mostly pen: $26.00"


def test_large_order_gets_discount():
    assert order_summary("lamp,3,40.00") == "3 items, mostly lamp: $108.00"


def test_exactly_100_gets_discount():
    assert order_summary("lamp,2,50.00") == "2 items, mostly lamp: $90.00"


def test_tie_goes_to_first_item():
    assert order_summary("mug,2,8.50\npen,2,1.50") == "4 items, mostly mug: $20.00"
```

Split `order_summary` into smaller functions that each do one job, without changing what it returns. Decide for yourself what the pieces are. Work in this order.

1. List the jobs the function does, and choose a name, parameters, and a return value for each, as you did when planning a program in Week 4.
2. Move **one** job into its own function, and call it from `order_summary`. Run `pytest`. If a test fails, the mistake is in the change you just made, so fix it before you go on.
3. Commit, then repeat step 2 with the next job.
4. When you have finished, write at least one test for each new function.

Do not edit the four original tests. They are your evidence that `order_summary` still does what it did before.

:::solution Show a sample solution
This is one way to divide the work. Other divisions are fine, as long as each function does one job and the original tests still pass.

```python
# orders.py: summarize an online order

DISCOUNT_RATE = 0.10
DISCOUNT_AT = 100


def parse_order(text):
    """Return a list of [item, quantity, price] lists, one per line of text."""
    order = []
    for line in text.splitlines():
        fields = line.split(",")
        order.append([fields[0], int(fields[1]), float(fields[2])])
    return order


def count_units(order):
    """Return the total quantity of all the items in an order."""
    units = 0
    for item, quantity, price in order:
        units += quantity
    return units


def order_subtotal(order):
    """Return the cost of an order in dollars, before any discount."""
    subtotal = 0
    for item, quantity, price in order:
        subtotal += quantity * price
    return subtotal


def most_ordered(order):
    """Return the item with the largest quantity, or the first if there is a tie."""
    top_item = ""
    top_quantity = 0
    for item, quantity, price in order:
        if quantity > top_quantity:
            top_item = item
            top_quantity = quantity
    return top_item


def discount(subtotal):
    """Return the discount in dollars on an order that costs subtotal."""
    if subtotal >= DISCOUNT_AT:
        return subtotal * DISCOUNT_RATE
    return 0


def order_summary(text):
    """Return a one-line summary of an order.

    text: one line per item, such as "mug,2,8.50", giving the item,
    the quantity, and the price of each.
    """
    order = parse_order(text)
    subtotal = order_subtotal(order)
    total = subtotal - discount(subtotal)
    return f"{count_units(order)} items, mostly {most_ordered(order)}: ${total:.2f}"
```

These are some of the new tests, with the new functions added to the import line:

```python
def test_parse_order():
    assert parse_order("mug,2,8.50") == [["mug", 2, 8.50]]


def test_no_discount_just_below_100():
    assert discount(99.99) == 0


def test_discount_at_100():
    assert round(discount(100), 2) == 10.00
```
The new version has more lines, and it loops over the order several times instead of once. In return, `order_summary` now reads like a list of steps, and the discount rule can be tested with a single number instead of a made-up order.
:::

## Key terms

- **Test-driven development (TDD)**: Writing a test before the code that makes it pass.
- **Red, green, refactor**: The TDD cycle: write a failing test, make it pass, then tidy the code while keeping the tests passing.
- **Specification**: A description of exactly what a function or program should do.
- **Refactor**: To change how code is written without changing what it does.
- **Magic number**: A number in code whose meaning is not explained by a name.
