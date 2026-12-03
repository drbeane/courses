# Week 8: Classes and objects

**Introduction to Programming in Python** · Building larger programs

You have been using objects since Week 1 without the name. A string is an object: it holds some data, the characters, and it has methods that work on that data, like `upper()` and `split()`. A list is an object too, with its items and its `append()` and `sort()` methods. This week you will learn to design your own kinds of object, using **classes**. Classes let you bundle data and the functions that work on it into one tidy package, and they are how most large programs are organized.

## Objects you already know

Every value in Python is an object, and every object has a **type**, which says what kind of thing it is. `type()` tells you.

```python
print(type("hello"))
print(type([1, 2, 3]))
print(type(3.5))
```

```text
<class 'str'>
<class 'list'>
<class 'float'>
```

Notice the word `class`. A **class** is the definition of a kind of object: what data each one holds and what methods it has. `str` is a class. Each particular string, like `"hello"`, is an **object**, or **instance**, of that class. There is one `str` class, and millions of strings.

## Why define your own?

Suppose a program keeps track of books. With what you know so far, you might store each book as a dictionary.

```python
book = {"title": "Debugging for Beginners", "author": "Ada Byron", "pages": 212}
```

That works, but nothing stops one book being written with the key `"Title"` and another with `"name"`, and the functions that work on books are scattered around the program, separate from the data. A class lets you say, once, exactly what a book is.

## Defining a class

A class is defined with the keyword `class`, followed by its name and a colon. Class names are written in **CapWords** style, each word capitalized, with no underscores, which makes them easy to tell apart from functions and variables.

```python
class Book:
    """A book on a shelf."""

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
```

The function inside, `__init__` (with two underscores on each side), says how to set up a new book. You will look at it closely in the next lesson. For now, read it as: "a new book is given a title, an author, and a number of pages, and keeps all three."

## Making objects

To make an object of a class, call the class as if it were a function, passing what `__init__` needs (everything after `self`).

```python
mine = Book("Debugging for Beginners", "Ada Byron", 212)
yours = Book("The Off-by-One Mystery", "Alan Church", 301)
```

Each call creates a new, separate `Book` object. The values stored in an object are its **attributes**, and you get at them with a dot, the way you have been calling methods.

```python
print(mine.title)
print(yours.pages)
```

```text
Debugging for Beginners
301
```

Attributes can be changed by assigning to them, like variables: `mine.pages = 220`. Asking for an attribute the object does not have, such as `mine.price`, raises an `AttributeError`.

## Objects in lists

Objects can go anywhere other values can: in variables, in lists, as arguments to functions, as return values. A list of objects is very common.

```python
shelf = [mine, yours]
total = 0
for book in shelf:
    total += book.pages
print(f"{total} pages to read")
```

```text
513 pages to read
```

Compare `book.pages` with `book["pages"]`: shorter, and if you misspell it, Python tells you with an `AttributeError` instead of silently making a new dictionary key.

## Printing an object

Try printing a book.

```python
print(mine)
```

```text
<__main__.Book object at 0x7fc3f1456e40>
```

Python does not know how you would like a book shown, so it prints the class name and where the object is stored in memory (the number will differ on your computer). In the next lesson you will teach your class to print itself nicely.

## Exercise: a class for movies

Define a class `Movie` whose `__init__` takes a title, a year, and a running time in minutes, and stores them as attributes. Make a list of three movies, then loop over it to print each title, and finally print the total running time in hours and minutes, like `5 h 42 min`.

:::solution Show a sample solution
```python
class Movie:
    """A movie with a title, a year, and a running time in minutes."""

    def __init__(self, title, year, minutes):
        self.title = title
        self.year = year
        self.minutes = minutes


movies = [
    Movie("The Loop That Never Ended", 2019, 128),
    Movie("Return of the Traceback", 2021, 97),
    Movie("Off by One", 2024, 117),
]

total = 0
for movie in movies:
    print(movie.title)
    total += movie.minutes

print(f"{total // 60} h {total % 60} min")
```
The total is 342 minutes, which is 5 h 42 min.
:::

## Key terms

- **Class**: The definition of a kind of object, listing the data each object holds and the methods it has.
- **Object**: A value of some class, also called an **instance** of that class.
- **Attribute**: A value stored in an object, reached with a dot, as in `book.title`.
- **CapWords**: The naming style for classes, in which each word starts with a capital letter, as in `SavingsAccount`.
- **AttributeError**: The error raised when a program asks an object for an attribute it does not have.
