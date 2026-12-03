# Week 7: Lab 7

**Introduction to Programming in Python** · Building larger programs

In this lab, you will write a program that summarizes a month of rainfall readings from a data file, as a weather station or a farm might. Real data files are messy, so your program must skip bad lines and explain why, instead of crashing. You will split the program into two modules, set up GitHub Actions to run your tests, and get the work reviewed by a classmate through a pull request before it reaches your `main` branch.

## Problem background

A rain gauge records one reading per day. The readings are kept in a text file with one line per day: a date, a comma, and the rainfall in inches.

```text
2026-06-02,0.35
```

Data like this is often typed by hand or written by old equipment, so some lines are bad. A line might have a missing amount, an amount that is not a number, or a negative amount, which is impossible for rainfall. The program should report each bad line by its line number, skip it, and summarize the rest.

The summary gives the number of days with a good reading, the total rainfall, the wettest day, and the number of **dry days**, days with exactly 0 inches.

## Instructions

Work in your `cosc-python-week7` repository. Use the exact module, function, and parameter names given below, and give every function a docstring. You will be assigned a review partner on Canvas.

1. **Data file.** Create `june.txt` containing exactly these lines, and commit it:

    ```text
    2026-06-01,0.00
    2026-06-02,0.35
    2026-06-03,1.20
    2026-06-04,n/a
    2026-06-05,0.00
    2026-06-06,0.08
    2026-06-07,-0.10
    2026-06-08,2.15
    2026-06-09
    2026-06-10,0.40
    ```

2. **Continuous integration.** Add the workflow from the lesson as `.github/workflows/tests.yml`. Commit and push it to `main`. It will fail at first, because there are no tests yet; that is expected.
3. **Branch.** Create a branch named `rainfall-report` and do all the remaining work on it.
4. **Parse a line.** In a module named `rainfall.py`, write `parse_line(line)`, which takes one line of the file and returns a list of two items: the date as a string and the amount as a float. It must raise a `ValueError` if the line does not have exactly two fields separated by a comma, if the amount is not a number, or if the amount is negative. For the negative case, use the message `rainfall cannot be negative`, and for the wrong number of fields, `expected a date and an amount`. (For an amount that is not a number, `float()` raises its own `ValueError`, so you do not need to raise one yourself.)
5. **Summaries.** In `rainfall.py`, write three functions that each take `readings`, a dictionary mapping dates to amounts: `total_rainfall(readings)`, which returns the total; `wettest_day(readings)`, which returns the date with the most rain, or `None` if `readings` is empty; and `dry_days(readings)`, which returns how many dates have an amount of 0.
6. **Tests.** In `test_rainfall.py`, write tests for all four functions. For `parse_line`, include a good line and each of the three kinds of bad line, using `pytest.raises`. Include an empty dictionary for each summary function. Commit and push the branch, and check on the Actions tab that the tests pass.
7. **Report.** In a second module named `report.py`, import `rainfall` and write `read_lines()`, which asks for a file name until the user enters one that exists, using `try` and `except FileNotFoundError`, and returns the file's lines as a list. Then write `main()`, which reads the lines, calls `rainfall.parse_line` on each one inside a `try`, adds good readings to a dictionary, and prints a message for each bad line, followed by the summary, in the format below. If no line is good, print `No valid readings.` in place of the summary.
8. **Pull request.** Commit and push, then open a pull request from `rainfall-report` into `main`, with a description of what it adds. Request a review from your partner.
9. **Review.** Review your partner's pull request, using the checklist from the lesson. Leave at least two specific comments on lines of their code, then submit your review.
10. **Respond and merge.** Reply to each comment on your own pull request, and push any changes it leads to. Once your partner has approved and the tests pass, merge the pull request and delete the branch.

## Test your work

With a misspelled file name first:

```text
Rainfall file: jun.txt
Could not find jun.txt. Try again.
Rainfall file: june.txt
Skipping line 4: could not convert string to float: 'n/a'
Skipping line 7: rainfall cannot be negative
Skipping line 9: expected a date and an amount
Days recorded: 7
Total rainfall: 4.18 in
Wettest day: 2026-06-08 (2.15 in)
Dry days: 2
```

Make a file of only bad lines, and check that the program prints `No valid readings.` rather than crashing.

> **Instructor note**: New lab. Steps 8 to 10 need each student to be able to see and comment on their partner's repository. With GitHub Classroom's private repositories, that means either adding the partner as a collaborator (step 8, under Settings > Collaborators) or using a group assignment with one shared repository and one PR each; decide before the week starts and adjust the steps. Workflow runs in private repositories use the organization's Actions minutes, so check the allowance for the class size.

## Submission

1. Run `pytest` and check that every test passes, and that the latest run on the Actions tab has a green tick.
2. Check that your pull request is merged, and that it shows your partner's review and your replies.
3. Submit on Canvas the link to your merged pull request, and the link to the pull request you reviewed.
