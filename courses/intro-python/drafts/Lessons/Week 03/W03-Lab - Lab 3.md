# Week 3: Lab 3

**Introduction to Programming in Python** · Control flow

In this lab, you will write a program that works out how long it takes to reach a savings goal by putting away the same amount each month. You will use a `while` loop to check the user's input and another to simulate the months, and you will use the debugger to check your loop against values worked out by hand.

## Problem background

Suppose you open a savings account with a balance of $0 and deposit the same amount at the end of every month. The bank pays interest monthly. If the account's yearly interest rate is `annual_rate` percent, then each month's rate, as a decimal, is

```text
monthly_rate = annual_rate / 100 / 12
```

At the end of each month, the account first earns interest on its balance, and then the deposit is added:

```text
new balance = old balance * (1 + monthly_rate) + deposit
```

For example, with deposits of $200 a month at 6 percent a year, the monthly rate is 0.005. After month 1 the balance is $200.00. After month 2 it is 200 × 1.005 + 200 = $401.00, and after month 3 it is 401 × 1.005 + 200 = $603.005. The interest is small at first, but it grows as the balance does. (A bank would round to the cent each month. This program keeps every digit, so its totals can differ from a bank's by a few cents.)

## Instructions

Work in your `cosc-python-week3` repository, in a new file named `savings.py`. Use the exact variable names given below.

1. **Header.** Start the file with a comment giving the file's name, your name, and one sentence describing what the program does.
2. **Input.** Ask the user for three values, each as a float: `goal`, the amount they want to save; `deposit`, the amount they will deposit each month; and `annual_rate`, the yearly interest rate as a percent (for example, `6` for 6 percent).
3. **Check the input.** The deposit must be greater than 0, or the goal would never be reached. Use a `while` loop that prints `The deposit must be greater than 0.` and asks again, for as long as `deposit` is 0 or less. Do the same for `annual_rate`, which must be 0 or more, with the message `The rate cannot be negative.`
4. **Commit.** Run the program and check that the input loops work. Then commit and push.
5. **Simulate.** Create `balance`, starting at 0, and `months`, starting at 0. Use a `while` loop that runs as long as `balance` is less than `goal`. Each time around, update `balance` using the formula above and add 1 to `months`.
6. **Yearly summary.** Inside the loop, each time `months` is a multiple of 12, print a line like `After year 1: $2,467.11`.
7. **Result.** After the loop, print the number of months and the final balance, in the format shown below.
8. **Debug.** Set a breakpoint on the first line inside your simulation loop and run the program in the debugger with the second test case below. Step through the first three months and check `balance` against the values in the problem background. The debugger may show the month 3 value as `603.0049999999999`, the same float rounding you met in Week 1. At the bottom of `savings.py`, add a comment giving the value of `balance` that the debugger showed after month 3.
9. **Commit.** Run all the tests below. When they match, commit and push.

## Test your work

With no interest, the arithmetic is easy to check by hand.

```text
Savings goal: 1000
Monthly deposit: 100
Yearly interest rate (percent): 0
Goal reached after 10 months.
Final balance: $1,000.00
```

With interest:

```text
Savings goal: 5000
Monthly deposit: 200
Yearly interest rate (percent): 6
After year 1: $2,467.11
After year 2: $5,086.39
Goal reached after 24 months.
Final balance: $5,086.39
```

And with invalid input first:

```text
Savings goal: 10000
Monthly deposit: 0
The deposit must be greater than 0.
Monthly deposit: 250
Yearly interest rate (percent): -1
The rate cannot be negative.
Yearly interest rate (percent): 4.5
After year 1: $3,062.66
After year 2: $6,266.01
After year 3: $9,616.52
Goal reached after 38 months.
Final balance: $10,189.72
```

> **Instructor note**: New lab, with a finance formula in the style of the old COSC 130 homework. Year 3 of the last test is printed because month 36 comes before the goal is reached in month 38.

## Submission

1. Run `git status` and check that there is nothing left to commit, then check with `git log --oneline` that you have at least two commits of your own for this lab.
2. Open your repository on GitHub and check that `savings.py` is there with your latest changes.
3. Submit the link to your repository on Canvas.
