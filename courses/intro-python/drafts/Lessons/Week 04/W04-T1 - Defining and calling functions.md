# Week 4: Defining and calling functions

**Introduction to Programming in Python** · Functions and data

You have been calling functions since your first program: `print()`, `input()`, `len()`, `int()`. Each one packages up a job under a name, so you can use it without thinking about how it works inside. This week you will start writing your own. Functions are the main tool programmers use to break a big problem into small, understandable pieces, and they are what make code possible to test, which is this week's habit.

## Your first function

A function is defined with the keyword `def`, followed by a name, parentheses, and a colon. The indented lines below it are the function's **body**.

```python
def greet():
    print("Hello!")
    print("Welcome to Python.")
```

Run a file containing only this, and nothing happens. A `def` statement **defines** the function: it tells Python what the name `greet` means. The body runs only when the function is **called**, by writing its name followed by parentheses.

```python
def greet():
    print("Hello!")
    print("Welcome to Python.")

greet()
greet()
```

```text
Hello!
Welcome to Python.
Hello!
Welcome to Python.
```

Each call runs the whole body from the top. When the body finishes, the program continues from where the function was called.

A function must be defined before it is called. If the call to `greet()` came above the `def`, Python would stop with `NameError: name 'greet' is not defined`, because when it reached the call, it had not yet read the definition. For this reason, programs usually put all their function definitions near the top of the file.

## Why write functions?

Functions do three things for you.

- **They avoid repetition.** Code that is needed in several places is written once. If it needs to change, you change it in one place.
- **They give a name to an idea.** A line like `print_receipt()` tells the reader what happens, without making them read how. A well-named function is a kind of comment that cannot go out of date.
- **They break problems into pieces.** A 200-line program is hard to understand. Ten functions of 20 lines each, each doing one clear job, are much easier, and each one can be checked on its own.

## Giving a function information

Most functions need some information to do their job. A **parameter** is a variable, listed in the parentheses of the `def` line, that receives a value when the function is called.

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Ada")
greet("Grace")
```

```text
Hello, Ada!
Hello, Grace!
```

The value passed in a call, such as `"Ada"`, is called an **argument**. When `greet("Ada")` runs, the parameter `name` refers to `"Ada"` for the duration of that call. You will learn more about parameters, and about getting results back from a function, in the next lesson.

## Naming functions

Function names follow the same rules as variable names, and are written in snake case too. Because a function does something, its name is usually a verb or verb phrase: `print_menu`, `calculate_tax`, `get_age`. A name like `stuff` or `function1` tells the reader nothing.

## Functions in the debugger

Last week you used **Step Over** to run one line at a time. When the highlighted line calls one of your own functions, Step Over runs the whole function and pauses on the next line, which is usually what you want. **Step Into** (F11) instead goes inside the function and pauses on its first line, so you can watch it work. **Step Out** (Shift+F11) finishes the current function and pauses back where it was called.

While you are inside a function, the **Call Stack** section of the Run and Debug panel lists the chain of calls that led there. That is the same chain a traceback shows when an error happens inside a function, as you will see below.

## Tracebacks through functions

When an error happens inside a function, the traceback lists every call that led to it, oldest first.

```python
def show_average(total, count):
    print(total / count)

show_average(90, 0)
```

```text
Traceback (most recent call last):
  File "/workspaces/cosc-python-week4/average.py", line 4, in <module>
    show_average(90, 0)
    ~~~~~~~~~~~~^^^^^^^
  File "/workspaces/cosc-python-week4/average.py", line 2, in show_average
    print(total / count)
          ~~~~~~^~~~~~~
ZeroDivisionError: division by zero
```

The bottom entry is where the error happened: line 2, inside `show_average`. The entry above it shows how the program got there: the call on line 4, in `<module>`, which is Python's name for the main part of the file. Read it from the bottom, as always, and then look up the list to see which call passed in the bad value.

## Exercise: a banner function

Write a function named `banner` that takes one parameter, `title`, and prints it between two lines of equals signs, each as long as the title. Call it with two different titles.

```text
=====
Hello
=====
```

:::solution Show a sample solution
```python
def banner(title):
    line = "=" * len(title)
    print(line)
    print(title)
    print(line)

banner("Hello")
banner("Week 4: Functions")
```
:::

## Key terms

- **Function definition**: A `def` statement that gives a name to a block of code, without running it.
- **Function call**: Using a function's name followed by parentheses, which runs its body.
- **Parameter**: A variable in a function definition that receives a value when the function is called.
- **Argument**: A value passed to a function in a call.
- **Step Into**: A debugger command that pauses inside a function when the current line calls it.
- **Call stack**: The chain of function calls that led to the current line, shown in the debugger and in tracebacks.
