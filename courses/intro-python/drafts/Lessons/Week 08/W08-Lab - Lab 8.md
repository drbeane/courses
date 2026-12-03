# Week 8: Lab 8

**Introduction to Programming in Python** · Building larger programs

In this last lab, you will write a class for a savings account, test every one of its methods, and use it to rebuild the savings goal program from Lab 3. Comparing the two versions shows what eight weeks have added: the same calculation, now split into a class that can be reused, a test file that proves it works, and a short program on top.

## Problem background

A savings account has an owner, a balance, and a yearly interest rate. Money can be deposited and withdrawn, and once a month the bank adds interest. As in Lab 3, if the yearly rate is `annual_rate` percent, then each month

```text
new balance = old balance * (1 + annual_rate / 100 / 12)
```

For example, $1,000 at 12 percent a year earns 1 percent a month: $1,010.00 after one month, and $1,126.83 after twelve.

A real bank enforces some rules, and your class should too. A deposit or withdrawal must be a positive amount. You cannot withdraw more than the balance. And an account cannot be opened with a negative balance or a negative interest rate. Breaking any of these rules should raise a `ValueError`, leaving the account unchanged.

## Instructions

Work in your `cosc-python-week8` repository. Put the class in `account.py`, the tests in `test_account.py`, and the program in `goal.py`. Use the exact names given below, give the class and every method a docstring, and add the GitHub Actions workflow from Week 7 at the start, so that every push is tested.

1. **Header and workflow.** Start `account.py` with a header comment. Add `.github/workflows/tests.yml`. Commit and push.
2. **The class.** Write a class `SavingsAccount` whose `__init__` takes `owner`, `annual_rate`, and an optional `balance` that defaults to 0, and stores all three as attributes with those names. It should raise a `ValueError` if `annual_rate` or `balance` is negative.
3. **Deposit and withdraw.** Write `deposit(amount)`, which adds `amount` to the balance, and `withdraw(amount)`, which subtracts it. Both raise a `ValueError` if `amount` is 0 or less. `withdraw` also raises a `ValueError` with the message `insufficient funds` if `amount` is more than the balance. Withdrawing exactly the whole balance is allowed.
4. **Interest.** Write `add_monthly_interest()`, which updates the balance using the formula above.
5. **Printing.** Write `__str__`, which returns the owner and the balance in the form `Ada's account: $1,005.00`.
6. **Tests.** In `test_account.py`, write a helper function `make_account()` that returns a new account to use in tests, and tests that cover at least:
    - a new account's attributes, with and without a starting balance,
    - each of the two ways `__init__` can raise,
    - a deposit, and a deposit of 0,
    - a withdrawal, a withdrawal of the whole balance, and a withdrawal of more than the balance, which should raise **and** leave the balance unchanged,
    - one month of interest, and twelve months, using the values in the problem background (round to 2 decimal places before comparing),
    - `__str__`,
    - two accounts being independent.

    Commit and push, and check on the Actions tab that the run is green.
7. **The program.** In `goal.py`, import `SavingsAccount` and write a `main()` that asks for an owner, a savings goal, a monthly deposit, and a yearly rate, then creates an account with a balance of 0 and simulates the months as in Lab 3: each month, add the interest, then make the deposit. Each time a year ends, print the account, and when the goal is reached, print the number of months and the account, in the format below.
8. **Compare.** Open your `savings.py` from Lab 3. At the bottom of `goal.py`, add a comment of two or three sentences comparing the two programs: what moved into the class, and what is easier to test now.
9. **Commit.** Run the examples below. When they match, `pytest` passes, and the Actions run is green, commit and push.

## Test your work

These match the results of Lab 3, as they should.

```text
Account owner: Ada
Savings goal: 5000
Monthly deposit: 200
Yearly interest rate (percent): 6
After year 1: Ada's account: $2,467.11
After year 2: Ada's account: $5,086.39
Goal reached after 24 months.
Ada's account: $5,086.39
```

```text
Account owner: Alan
Savings goal: 1000
Monthly deposit: 100
Yearly interest rate (percent): 0
Goal reached after 10 months.
Alan's account: $1,000.00
```

Some values your tests can use:

| Starting balance | Rate | After | Balance |
|---|---|---|---|
| 1000 | 12 | 1 month of interest | 1010.00 |
| 1000 | 12 | 12 months of interest | 1126.83 |
| 1000 | 6 | 1 month of interest | 1005.00 |
| 50 | any | withdrawing 50 | 0 |

> **Instructor note**: New lab, closing the course by rebuilding Lab 3 with a class, so the outputs match Lab 3 exactly. Goal.py does no input checking; students who want to can reuse get_int-style helpers from Week 7. The comparison comment in step 8 is a short reflection worth reading.

## Submission

1. Run `pytest` and check that every test passes, and that the latest run on the Actions tab has a green tick.
2. Run `git status` and check that there is nothing left to commit, then check with `git log --oneline` that you have at least three commits of your own for this lab.
3. Open your repository on GitHub and check that `account.py`, `test_account.py`, `goal.py`, and the workflow file are there with your latest changes.
4. Submit the link to your repository on Canvas.
