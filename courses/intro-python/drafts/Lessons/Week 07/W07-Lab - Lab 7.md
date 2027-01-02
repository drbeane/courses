# Week 7: Lab 7

**Introduction to Programming in Python** · Building larger programs

In this lab, you will write a program that summarizes a month of rainfall readings from a data file, as a weather station or a farm might. Real data files are messy, so your program must skip bad lines and explain why, instead of crashing. You will decide for yourself which functions the program needs and split them into two modules. Then you will trade programs with a classmate, and each of you will write a short review of the other's code.

## Problem background

A rain gauge records one reading per day. The readings are kept in a text file with one line per day: a date, a comma, and the rainfall in inches.

```text
2026-06-02,0.35
```

Data like this is often typed by hand or written by old equipment, so some lines are bad. A line might have a missing amount, an amount that is not a number, or a negative amount, which is impossible for rainfall. The program should report each bad line by its line number, skip it, and summarize the rest.

The summary gives the number of days with a good reading, the total rainfall, the wettest day, and the number of **dry days**, days with exactly 0 inches.

## Designing your functions

In earlier labs, the instructions named each function for you. In this lab you choose them, and **your design is assessed as part of the lab**. There is no single right answer. A good design meets these five standards.

- **Each function does one job,** which its name and docstring describe accurately.
- **Each calculation can be tested on its own.** A test should be able to check how one line is read, or one figure in the summary, without a file and without running the rest of the program.
- **Information moves through parameters and return values,** not through global variables.
- **No rule is written twice.** If two functions need the same calculation, one calls the other, or both call a third.
- **`main()` reads like a list of steps.** Most of the detail is in the functions it calls.

## Instructions

Work in your `cosc-python-week7` repository. Use the exact file names given below, choose your own function and parameter names, and give every function a docstring. You will be assigned a review partner on Canvas, which also explains how to see your partner's code and where to write your review.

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

2. **Plan.** Before you write any code, plan your functions as you did in Week 4. In a file named `PLAN.md`, write one line for each function you intend to write, giving its name, its parameters, what it returns, and which of the two modules below it belongs in. Check the plan against the five standards above, then commit it. Your plan can change as you work.
3. **Calculations.** In a module named `rainfall.py`, write the functions that read one line of data and work out the figures in the summary. None of them should use `input()` or `print()`. Whichever function reads a line must raise a `ValueError` if the line does not have exactly two fields separated by a comma, if the amount is not a number, or if the amount is negative. For the negative case, use the message `rainfall cannot be negative`, and for the wrong number of fields, `expected a date and an amount`. (For an amount that is not a number, `float()` raises its own `ValueError`, so you do not need to raise one yourself.)
4. **Tests.** In `test_rainfall.py`, write tests for every function in `rainfall.py`. Include a good line and each of the three kinds of bad line, using `pytest.raises`. For each function that works on a whole set of readings, decide what it should do when there are no readings, say so in its docstring, and test it. When `pytest` passes, commit and push.
5. **Report.** In a second module named `report.py`, import `rainfall` and write the part of the program that deals with the user, ending with a `main()`. It should ask for a file name until the user enters one that exists, using `try` and `except FileNotFoundError`. It should then print a message for each bad line, followed by the summary, in the format below. If no line is good, print `No valid readings.` in place of the summary.
6. **Finish your plan.** Update `PLAN.md` so that it matches the functions you ended up with. Below the list, explain in two or three sentences how you divided the program into functions, and anything you changed from your first plan. Run `pytest` and the program once more, then commit and push.
7. **Review.** Read your partner's `rainfall.py`, `report.py`, `test_rainfall.py`, and `PLAN.md`, using the checklist from the lesson on peer code review. Your partner's functions will probably be different from yours, and that is expected. Write a short review with at least three specific comments, each naming the file and line it is about. At least one comment must be about how the program is divided into functions, and at least one must say what the code does well.
8. **Respond.** Read the review of your own program. At the bottom of `PLAN.md`, under a heading `Review`, list each comment you received in a few words and say what you changed, or why you left the code as it was. Make the changes, run `pytest`, then commit and push.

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

> **Instructor note**: New lab. Students choose their own functions here, for the first time in a lab, so function names will differ and an autograder can only run the whole program or the student's own tests. The five standards under "Designing your functions" are meant to be graded, using the code and `PLAN.md`; no point values are set. Branches, pull requests and the GitHub Actions setup were removed on 2027-01-02 to lighten the week. Steps 7 and 8 still need a way for partners to see each other's code and exchange reviews, and the page leaves that to Canvas. A Canvas peer review assignment is the simplest route: students submit their files or repository link, Canvas assigns reviewers, and comments are written there. With private repositories, reviewers need either collaborator access or the files themselves.

## Submission

1. Run `pytest` and check that every test passes.
2. Check that `PLAN.md` matches your final code and ends with your `Review` section.
3. Run `git status` and check that there is nothing left to commit, and open your repository on GitHub to check that your latest changes are there.
4. Submit the link to your repository on Canvas, and submit your review of your partner's program where Canvas asks for it.
