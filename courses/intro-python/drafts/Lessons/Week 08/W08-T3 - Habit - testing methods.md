# Week 8: Habit: testing methods

**Introduction to Programming in Python** · Building larger programs

Testing a function is simple: call it, and check what it returns. Testing a class takes one more idea, because an object has **state**, the values of its attributes, and its methods change that state. A test of a method has to set up an object, call the method, and then check either what the method returned or how the object changed. This lesson shows how, and finishes the testing habits you have been building since Week 4.

## The class to test

Here is a shopping cart that stores item names and prices in a dictionary.

```python
# cart.py: a shopping cart


class Cart:
    """A shopping cart of item names and prices."""

    def __init__(self):
        self.items = {}

    def add(self, name, price):
        """Add an item to the cart, or replace its price if it is already there."""
        if price < 0:
            raise ValueError("price cannot be negative")
        self.items[name] = price

    def remove(self, name):
        """Remove an item from the cart. Raise KeyError if it is not there."""
        del self.items[name]

    def total(self):
        """Return the total price of the items in the cart."""
        return sum(self.items.values())

    def __str__(self):
        return f"Cart with {len(self.items)} items, total ${self.total():.2f}"
```

## Arrange, act, assert

Most tests of a method follow the same three steps, often called **arrange, act, assert**.

1. **Arrange:** create an object and put it in the state the test needs.
2. **Act:** call the method being tested.
3. **Assert:** check the result, or the object's state afterward.

```python
from cart import Cart


def test_add_stores_item():
    cart = Cart()                          # Arrange
    cart.add("coffee", 3.50)               # Act
    assert cart.items == {"coffee": 3.50}  # Assert
```

Notice that `add` returns nothing. The only way to test it is to look at the object afterward. Methods that change an object are tested by checking the change.

Import the class, not its methods: `from cart import Cart`. Each test then makes its own objects.

## A fresh object for every test

Each test should create its own objects and never rely on objects left over from another test. pytest can run tests in any order, or just one of them, so a test that only passes after some other test has run is a bug waiting to happen.

When several tests need an object in the same starting state, write a small helper function that builds it. Its name should **not** start with `test_`, so that pytest does not run it as a test.

```python
def make_cart():
    """Return a cart holding coffee and a bagel, for use in tests."""
    cart = Cart()
    cart.add("coffee", 3.50)
    cart.add("bagel", 2.25)
    return cart


def test_total():
    cart = make_cart()
    assert cart.total() == 5.75


def test_remove():
    cart = make_cart()
    cart.remove("coffee")
    assert cart.items == {"bagel": 2.25}
    assert cart.total() == 2.25
```

Each call to `make_cart()` returns a brand-new cart, so `test_remove` taking the coffee out cannot affect `test_total`. (pytest has a feature called **fixtures** for this job, which you will meet in later courses. A plain helper function does the same thing and has nothing new to learn.)

## What to test in a class

Work through the class one method at a time, and for each, use the same list as for functions: ordinary cases, boundaries, and bad input. On top of that, a class has a few checks of its own.

- **The starting state.** Is a new object set up correctly?

    ```python
    def test_new_cart_is_empty():
        cart = Cart()
        assert cart.items == {}
        assert cart.total() == 0
    ```

- **Bad input that should raise.** Use `pytest.raises`, as in Week 7. Remember `import pytest` at the top of the file.

    ```python
    def test_remove_missing_item_raises():
        cart = make_cart()
        with pytest.raises(KeyError):
            cart.remove("muffin")


    def test_negative_price_raises():
        cart = Cart()
        with pytest.raises(ValueError):
            cart.add("coupon", -1.00)
    ```

- **Methods working together.** After `remove`, is `total` still right? `test_remove` above checks both, because a bug often shows up only in the combination.
- **`__str__`.** Call `str()` on the object, which runs its `__str__` method, and compare.

    ```python
    def test_str():
        assert str(make_cart()) == "Cart with 2 items, total $5.75"
    ```

- **Objects are independent.** Changing one object must not change another.

    ```python
    def test_carts_are_separate():
        first = Cart()
        second = Cart()
        first.add("juice", 4.00)
        assert second.items == {}
    ```

## A bug only that last test catches

That last test may look pointless. Of course two carts are separate. But here is a mistake many people make when they start writing classes: setting up an attribute in the class body instead of in `__init__`.

```python
class Cart:
    """A shopping cart of item names and prices."""

    items = {}      # Wrong: one dictionary shared by every cart
```

Every method still runs, and a quick test in the terminal looks fine. But there is now only one dictionary, shared by every cart, so adding juice to one cart adds it to all of them. Run the tests:

```text
FAILED test_cart.py::test_carts_are_separate - AssertionError: assert {'bagel...
FAILED test_cart.py::test_str - AssertionError: assert 'Cart with 3 ..., tota...
2 failed, 6 passed in 0.03s
```

`test_carts_are_separate` fails, as it should, and pytest's details show the second cart holding coffee, a bagel, and juice, all put there by other tests. `test_str` fails too, because the cart has picked up a third item from earlier tests. Which tests fail depends on the order they run in, a sure sign that objects are sharing data. Every attribute that belongs to one object must be created on `self` in `__init__`.

## Running all your tests

From now on, a project may have several modules and several test files. `pytest` with no arguments runs them all. To run just one file, name it: `pytest test_cart.py`. To run just one test, add its name: `pytest test_cart.py::test_remove`. That is handy when you are fixing one failing test and do not want to scroll past the others.

## Exercise: test the counter

Write `test_counter.py` for the `Counter` class from the last lesson. Include tests for the default starting value, a custom starting value, `click`, `reset` after several clicks, `__str__`, and two counters being independent.

:::solution Show sample tests
```python
from counter import Counter


def test_starts_at_zero():
    assert Counter().count == 0


def test_custom_start():
    assert Counter(10).count == 10


def test_click_adds_one():
    door = Counter()
    door.click()
    assert door.count == 1


def test_reset_after_clicks():
    door = Counter(5)
    door.click()
    door.click()
    door.reset()
    assert door.count == 0


def test_str():
    door = Counter(3)
    assert str(door) == "Count: 3"


def test_counters_are_separate():
    front = Counter()
    back = Counter()
    front.click()
    assert back.count == 0
```
:::

## Key terms

- **State**: The values of an object's attributes at a given moment.
- **Arrange, act, assert**: The three steps of a typical test: set up the objects, call the code being tested, and check the result.
- **Helper function**: In a test file, a function that builds objects for tests, named without `test_` so that pytest does not run it.
- **Fixture**: pytest's built-in way of supplying objects to tests, an alternative to helper functions.
