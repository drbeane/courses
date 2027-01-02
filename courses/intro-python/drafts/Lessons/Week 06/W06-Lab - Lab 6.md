# Week 6: Lab 6

**Introduction to Programming in Python** · Functions and data

In this lab, you will write a program that reads a text file, counts how often each word appears, and writes a short report to a new file. Programs like this are the first step in a great deal of text analysis, from search engines to spotting who wrote an anonymous essay. You will test each function with pytest as you write it, and you will finish by refactoring one of your functions with the tests as a safety net.

## Problem background

Counting words sounds easy until you look at real text. Take this sentence:

```text
The bagel was better, and the bagel was warm!
```

`split()` gives `"better,"` and `"warm!"`, with the punctuation attached, and `"The"` and `"the"` would be counted as different words. So each word needs **cleaning** before it is counted: remove punctuation from both ends, and make it lowercase. Then `"The"`, `"the"`, and `"THE."` all count as `the`.

Cleaning only the **ends** keeps apostrophes inside words, so `don't` stays `don't`. A "word" that is nothing but punctuation, such as `...`, cleans down to an empty string, and should not be counted at all.

## Instructions

Work in your `cosc-python-week6` repository. Put the functions in `wordcount.py` and the tests in `test_wordcount.py`. Use the exact names given below, and give every function a docstring. Write each function's tests as soon as you have written the function, before you go on to the next one. If you would like to try writing a test first, as this week's habit lesson describes, you may, but it is not required.

1. **Header.** Start `wordcount.py` with a comment giving the file's name, your name, and one sentence describing what the program does.
2. **Sample file.** Create `review.txt` containing exactly these three lines, and commit it:

    ```text
    The coffee was good. The bagel was better, and the bagel was warm!
    I would come back for the bagel alone. The coffee? Not so much.
    "Good enough," said my friend, who drinks the coffee black.
    ```

3. **Clean a word.** Write `clean_word(word)`, which returns `word` in lowercase with these characters removed from both ends: `. , ! ? ; : " ' ( )`. Store them in a constant named `PUNCTUATION`. (The string method `strip()` can take an argument: `word.strip(PUNCTUATION)` removes any of those characters from the ends.) Its tests should include a word with punctuation at each end, a word with an apostrophe inside, and `"..."`, which should give `""`.
4. **Commit.** When `pytest` passes, commit and push.
5. **Count words.** Write `count_words(text)`, which returns a dictionary mapping each cleaned word in `text` to how many times it appears, skipping any word that cleans to an empty string. Its tests should include a sentence where the same word appears in different cases, an empty string, which should give an empty dictionary, and a sentence containing `...`.
6. **Most common word.** Write `top_word(counts)`, which takes a dictionary like the one `count_words` returns and returns the word with the highest count. If two words tie, return the one that comes first alphabetically. If `counts` is empty, return `None`. Write a test for each of these three rules.
7. **Commit.** When `pytest` passes, commit and push.
8. **Frequent words.** Write `frequent_words(counts, minimum)`, which returns a list, in alphabetical order, of the words whose count is at least `minimum`. Test it, including a word whose count equals `minimum` exactly.
9. **Main.** Write `main()`, which asks for a file name, reads that file, and writes `report.txt` in the format shown below, listing the words used 3 or more times. It should print one line saying the report was written. Add `report.txt` to `.gitignore`.
10. **Commit.** Run the program on `review.txt` and check `report.txt` against the example below. When it matches and `pytest` passes, commit and push.
11. **Refactor.** Read your code again and make one improvement that does not change what the program does, such as naming a magic number, choosing a clearer variable name, or moving repeated lines into a function. Run `pytest` to check that every test still passes, then commit and push with a message that says what you improved.

## Test your work

Running the program:

```text
File to read: review.txt
Report written to report.txt
```

The contents of `report.txt`:

```text
Report for review.txt
Total words: 36
Different words: 24
Most common: the
Used 3 or more times:
  bagel: 3
  coffee: 3
  the: 6
  was: 3
```

Some answers your tests can check:

| Call | Should return |
|---|---|
| `clean_word('"Good')` | `'good'` |
| `clean_word("don't")` | `"don't"` |
| `clean_word("...")` | `''` |
| `count_words("The cat saw the CAT.")` | `{'the': 2, 'cat': 2, 'saw': 1}` |
| `top_word({"b": 2, "a": 2, "c": 1})` | `'a'` |
| `frequent_words({"b": 3, "a": 1, "c": 5}, 3)` | `['b', 'c']` |

Two dictionaries are equal with `==` if they have the same pairs, whatever order they were added in, so `assert count_words("The cat saw the CAT.") == {"cat": 2, "saw": 1, "the": 2}` passes too.

Then try your program on something longer. Project Gutenberg offers thousands of free public-domain books as plain text files.

> **Instructor note**: New lab. Test-first development is no longer required here (changed 2027-01-02); students write each function and then its tests, and step 11 gives the refactoring habit a small graded product. The total of different words in the report can be found with `len(counts)` or with a set, which the Tuples and sets lesson covers. The tie-break rule in step 6 is there to force a boundary test.

## Submission

1. Run `pytest` one last time and check that every test passes.
2. Run `git status` and check that there is nothing left to commit, and that `report.txt` is not listed. Check with `git log --oneline` that you have at least four commits of your own for this lab.
3. Open your repository on GitHub and check that `wordcount.py`, `test_wordcount.py`, and `review.txt` are all there with your latest changes.
4. Submit the link to your repository on Canvas.
