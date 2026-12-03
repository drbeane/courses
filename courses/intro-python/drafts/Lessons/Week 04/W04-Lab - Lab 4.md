# Week 4: Lab 4

**Introduction to Programming in Python** · Functions and data

In this lab, you will write a loan calculator that works out the monthly payment on a car loan or mortgage, and how much interest the loan costs in total. You will put each calculation in its own function with a docstring, check the functions with `assert` before you write any input or output, and then use them from a `main()` function.

## Problem background

When you borrow money and pay it back in equal monthly payments, each payment covers that month's interest plus a little of the amount you borrowed. If you borrow `principal` dollars at a yearly interest rate of `annual_rate` percent, for `years` years, then the number of payments and the monthly interest rate are

```text
n = years * 12
r = annual_rate / 100 / 12
```

and the monthly payment is

```text
payment = principal * r / (1 - (1 + r) ** -n)
```

This formula divides by zero when the interest rate is 0. In that case there is no interest, and the payment is simply `principal / n`.

Over the life of the loan you pay `payment * n` dollars in all. Whatever that total is above the principal is the **total interest**, the cost of borrowing.

For example, a $25,000 car loan at 4.5 percent for 5 years has n = 60 and r = 0.00375. The payment works out to $466.08 a month, and 60 payments total $27,964.53, so the loan costs $2,964.53 in interest. (A lender would round the payment to the cent first. This program keeps every digit, so its totals can differ from a lender's by a few cents.)

## Instructions

Work in your `cosc-python-week4` repository, in a new file named `loan.py`. Lay the file out as in the lesson on docstrings and scope, and use the exact function and parameter names given below.

1. **Header.** Start the file with a comment giving the file's name, your name, and one sentence describing what the program does.
2. **Monthly payment.** Write a function `monthly_payment(principal, annual_rate, years)` that returns the monthly payment, using the formula above. It must handle a rate of 0. Give it a docstring that says what it returns and what each parameter means, including units. It should not use `input()` or `print()`.
3. **Total interest.** Write a function `total_interest(principal, annual_rate, years)` that returns the total interest paid over the life of the loan. It should call `monthly_payment` rather than repeating the formula. Give it a docstring too.
4. **Checks.** Write a function `run_checks()` that uses `assert` to check both functions against every row of the table below. Round each result to 2 decimal places before comparing it.
5. **Commit.** Add the two lines at the bottom that run the program, with a `main()` that, for now, only calls `run_checks()`. Run the file. When it runs without an `AssertionError`, commit and push.
6. **Main.** Finish `main()` so that, after the checks, it asks for `principal` and `annual_rate` as floats and `years` as an int, then prints the monthly payment and total interest in the format shown below.
7. **One more check.** Work out the payment for a loan of your own choosing with an online loan calculator or a spreadsheet's `PMT` function, and add it to `run_checks()`. Add a comment beside it saying where the expected answer came from.
8. **Break it on purpose.** Change `+ 1` to `- 1` in your payment formula and run the file. Check that an `assert` catches the mistake, then put the formula back. At the bottom of `loan.py`, add a comment giving the line number of the check that failed first.
9. **Commit.** Run the tests below. When they match, commit and push.

| `principal` | `annual_rate` | `years` | Monthly payment | Total interest |
|---|---|---|---|---|
| 12000 | 0 | 1 | 1000.00 | 0.00 |
| 25000 | 4.5 | 5 | 466.08 | 2964.53 |
| 200000 | 6 | 30 | 1199.10 | 231676.38 |
| 1000 | 12 | 1 | 88.85 | 66.19 |

## Test your work

```text
Loan amount: 25000
Yearly interest rate (percent): 4.5
Length of loan (years): 5
Monthly payment: $466.08
Total interest: $2,964.53
```

```text
Loan amount: 200000
Yearly interest rate (percent): 6
Length of loan (years): 30
Monthly payment: $1,199.10
Total interest: $231,676.38
```

A 30-year mortgage at 6 percent costs more in interest than the amount borrowed. Banks are aware of this.

```text
Loan amount: 18000
Yearly interest rate (percent): 7
Length of loan (years): 4
Monthly payment: $431.03
Total interest: $2,689.56
```

> **Instructor note**: New lab, in the style of the old COSC 130 finance homework. The 0 percent row is there to catch a missing special case: without it, `monthly_payment` raises `ZeroDivisionError`. Step 7 is the first time students supply their own expected answer from an outside source.

## Submission

1. Run `git status` and check that there is nothing left to commit, then check with `git log --oneline` that you have at least two commits of your own for this lab.
2. Open your repository on GitHub and check that `loan.py` is there with your latest changes.
3. Submit the link to your repository on Canvas.
