# Week 5: Habit: your first pytest file

**Introduction to Programming in Python** · Functions and data

Last week you checked your functions with `assert` statements inside the program itself, in a `run_checks()` function. That works, but it mixes two jobs in one file, and when a check fails, the program stops at the first one, so you never learn whether the others passed. Professional programmers keep their checks in separate **test files** and run them with a **test runner**. The most popular one for Python is called **pytest**. This week you will write your first test file.

## Setting up

pytest is already installed in your Codespace for this week. To check, run this in the terminal:

```text
pytest --version
```

If it prints a version number, you are ready. (If it says the command was not found, run `pip install pytest`, then try again.)

## Code and tests in separate files

Here is a program, `words.py`, with two functions. It follows the layout from Week 4: functions that return values, then `main()`, then the two lines that call it.

```python
# words.py: small functions for working with text


def initials(full_name):
    """Return the uppercase initials of a name, such as 'GBMH'."""
    result = ""
    for word in full_name.split():
        result += word[0].upper()
    return result


def is_palindrome(text):
    """Return True if text reads the same backward, ignoring case and spaces."""
    cleaned = text.lower()
    return cleaned == cleaned[::-1]


def main():
    name = input("Your full name: ")
    print(f"Your initials are {initials(name)}.")


if __name__ == "__main__":
    main()
```

The tests go in a second file, in the same folder, named `test_words.py`.

```python
from words import initials, is_palindrome


def test_initials_two_words():
    assert initials("Ada Lovelace") == "AL"


def test_initials_lowercase_name():
    assert initials("grace brewster murray hopper") == "GBMH"


def test_initials_extra_spaces():
    assert initials("  alan   turing ") == "AT"


def test_palindrome_one_word():
    assert is_palindrome("Racecar")


def test_palindrome_with_spaces():
    assert is_palindrome("Never odd or even")


def test_not_palindrome():
    assert not is_palindrome("Python")
```

Three things make this a test file.

1. **The file name starts with `test_`.** That is how pytest finds it.
2. **The first line imports the functions to test** from `words.py`. `from words import initials` means "from the file `words.py`, get the function `initials`". You will learn more about `import` in Week 7. This is also where the `if __name__ == "__main__":` line earns its keep: without it, importing `words` would run `main()` and the tests would sit waiting for someone to type a name.
3. **Each test is a function whose name starts with `test_`,** containing one or more `assert` statements. The name should say what the test checks, because pytest prints it when the test fails.

## Running pytest

In the terminal, in your repository's folder, run:

```text
pytest
```

pytest finds every `test_` file, runs every `test_` function in it, and reports the results. After a few lines about versions, you see this:

```text
collected 6 items

test_words.py ....F.                                                     [100%]

=================================== FAILURES ===================================
_________________________ test_palindrome_with_spaces __________________________

    def test_palindrome_with_spaces():
>       assert is_palindrome("Never odd or even")
E       AssertionError: assert False
E        +  where False = is_palindrome('Never odd or even')

test_words.py:21: AssertionError
=========================== short test summary info ============================
FAILED test_words.py::test_palindrome_with_spaces - AssertionError: assert False
========================= 1 failed, 5 passed in 0.03s ==========================
```

## Reading the results

Each dot on the `test_words.py` line is a test that passed, and each `F` is one that failed. Unlike your `run_checks()` function, pytest keeps going after a failure, so you learn that five tests passed and one did not.

For each failure, pytest shows the test's code, with `>` marking the line that failed, and lines starting with `E` explaining why. Here it says that `is_palindrome('Never odd or even')` returned `False`. For an `==` comparison, it shows both sides, so you see exactly what the function returned and what the test expected.

Now look back at the function. Its docstring promises to ignore spaces, but the code only lowercases the text. The test caught a gap between what the function says it does and what it does. Change the line to `cleaned = text.lower().replace(" ", "")` and run `pytest` again.

```text
test_words.py ......                                                     [100%]

============================== 6 passed in 0.02s ===============================
```

Run `pytest -v` (for verbose) to see each test's name with `PASSED` or `FAILED` instead of a dot.

## Many cases in one test

For a function with lots of simple cases, writing one test function each can get repetitive. Now that you know lists, you can put the cases in a list and loop over them.

```python
def test_initials_many_names():
    cases = [
        ["Ada Lovelace", "AL"],
        ["grace hopper", "GH"],
        ["Alan Mathison Turing", "AMT"],
    ]
    for name, expected in cases:
        assert initials(name) == expected, name
```

Each item of `cases` is a list of two strings, and `for name, expected in cases` unpacks each one into two variables, the way `enumerate` did. The message after the comma, `name`, shows which case failed. The trade-off: the loop stops at the first failing case, while separate test functions each report on their own. Use separate tests for cases that check different things, and a loop for many cases that check the same thing.

## Testing in VS Code

VS Code can run pytest for you. Open the **Testing** panel on the left side of the window (the flask icon). If it asks how to set up tests, choose **pytest**, then the root folder. Your tests appear in a list with a run button beside each, and a green tick or red cross after it runs. Either way of running tests is fine. The terminal is what the automatic checks in Week 7 will use.

## Commit the tests too

Test files are part of your project. Commit them along with your code, so anyone who clones your repository, including you next month, can run them. A good rhythm is: write a function, write its tests, run `pytest`, and commit when everything passes.

## Exercise: test what you wrote

Copy your `is_palindrome` and `file_type` functions from the last lesson into a file named `textutils.py`, following the program layout. Write `test_textutils.py` with at least two tests for each function, including the upper-case case for `file_type`. Run `pytest` and get every test to pass. Then break `file_type` on purpose, by removing `.lower()`, and check that a test fails.

:::solution Show sample tests
```python
from textutils import is_palindrome, file_type


def test_palindrome_mixed_case():
    assert is_palindrome("Racecar")


def test_not_palindrome():
    assert not is_palindrome("Python")


def test_file_type_image():
    assert file_type("photo.png") == "image"


def test_file_type_upper_case():
    assert file_type("PHOTO.JPG") == "image"


def test_file_type_document():
    assert file_type("notes.docx") == "document"


def test_file_type_other():
    assert file_type("song.mp3") == "other"
```
:::

## Key terms

- **Test file**: A file of test functions, kept separate from the code it tests, whose name starts with `test_`.
- **Test function**: A function whose name starts with `test_`, containing `assert` statements that check one behavior.
- **pytest**: A tool that finds and runs test functions and reports which pass and which fail.
- **import**: A statement that makes functions from another file available, such as `from words import initials`.
