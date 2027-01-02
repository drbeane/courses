# Week 1: Lab 1

**Introduction to Programming in Python** · Getting started

In this lab, you will write a complete program that asks for input, does a calculation, and reports the results neatly. You will also save your work with git as you go, with at least three commits, and sync it to GitHub.

## Problem background

You and some friends are planning a road trip, and you want to know what the gas will cost and how to split it fairly. The number of gallons of gas a car uses on a trip is

```text
gallons = distance / miles_per_gallon
```

and the cost of the gas is the number of gallons times the price of one gallon. The riders split the cost evenly.

For example, a 250-mile trip in a car that gets 25 miles per gallon uses 10 gallons. At $3.20 a gallon, that costs $32.00, or $16.00 each for 2 riders.

## Instructions

Work in your `cosc-python-week1` repository, in a new file named `trip.py`. Use the exact variable names given below.

1. **Header.** Start the file with a comment giving the file's name, your name, and one sentence describing what the program does.
2. **Input.** Ask the user for four values, and store each in a variable of the right type.
   - `distance`: the length of the trip in miles, as a float.
   - `mpg`: the car's miles per gallon, as a float.
   - `gas_price`: the price of one gallon in dollars, as a float.
   - `riders`: the number of people splitting the cost, as an integer.
3. **Commit.** Run the program to check that it asks all four questions without errors. Then commit `trip.py` with a clear message and sync, using the Source Control panel.
4. **Calculation.** Compute three new variables.
   - `gallons`: the gallons of gas used, as described above.
   - `total_cost`: the cost of that gas.
   - `cost_per_rider`: each rider's share of the total cost.
5. **Output.** Print a short report in exactly the format shown in the next section. Show gallons with one decimal place and dollar amounts with two.
6. **Round trip.** Add one more line to the report giving the cost per rider if the group drives home the same way. Store it in a variable named `round_trip_per_rider` before printing it.
7. **Commit.** Run the program with the test values below. When the output matches, commit and sync again.
8. **Your own trip.** Run the program for a trip you might actually take, and add a comment at the bottom of `trip.py` recording the inputs you used and the cost per rider it reported. Commit and sync a final time.

## Test your work

With these inputs, your program's output should match the lines below exactly, apart from the values the user types.

```text
Trip distance in miles: 250
Miles per gallon: 25
Price of gas per gallon: 3.20
Number of riders: 2

Gas needed: 10.0 gallons
Total cost: $32.00
Cost per rider: $16.00
Round trip per rider: $32.00
```

Then try a second set of inputs whose answer you work out by hand first, such as a 90-mile trip at 30 miles per gallon, $3.00 a gallon, and 3 riders. A program that is right on one example can still be wrong, and checking a second case by hand is how you find out.

> **Instructor note**: New lab, laid out like the old COSC 130 homework (problem background, then numbered steps that name exact variables). The Canvas submission step below assumes students submit a repository link; a GitHub Classroom assignment would make collecting repositories easier.

## Submission

1. Open the Source Control panel and check that it lists no changes and shows no **Sync Changes** button.
2. Open your repository on GitHub and check that `trip.py` is there with your latest changes. Then open the commit history and check that it has at least three commits of your own, each with a clear message.
3. Submit the link to your repository on Canvas.
