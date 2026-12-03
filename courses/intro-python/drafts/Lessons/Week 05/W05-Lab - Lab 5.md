# Week 5: Lab 5

**Introduction to Programming in Python** · Functions and data

In this lab, you will write a quiz score calculator of the kind an instructor might use (no comment on whether one did). The user types all their quiz scores on one line, and the program reports the average, the average with the lowest score dropped, and how many scores fell below a cutoff. Each calculation is a function, and you will test every function with pytest.

## Problem background

Many courses drop each student's lowest quiz score before averaging, so that one bad day does not count against them. If a student's scores are 88, 92.5, 79, 64, and 95, then

```text
average                 = (88 + 92.5 + 79 + 64 + 95) / 5 = 83.7
average without lowest  = (88 + 92.5 + 79 + 95) / 4      = 88.625
```

and the dropped score of 64 raises the average by almost five points.

Two rules handle the unusual cases. If there is only one score, nothing is dropped, since a student cannot have their only quiz removed. And the average of no scores at all is 0, rather than a division by zero.

## Instructions

Work in your `cosc-python-week5` repository. Put the functions in a file named `scores.py`, laid out as in Week 4, and the tests in a file named `test_scores.py`. Use the exact function and parameter names given below, and give every function a docstring.

1. **Header.** Start `scores.py` with a comment giving the file's name, your name, and one sentence describing what the program does.
2. **Parse.** Write `parse_scores(text)`, which takes a string of numbers separated by commas, like `"88, 92.5, 79"`, and returns a list of floats, like `[88.0, 92.5, 79.0]`.
3. **Average.** Write `average(scores)`, which returns the average of a list of numbers, or 0 if the list is empty.
4. **Test.** In `test_scores.py`, import the two functions and write at least two test functions for each, including one for an empty list. Run `pytest`. When all the tests pass, commit and push both files.
5. **Drop the lowest.** Write `drop_lowest(scores)`, which returns a **new** list with one copy of the lowest score removed. If the list has fewer than two scores, return a copy of it unchanged. The function must not change the list it is given. (The slice `scores[:]` makes a copy of a whole list.)
6. **Count.** Write `count_below(scores, cutoff)`, which returns how many scores are strictly less than `cutoff`.
7. **More tests.** Add at least two tests for each new function. Include a test that `drop_lowest` leaves the original list unchanged, a test with two scores tied for lowest, and a test where a score equals the cutoff. Run `pytest` until everything passes, then commit and push.
8. **Main.** Write `main()`, which asks for the scores on one line, then prints the results in the format shown below, with averages to one decimal place and a cutoff of 70.
9. **Commit.** Run the program with the examples below. When they match and `pytest` passes, commit and push.

## Test your work

```text
Quiz scores, separated by commas: 88, 92.5, 79, 64, 95
Quizzes: 5
Average: 83.7
Average without the lowest: 88.6
Below 70: 1
```

```text
Quiz scores, separated by commas: 70, 70, 69.5, 100, 85, 40
Quizzes: 6
Average: 72.4
Average without the lowest: 78.9
Below 70: 2
```

```text
Quiz scores, separated by commas: 100
Quizzes: 1
Average: 100.0
Average without the lowest: 100.0
Below 70: 0
```

Your `pytest` run should end with something like this, with your own number of tests:

```text
============================== 10 passed in 0.02s ==============================
```

> **Instructor note**: New lab. Students write their own tests here for the first time; the required cases in step 7 target the usual bugs (calling `remove` on the caller's list, removing every copy of a tied score, `<=` in place of `<`). The program crashes on a blank or non-numeric entry; that is fixed with try/except in Week 7.

## Submission

1. Run `pytest` one last time and check that every test passes.
2. Run `git status` and check that there is nothing left to commit, then check with `git log --oneline` that you have at least three commits of your own for this lab.
3. Open your repository on GitHub and check that `scores.py` and `test_scores.py` are both there with your latest changes.
4. Submit the link to your repository on Canvas.
