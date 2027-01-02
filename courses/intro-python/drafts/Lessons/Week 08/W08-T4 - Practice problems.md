# Week 8: Practice problems

**Introduction to Programming in Python** · Building larger programs

These four short problems give you more practice with this week's Python. Each one asks for a small class, or a method added to one, and most take only a few lines. They are meant to be quick: if a lab is a full workout, these are the warm-up.

## How to check your answers

Write all four answers in one file named `practice.py`, in your `cosc-python-week8` repository, using the exact names given below. Your repository also has a file named `check_week8.py`, which makes objects from your classes, calls their methods, and compares the results with the right answers. Run it in the terminal whenever you like.

```bash
python check_week8.py
```

```text
Problem 1: passed
Problem 2: not yet. Rectangle(3, 4).perimeter() should give 14, but gave 7
Problem 3: not started (practice.py has no Light)
Problem 4: not started (practice.py has no Playlist)
1 of 4 problems passed.
```

Use the exact class, attribute, and method names given, and give each class and method a docstring. If `check_week8.py` is missing from your repository, [download it here](/files/check_week8.py) and drag it into the Explorer.

Try each problem before you open its sample solution. Commit `practice.py` as you finish each one.

> **Instructor note**: Practice problems were added on 2027-01-02. The check file is `content/files/check_week8.py`, and the starter repository for this week should include a copy. It prints a pass count but reports nothing to Canvas, so whether these count toward a grade, and how, is not decided.

## Problem 1: a rectangle class

Write a class `Rectangle` whose `__init__` takes `width` and `height` and stores them as attributes with those names. Give it a method `area()`, which returns the rectangle's area. For example, `Rectangle(3, 4).area()` returns `12`.

The sample solution is shown with Problem 2.

## Problem 2: more rectangle methods

Add two methods to `Rectangle`. `perimeter()` returns the distance around the rectangle. `__str__` returns a description in the form `3 by 4 rectangle`.

:::solution Show a sample solution
```python
class Rectangle:
    """A rectangle with a width and a height."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Return the rectangle's area."""
        return self.width * self.height

    def perimeter(self):
        """Return the distance around the rectangle."""
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"{self.width} by {self.height} rectangle"
```
:::

## Problem 3: a light switch

Write a class `Light` whose `__init__` takes no arguments besides `self` and sets an attribute `is_on` to `False`. Give it a method `toggle()`, which switches `is_on` from `False` to `True`, or from `True` to `False`.

:::solution Show a sample solution
```python
class Light:
    """A light that can be switched on and off."""

    def __init__(self):
        self.is_on = False

    def toggle(self):
        """Switch the light on if it is off, or off if it is on."""
        self.is_on = not self.is_on
```
`not self.is_on` is `True` when the light is off and `False` when it is on, so one line handles both cases.
:::

## Problem 4: a playlist

Write a class `Playlist` whose `__init__` takes a `name`, stores it, and sets an attribute `songs` to an empty list. Give it a method `add(title)`, which adds a song title to the end of `songs`, and a method `count()`, which returns the number of songs. Two playlists must not share their songs.

:::solution Show a sample solution
```python
class Playlist:
    """A named list of songs."""

    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, title):
        """Add a song to the end of the playlist."""
        self.songs.append(title)

    def count(self):
        """Return the number of songs in the playlist."""
        return len(self.songs)
```
Creating the list inside `__init__` gives each playlist its own.
:::
