# Week 6: Reading and writing files

**Introduction to Programming in Python** · Functions and data

Every program so far has forgotten everything the moment it ended. The scores you typed in, the totals it worked out: gone. **Files** let a program keep data between runs, and read data that someone else prepared, such as a spreadsheet exported as text, without anyone typing it in. This lesson covers reading a text file, writing one, and turning a file's lines into lists and dictionaries.

## A text file

Create a file named `shopping.txt` in your repository, next to your Python files, containing three lines:

```text
eggs
milk
bread
```

A text file is just a string stored on disk. Each line ends with an invisible new-line character, which Python writes as `\n`.

## Reading a whole file

```python
with open("shopping.txt") as file:
    contents = file.read()
print(contents)
```

```text
eggs
milk
bread

```

`open()` opens the file and gives you a **file object**, here named `file`. The `with` statement makes sure the file is closed again when the indented block ends, even if something goes wrong inside it. Always open files with `with`.

`read()` returns the whole file as one string. If you print it with `repr()`, you can see the new-line characters: `'eggs\nmilk\nbread\n'`. That last `\n` is why there is a blank line at the end of the output.

## Reading line by line

More often you want to work through a file one line at a time. A `for` loop over a file object gives you its lines.

```python
with open("shopping.txt") as file:
    for line in file:
        print(line.strip())
```

```text
eggs
milk
bread
```

Each `line` still ends with `\n`, and `print()` adds a new line of its own, so without `strip()` you would see a blank line between the items. Stripping every line as you read it is a good habit.

To get all the lines as a list, without the new-line characters, use `file.read().splitlines()`, which gives `['eggs', 'milk', 'bread']`.

## Where Python looks for files

A file name like `"shopping.txt"` is looked for in the terminal's **current folder**, which in your Codespace is your repository's folder. If you see this,

```text
FileNotFoundError: [Errno 2] No such file or directory: 'shoping.txt'
```

check the spelling first (as here), then check that the file is in the same folder you are running the program from. The terminal's prompt shows the current folder, and `ls` lists its files.

## Files of data

Data files usually have one record per line, with the fields separated by commas. This format is called **CSV**, for comma-separated values, and any spreadsheet program can save in it. Here is `menu.txt`:

```text
coffee,3.50
bagel,2.25
juice,4.00
```

Reading it is the split pattern from last week, done once per line, with the results stored in a dictionary.

```python
def load_menu(filename):
    """Return a dictionary of item names and prices read from a file.

    Each line of the file holds a name and a price, separated by a comma.
    """
    menu = {}
    with open(filename) as file:
        for line in file:
            name, price = line.strip().split(",")
            menu[name] = float(price)
    return menu


print(load_menu("menu.txt"))
```

```text
{'coffee': 3.5, 'bagel': 2.25, 'juice': 4.0}
```

`split(",")` returns a list of two strings, which `name, price = ...` unpacks into two variables, the same way the `for` loop over test cases did last week. Everything read from a file is a string, so numbers need converting, just as with `input()`. (Python's `csv` module handles harder cases, such as fields that contain commas, but you do not need it yet.)

## Writing a file

To write, open the file with a second argument, `"w"`, and use its `write()` method.

```python
with open("receipt.txt", "w") as file:
    file.write("Coffee shop receipt\n")
    file.write(f"Total: ${9.75:.2f}\n")
```

After this runs, `receipt.txt` appears in the Explorer, containing two lines. Unlike `print()`, `write()` does not add a new line for you, so put `\n` at the end of each line yourself.

Be careful: `"w"` creates the file if it does not exist, and **erases it** if it does. To add to the end of an existing file instead, use `"a"`, for append. That is useful for a log that grows each time the program runs.

## Files and git

Data files your program **reads**, like `menu.txt`, are part of your project, so commit them. Files your program **writes** each time it runs, like `receipt.txt`, usually should not be committed, since they can be made again. A file named `.gitignore` in your repository lists names for git to ignore. Open it, or create it if it is not there, and add `receipt.txt` on a line of its own, and it will no longer show up in `git status`.

## Exercise: high scores

Create a file `scores.txt` with one name and score per line, separated by a comma, such as `Ada,88`. Write a function `load_scores(filename)` that returns a dictionary of names and scores as ints. Then write a `main()` that loads the file and prints the name with the highest score. (You can reuse `most_common` from the lesson on dictionaries: it finds the key with the largest value.)

:::solution Show a sample solution
```python
def load_scores(filename):
    """Return a dictionary of names and int scores read from a file."""
    scores = {}
    with open(filename) as file:
        for line in file:
            name, score = line.strip().split(",")
            scores[name] = int(score)
    return scores


def main():
    scores = load_scores("scores.txt")
    best = most_common(scores)
    print(f"High score: {best} with {scores[best]}")
```
:::

## Exercise: keep a journal

Write `journal.py`, which asks the user for one line of text and adds it to the end of `journal.txt`, then prints everything in the journal so far, with each entry numbered. Run it a few times.

:::solution Show a sample solution
```python
def main():
    entry = input("Today's entry: ")
    with open("journal.txt", "a") as file:
        file.write(entry + "\n")

    with open("journal.txt") as file:
        for number, line in enumerate(file, start=1):
            print(f"{number}. {line.strip()}")


if __name__ == "__main__":
    main()
```
Opening with `"a"` creates `journal.txt` the first time, and adds to it after that.
:::

## Key terms

- **File object**: The value returned by `open()`, used to read from or write to a file.
- **with**: A statement that opens a file for the indented block below it and closes it afterward.
- **New-line character**: The invisible character, written `\n`, that ends each line of a text file.
- **CSV**: Comma-separated values, a text format with one record per line and fields separated by commas.
- **FileNotFoundError**: The error raised when a program tries to open a file that does not exist.
- **.gitignore**: A file listing names of files that git should not track.
