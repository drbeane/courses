# Week 5: Working with strings

**Introduction to Programming in Python** · Functions and data

A great deal of programming is cleaning up and picking apart text: a name typed with extra spaces, a list of numbers typed on one line, a file name whose ending tells you what kind of file it is. Strings and lists have a lot in common, and this lesson builds on the last two. It covers indexing and slicing strings, the most useful string methods, and how to turn a string into a list and back.

## Strings are sequences

A string is a sequence of characters, so much of what works on a list works on a string too: `len()`, indexing, negative indexes, slicing, `in`, and `for` loops.

```python
s = "Hello, world"
print(s[0], s[-1])
print(s[0:5])
print(s[7:])
```

```text
H d
Hello
world
```

The big difference is that strings are **immutable**. You cannot change a character in place.

```python
s[0] = "J"
```

```text
TypeError: 'str' object does not support item assignment
```

Instead, you build a new string, for example `"J" + s[1:]`. Every string method below returns a **new** string and leaves the original as it was, so remember to keep the result: `name.strip()` on its own line does nothing useful, but `name = name.strip()` does.

## Cleaning up text

These methods are most useful for tidying input.

| Method | What it returns | Example | Result |
|---|---|---|---|
| `strip()` | The string without spaces at either end | `"  Ada  ".strip()` | `"Ada"` |
| `lower()` | All lowercase | `"ADA".lower()` | `"ada"` |
| `upper()` | All uppercase | `"Ada".upper()` | `"ADA"` |
| `title()` | Each word capitalized | `"grace hopper".title()` | `"Grace Hopper"` |
| `replace(old, new)` | Every `old` replaced by `new` | `"banana".replace("a", "o")` | `"bonono"` |

Methods can be chained, each working on the result of the one before.

```python
name = "  grace HOPPER "
print(name.strip().title())
```

```text
Grace Hopper
```

A common use of `lower()` is comparing without caring about case: `if answer.lower() == "yes":` accepts `yes`, `Yes`, and `YES`.

## Asking questions about a string

These methods return a number or a Boolean.

| Method | What it returns | Example | Result |
|---|---|---|---|
| `count(sub)` | How many times `sub` appears | `"banana".count("a")` | `3` |
| `find(sub)` | The index of the first `sub`, or -1 if none | `"banana".find("n")` | `2` |
| `startswith(sub)` | Whether the string starts with `sub` | `"Dr. Beane".startswith("Dr.")` | `True` |
| `endswith(sub)` | Whether the string ends with `sub` | `"report.pdf".endswith(".pdf")` | `True` |
| `isdigit()` | Whether every character is a digit | `"12".isdigit()` | `True` |
| `isalpha()` | Whether every character is a letter | `"abc".isalpha()` | `True` |

`isdigit()` is handy for checking input before calling `int()`, but note that `"12.5".isdigit()` is `False`, because `.` is not a digit, and so is `"-3".isdigit()`. In Week 7 you will learn a better way to handle input that might not be a number.

## Splitting and joining

`split()` breaks a string into a list of strings. With no argument, it splits wherever there is a space, however many there are.

```python
print("the quick  brown fox".split())
```

```text
['the', 'quick', 'brown', 'fox']
```

Give it an argument to split on something else, such as a comma. Notice that the spaces after the commas stay attached, so you will usually `strip()` each piece.

```python
print("88, 92.5, 79".split(","))
```

```text
['88', ' 92.5', ' 79']
```

`join()` does the opposite: it glues a list of strings together, with the string it is called on placed between them.

```python
colors = ["red", "green", "blue"]
print(", ".join(colors))
```

```text
red, green, blue
```

Splitting a line of text, working on the pieces, and joining them back up is one of the most common things programs do with text. Here, for example, is a function that returns a person's initials.

```python
def initials(full_name):
    """Return the uppercase initials of a name, such as 'GBMH'."""
    result = ""
    for word in full_name.split():
        result += word[0].upper()
    return result


print(initials("grace brewster murray hopper"))
```

```text
GBMH
```

## Turning text into numbers

`input()` always returns a string. When the user types several numbers on one line, split the line, then convert each piece. This is the transform pattern from the last lesson.

```python
line = input("Scores, separated by commas: ")
scores = []
for piece in line.split(","):
    scores.append(float(piece.strip()))
print(scores)
```

```text
Scores, separated by commas: 88, 92.5, 79
[88.0, 92.5, 79.0]
```

(`float()` ignores spaces at the ends anyway, but stripping makes the intent clear, and you will need it for strings you do not convert.)

## Exercise: palindromes

A palindrome reads the same forward and backward, like "racecar". Write a function `is_palindrome(text)` that returns `True` if `text` is a palindrome, ignoring case and spaces, so that `"Never odd or even"` counts. Hint: the slice `text[::-1]` is `text` reversed.

:::solution Show a sample solution
```python
def is_palindrome(text):
    """Return True if text reads the same backward, ignoring case and spaces."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


assert is_palindrome("racecar")
assert is_palindrome("Never odd or even")
assert not is_palindrome("Python")
```
:::

## Exercise: file names

Write a function `file_type(filename)` that returns `"image"` for names ending in `.png` or `.jpg`, `"document"` for `.pdf` or `.docx`, and `"other"` for anything else. It should ignore case, so `PHOTO.JPG` is an image.

:::solution Show a sample solution
```python
def file_type(filename):
    """Return 'image', 'document', or 'other' based on a file name's ending."""
    name = filename.lower()
    if name.endswith(".png") or name.endswith(".jpg"):
        return "image"
    elif name.endswith(".pdf") or name.endswith(".docx"):
        return "document"
    else:
        return "other"
```
:::

## Key terms

- **Immutable**: Unable to be changed after it is created. String methods return new strings instead of changing the original.
- **split()**: A string method that breaks a string into a list of strings.
- **join()**: A string method that combines a list of strings into one string, with a separator between them.
- **Method chaining**: Calling one method on the result of another, as in `name.strip().title()`.
