# Week 2: Habit: reading a traceback

**Introduction to Programming in Python** · Control flow

Your programs are getting longer, and longer programs have more places for mistakes to hide. This week's habit is reading Python's error messages carefully instead of guessing. An error message tells you what went wrong and exactly where, and a programmer who reads it first usually fixes the problem in a minute. One who skims past it and starts changing things at random can lose an hour.

## Two kinds of errors

Python reports problems at two different moments.

- A **syntax error** is found before the program runs at all. Python reads the whole file first, and if any line breaks the rules of the language, nothing runs. Not even the lines above the mistake.
- A **runtime error** happens while the program is running. The lines before it run normally, and the program stops at the line that fails. Runtime errors are also called **exceptions**.

There is also a third kind of mistake, which Python cannot report at all: a **logic error**, where the program runs without complaint but gives the wrong answer. Checking your results against known answers, as you did with the grade program, is how you catch those.

## Anatomy of a traceback

When a runtime error stops a program, Python prints a **traceback**. Here is the program that caused one.

```python
total_points = 450
num_quizzes = 0
average = total_points / num_quizzes
print(average)
```

```text
Traceback (most recent call last):
  File "/workspaces/cosc-python-week2/average.py", line 3, in <module>
    average = total_points / num_quizzes
              ~~~~~~~~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

Read it from the bottom up.

1. **The last line names the error and describes it.** `ZeroDivisionError` is the type of error, and `division by zero` is the message. This line alone often tells you what went wrong.
2. **The lines above it say where.** The file is `average.py`, the line is line 3, and Python shows you the line itself.
3. **The markers point at the exact spot.** The `^` and `~` characters underline the part of the line that failed: here, the division.
4. **The first line is always the same.** "Traceback (most recent call last)" just announces that a traceback follows.

The name "traceback" comes from what it does when programs are larger: it traces the error back through every step that led to it. Once you write functions in Week 4, tracebacks will list several places, one after another, with the line that actually failed at the bottom. The rule stays the same: start at the bottom.

## Common errors and what they mean

You will meet the same handful of errors over and over. Each example below shows the last line of the error message.

### SyntaxError

```python
if temperature > 80
    print("hot")
```

```text
  File "/workspaces/cosc-python-week2/weather.py", line 2
    if temperature > 80
                       ^
SyntaxError: expected ':'
```

The line is missing its colon. Python's syntax error messages have become much friendlier in recent versions, and they often name the fix directly. Notice that there is no "Traceback" line: the program never started.

Sometimes Python notices a syntax error a line or two after the real mistake, because the earlier line looked fine until Python reached the next one. A missing closing parenthesis is the usual cause. If the line Python points to looks correct, check the line above it.

Python even recognizes the `=` versus `==` mistake.

```text
    if score = 100:
       ^^^^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

### IndentationError

```text
    print("hot")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 2
```

The line after an `if` must be indented. The opposite mistake, indenting a line that should not be, gives `IndentationError: unexpected indent`.

### NameError

```text
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

Python does not know the name `totl`. Usually this is a typo, and Python often suggests the name you meant. It can also mean you used a variable before assigning it, or forgot the quotation marks around a string.

### TypeError

```text
TypeError: can only concatenate str (not "int") to str
```

An operation was given a value of the wrong type, here a string and an integer joined with `+`. Check the types of the values on that line. With `input()`, a missing `int()` or `float()` is the usual cause.

### ValueError

```text
ValueError: invalid literal for int() with base 10: 'twelve'
```

The type was right, but the value was not: `int()` accepts strings, but only ones that look like whole numbers. The message shows the value that caused the trouble, in quotes.

### ZeroDivisionError

As above: the program divided by zero. The fix is usually an `if` statement that checks for zero before dividing.

## A routine for any error

When an error appears, work through these steps in order.

1. **Read the last line.** What kind of error is it, and what does the message say?
2. **Go to the line number.** Look at that line, and the line just above it.
3. **Check the values on that line.** If the message is about types or values, work out what each variable holds at that moment. Adding a temporary `print()` just above the failing line, such as `print(type(width), width)`, shows you.
4. **Make one change, then run again.** Changing several things at once makes it hard to know which change helped, or which caused the next error.
5. **Search the message.** If you are still stuck, paste the last line of the error into a search engine. Leave out your own file names and variable names. Someone has almost certainly had the same error before.

Fixing one error often uncovers the next, especially in a program you have just written. That is progress, not failure: each new error is further down the file than the last.

## Exercise: read, then fix

The program below has three mistakes, each of which produces a different error. Copy it into a file named `bill.py`. Run it, fix the first error the traceback reports, and repeat until it works. Before each fix, say out loud (or write down) the error type and the line number.

```python
# bill.py: split a restaurant bill
bill = float(input("Bill total: $"))
people = input("Number of people: ")

if people == 0
    print("Nobody to pay the bill!")
else:
    share = bill / people
    print(f"Each person pays ${shar:.2f}")
```

Test your fixed program with a bill of $84 and 4 people, which should give $21.00 each, and then with 0 people.

:::solution Show the fixes
1. `SyntaxError: expected ':'` on line 5: add a colon after `if people == 0`.
2. `TypeError: unsupported operand type(s) for /: 'float' and 'str'` on line 8: `people` is a string, so convert it with `int(input(...))` on line 3. (Before this fix, `people == 0` was also always `False`, a logic error that Python could not report.)
3. `NameError: name 'shar' is not defined. Did you mean: 'share'?` on line 9: correct the typo.
:::

## Key terms

- **Syntax error**: A mistake in the grammar of the code, found before the program runs.
- **Runtime error**: An error that happens while the program is running and stops it at the failing line. Also called an exception.
- **Logic error**: A mistake that lets the program run but produces the wrong result.
- **Traceback**: The report Python prints when a runtime error occurs, showing where it happened and what went wrong. Read it from the bottom up.
- **Exception**: Python's name for a runtime error, such as `ValueError` or `ZeroDivisionError`.
