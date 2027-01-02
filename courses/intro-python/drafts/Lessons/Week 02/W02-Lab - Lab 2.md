# Week 2: Lab 2

**Introduction to Programming in Python** · Control flow

In this lab, you will write a program that works out the price of a movie ticket from a set of pricing rules. The rules overlap, so the order of your conditions matters, and you will need to test the edges carefully. You will also keep a short record of the errors you meet and how you fixed them.

## Problem background

A local theater prices its tickets as follows.

- **Base price by age.** Children under 12 pay $8.00. Seniors aged 65 or older pay $9.00. Everyone else pays $12.50.
- **Matinee discount.** Any show that starts before 5 PM is $2.00 off the base price.
- **Tuesday special.** On Tuesdays, every ticket is $6.00, whatever the age or time. This rule replaces the others.

Show times are given on a 24-hour clock as a whole number from 0 to 23, so 2 PM is `14` and 7 PM is `19`. A show that starts before 5 PM has an hour less than `17`.

## Instructions

Work in your `cosc-python-week2` repository, in a new file named `ticket.py`. Use the exact variable names given below.

1. **Header.** Start the file with a comment giving the file's name, your name, and one sentence describing what the program does.
2. **Input.** Ask the user for three values.
   - `age`: the customer's age, as an integer.
   - `day`: the day of the week, as a string. Use `.strip().lower()` so that `Tuesday`, `tuesday`, and ` TUESDAY ` all become `"tuesday"`.
   - `hour`: the hour the show starts, as an integer.
3. **Base price.** Use an `if`/`elif`/`else` chain to set `base_price` from the customer's age.
4. **Commit.** Print `base_price` temporarily, run the program with a few ages, and check the results. Then commit and push.
5. **Final price.** Set `price`, applying the matinee discount and the Tuesday special. Think about which rule must be checked first.
6. **Invalid times.** If `hour` is less than 0 or greater than 23, print `Invalid showtime.` and nothing else. Otherwise, print the price in the format shown below. Remove the temporary print from Step 4.
7. **Commit.** Run every test in the next section. When they all match, commit and push.
8. **Error log.** At the bottom of `ticket.py`, add a comment listing at least two errors you met while writing this lab. For each, give the error type, the line number, and what you changed to fix it. If your program never crashed, use errors from this week's exercises. Commit and push a final time.

## Test your work

Run your program once for each row of the table, and check that it prints the expected output.

| Age | Day | Hour | Expected output |
|---|---|---|---|
| 30 | Friday | 19 | `Ticket price: $12.50` |
| 10 | Saturday | 14 | `Ticket price: $6.00` |
| 70 | Sunday | 20 | `Ticket price: $9.00` |
| 65 | Sunday | 16 | `Ticket price: $7.00` |
| 12 | Monday | 17 | `Ticket price: $12.50` |
| 40 | Tuesday | 21 | `Ticket price: $6.00` |
| 8 | TUESDAY | 11 | `Ticket price: $6.00` |
| 30 | Monday | 25 | `Invalid showtime.` |

Several rows sit right on a boundary: an age of exactly 12 or 65, a show at exactly 5 PM. If one of these is wrong, check whether you used `<` where you meant `<=`, or the reverse.

> **Instructor note**: New lab. The error log in Step 8 gives the traceback lesson a graded product without making students submit broken code.

## Submission

1. In the terminal, run `git status` and check that there is nothing left to commit, then run `git log --oneline` and check that your repository has at least three commits of your own, each with a clear message.
2. Open your repository on GitHub and check that `ticket.py` is there with your latest changes.
3. Submit the link to your repository on Canvas.
