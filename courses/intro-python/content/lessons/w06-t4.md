# Week 6: Habit: refactoring with tests

**Introduction to Programming in Python** · Functions and data

Last week you wrote tests to check that a function gives the right answers. Tests have a second use that matters just as much: they let you change code that already works without fear of breaking it. Improving how code is written without changing what it does is called **refactoring**, and it is this week's habit. The lesson ends with a brief look at a related practice, writing a test before the code it checks.

## A function that works

Suppose an online shop charges for shipping by weight. Packages under 1 pound cost $4.00. Packages from 1 pound up to 5 pounds cost $7.50. Heavier packages cost $7.50 plus $1.25 for each pound over 5. Here is a function for those rules, in `shipping.py`.

```python
def shipping_cost(weight):
    """Return the shipping cost in dollars for a package of weight pounds."""
    if weight < 1:
        return 4.00
    elif weight <= 5:
        return 7.50
    else:
        return 7.50 + 1.25 * (weight - 5)
```

Its tests are in `test_shipping.py`. There is one for each rule and one for each boundary, where one rule hands over to the next.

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

```text
5 passed in 0.01s
```

## Refactoring

The function works, but it could be better written. The rates are **magic numbers**, values in the code with no name to say what they mean, and `7.50` appears twice. If the shop raises its prices, someone has to hunt for every copy. A refactoring moves the rates into constants.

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

Run `pytest`, and it still reports 5 passed. That result is the reason to have tests before you refactor. The function's lines have nearly all changed, yet the tests show in a second that it still gives the same answers. Without them, every tidy-up is a gamble.

Refactoring follows a simple routine, listed here in the order you do it.

1. **Start with passing tests.** If the tests fail before you begin, fix the code first.
2. **Make one small change.** Rename a variable, move a number into a constant, or move a few lines into a function.
3. **Run the tests.** If one fails, the mistake is in the change you just made, so it is easy to find.
4. **Commit, then repeat.**

Common reasons to refactor are a magic number, a name that no longer says what a variable holds, the same lines written twice, and a function that has grown to do several jobs.

## Writing a test first

So far you have written each function and then its tests. Many programmers sometimes work the other way around: they write a test **first**, watch it fail, and only then write the code. This is called **test-driven development**, or TDD. It is introduced here so that you know what it is. You are not required to work this way in this course.

A change in the requirements is a good moment to try it. Suppose the shop decides that packages over 20 pounds go by freight, at a flat $40.00. Start by writing the new rule down as a test.

```python
def test_freight():
    assert shipping_cost(25) == 40.00
```

Run `pytest`. The new test fails, because the function does not know the rule yet.

```text
FAILED test_shipping.py::test_freight - assert 32.5 == 40.0
========================= 1 failed, 5 passed in 0.03s ==========================
```

Seeing the test fail is useful. It shows that the test really checks something, since a test that has never failed might pass no matter what the code does. Now change the function until all six tests pass.

```python
FREIGHT_RATE = 40.00


def shipping_cost(weight):
    """Return the shipping cost in dollars for a package of weight pounds."""
    if weight > 20:
        return FREIGHT_RATE
    if weight < 1:
        return LIGHT_RATE
    cost = BASE_RATE
    if weight > 5:
        cost += EXTRA_PER_POUND * (weight - 5)
    return cost
```

```text
6 passed in 0.01s
```

The five old tests confirm that the new rule did not break the old ones. Writing the test first also made you decide exactly what the function should return before you thought about how. If you cannot write the test because you do not know the right answer, such as whether exactly 20 pounds is freight, you have found a gap in the instructions, and it is better to find it now than after the code is written.

Programmers who work this way often describe it as a cycle called **red, green, refactor**: write a failing test, make it pass, then tidy the code while the tests stay green.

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

- **Refactor**: To change how code is written without changing what it does.
- **Magic number**: A number in code whose meaning is not explained by a name.
- **Test-driven development (TDD)**: Writing a test before the code that makes it pass.
- **Red, green, refactor**: The TDD cycle of writing a failing test, making it pass, and then tidying the code while the tests keep passing.
