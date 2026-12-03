# Week 8: Attributes, methods, and __init__

**Introduction to Programming in Python** · Building larger programs

The `Book` class in the last lesson held data, but it could not **do** anything. The real power of a class comes from **methods**: functions defined inside the class, which work on the object's own attributes. This lesson looks closely at `__init__`, explains the mysterious `self`, and shows how to write methods, including one that teaches an object how to print itself.

## A class with methods

Here is a class for rectangles.

```python
class Rectangle:
    """A rectangle with a width and a height."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Return the area of the rectangle."""
        return self.width * self.height

    def perimeter(self):
        """Return the distance around the rectangle."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Return True if the width and height are equal."""
        return self.width == self.height
```

A method is called on an object with a dot, just like `upper()` on a string.

```python
r = Rectangle(3, 4)
print(r.area(), r.perimeter(), r.is_square())
```

```text
12 14 False
```

Notice that `area` needs no arguments in the call. It already has everything it needs: the rectangle's own width and height.

## What self means

Every method's first parameter is `self`, and it refers to the object the method was called on. When you write `r.area()`, Python calls the `area` function from the `Rectangle` class and passes `r` in as `self`. In fact, `r.area()` is shorthand for `Rectangle.area(r)`. Inside the method, `self.width` means "this rectangle's width".

That is how one class can serve many objects. With two rectangles, `a.area()` and `b.area()` run the same code, but `self` is `a` the first time and `b` the second, so each gets its own answer.

`self` is only a convention, but it is such a strong one that you should never call it anything else. And forgetting it is a common mistake: a method defined as `def area():` gives `TypeError: Rectangle.area() takes 0 positional arguments but 1 was given` when called, because Python always passes the object.

## `__init__`, in detail

`__init__` is a special method that Python calls automatically when a new object is made. Its job is to set up the object's attributes. When you write `Rectangle(3, 4)`, Python:

1. creates a new, empty `Rectangle` object,
2. calls `__init__` with the new object as `self`, and 3 and 4 as `width` and `height`,
3. gives you back the object.

The line `self.width = width` looks repetitive, but its two sides are different things. On the right, `width` is the parameter, a local variable that disappears when `__init__` ends. On the left, `self.width` is an attribute, stored in the object for as long as the object exists. Copying parameters into attributes is how the object remembers them.

`__init__` is also the place to check that the values make sense, so that an object can never be created in a broken state.

```python
    def __init__(self, width, height):
        if width < 0 or height < 0:
            raise ValueError("sides cannot be negative")
        self.width = width
        self.height = height
```

Attributes do not have to come from parameters. A shopping cart starts empty every time, so its `__init__` takes no arguments besides `self`.

```python
class Cart:
    """A shopping cart of items and their prices."""

    def __init__(self):
        self.items = []
```

## Methods that change an object

Some methods return a value. Others change the object's attributes, so that the object remembers the change. This is something plain functions could not easily do.

```python
    def scale(self, factor):
        """Multiply the width and height by factor."""
        self.width *= factor
        self.height *= factor
```

```python
r = Rectangle(3, 4)
r.scale(2)
print(r.width, r.height, r.area())
```

```text
6 8 48
```

The cart is all about change: adding items is its whole purpose.

```python
    def add(self, name, price):
        """Add an item with the given price to the cart."""
        self.items.append([name, price])

    def total(self):
        """Return the total price of everything in the cart."""
        total = 0
        for name, price in self.items:
            total += price
        return total
```

```python
cart = Cart()
cart.add("coffee", 3.50)
cart.add("bagel", 2.25)
print(cart.total())
```

```text
5.75
```

A good rule of thumb, the same one as for functions: a method should either **return** a value or **change** the object, not both. `area()` returns, `scale()` changes. Then a reader can tell from the name what a call will do.

## Printing nicely with `__str__`

Another special method, `__str__`, says what an object should look like as a string. `print()` and f-strings call it automatically. It must return a string.

```python
    def __str__(self):
        return f"Rectangle {self.width} by {self.height}"
```

```python
r = Rectangle(6, 8)
print(r)
```

```text
Rectangle 6 by 8
```

Methods with two underscores on each side of their name, like `__init__` and `__str__`, are called **special methods** or **dunder methods** (from "double underscore"). You never call them directly. Python calls them for you at the right moment.

## A common mistake

Forgetting the parentheses on a method call does not run the method.

```python
print(r.area)
```

```text
<bound method Rectangle.area of <__main__.Rectangle object at 0x7f7b9bf36e40>>
```

Without parentheses, `r.area` is the method itself, not its result. If you see "bound method" in your output, look for missing `()`.

## Exercise: a counter

Write a class `Counter`, like the clicker a doorkeeper uses to count people coming in. Its `__init__` should take an optional starting value, defaulting to 0. Give it a method `click()` that adds 1 to the count, a method `reset()` that sets it back to 0, and a `__str__` that returns something like `Count: 3`.

:::solution Show a sample solution
```python
class Counter:
    """A clicker that counts up from a starting value."""

    def __init__(self, start=0):
        self.count = start

    def click(self):
        """Add 1 to the count."""
        self.count += 1

    def reset(self):
        """Set the count back to 0."""
        self.count = 0

    def __str__(self):
        return f"Count: {self.count}"


door = Counter()
door.click()
door.click()
door.click()
print(door)
```
:::

## Exercise: book methods

Add two methods to the `Book` class from the last lesson: `reading_time(pages_per_hour)`, which returns how many hours the book takes to read, and `__str__`, which returns something like `Debugging for Beginners by Ada Byron`.

:::solution Show a sample solution
```python
    def reading_time(self, pages_per_hour):
        """Return the hours needed to read the book at the given speed."""
        return self.pages / pages_per_hour

    def __str__(self):
        return f"{self.title} by {self.author}"
```
:::

## Key terms

- **Method**: A function defined inside a class, called on an object with a dot.
- **self**: The first parameter of every method, which refers to the object the method was called on.
- **`__init__`**: The special method Python calls to set up a new object's attributes when the object is created.
- **`__str__`**: The special method that returns an object's string form, used by `print()` and f-strings.
- **Special method**: A method whose name begins and ends with two underscores, which Python calls automatically. Also called a dunder method.
