# Week 3: Habit: stepping through code with the debugger

**Introduction to Programming in Python** · Control flow

Last week you learned to read the error message when a program crashes. But a loop that gives the wrong answer does not crash. It just quietly prints the wrong number. To find a mistake like that, you need to see what the program is doing, one step at a time. This week's habit is using a **debugger**, a tool that pauses your program and lets you watch every variable change.

## Why not just add print()?

Adding `print()` lines is a perfectly good way to see inside a program, and every programmer does it. But it has limits. You have to guess in advance which values to print, a loop that runs 500 times prints 500 lines, and you have to remember to remove the prints afterward. A debugger shows you every variable at once, at exactly the moment you choose, without changing your code.

## A program with a bug

Here is a program that should add up the whole numbers from 1 to `n`. For `n = 4`, the answer should be 1 + 2 + 3 + 4 = 10.

```python
# sum_to_n.py: add the whole numbers from 1 to n
n = int(input("Add up to: "))
total = 0
for i in range(1, n):
    total += i
print(f"The sum of 1 to {n} is {total}.")
```

```text
Add up to: 4
The sum of 1 to 4 is 6.
```

No error, just a wrong answer. Copy this into a file called `sum_to_n.py`, and let's use the debugger to find out why.

## Setting a breakpoint

A **breakpoint** marks a line where the program should pause. In VS Code, move the mouse to the left of the line numbers, next to line 5 (`total += i`), and click. A red dot appears. Click it again to remove it.

## Starting the debugger

Open the **Run and Debug** panel on the left side of the window (the triangle with a small bug), and choose **Run and Debug**. If VS Code asks what kind of program to debug, choose **Python Debugger**, then **Python File**. You can also press **F5**.

The program starts in the terminal as usual and asks for a number. Type 4 and press Enter. Then the program pauses at your breakpoint, and the line is highlighted. That line has **not run yet**; the highlight shows the next line Python is about to run.

## Looking at variables

While the program is paused, the **Variables** section of the Run and Debug panel lists every variable and its current value. Right now it shows something like this:

```text
i = 1
n = 4
total = 0
```

You can also hover the mouse over any variable in the editor to see its value.

## Stepping

The debug toolbar, which appears at the top of the window, has buttons for moving through the program. You will use three of them most.

| Button | Key | What it does |
|---|---|---|
| **Continue** | F5 | Run until the next breakpoint, or the end of the program. |
| **Step Over** | F10 | Run the highlighted line, then pause on the next one. |
| **Stop** | Shift+F5 | End the program. |

There are also **Step Into** and **Step Out**, which you will use with functions in Week 4.

Press **Continue** a few times and watch the Variables section. Each time, the loop goes around once and pauses again at line 5.

| Pause | `i` | `total` before the line runs |
|---|---|---|
| 1st | 1 | 0 |
| 2nd | 2 | 1 |
| 3rd | 3 | 3 |

Then, on the next Continue, the program finishes and prints 6. The loop never paused with `i = 4`. That is the bug: `range(1, n)` stops **before** `n`. The fix is `range(1, n + 1)`.

This is exactly the kind of off-by-one error that is hard to spot by reading the code, and easy to spot by watching it run.

## A routine for logic errors

When a program runs but gives the wrong answer, work through these steps.

1. **Pick a small input whose answer you know.** For a loop, choose one that runs only a few times, like `n = 4` instead of `n = 1000`.
2. **Predict the values.** Before you start the debugger, write down what each variable should be on each iteration.
3. **Set a breakpoint where things might go wrong,** usually the first line inside the loop.
4. **Step through and compare.** The first place where the debugger's values differ from your predictions is where the bug is.

Step 2 is the important one. A debugger only shows you what the program does. You find the bug by comparing that with what it **should** do, and that comparison is up to you.

## Exercise: find the bug

This program should count the multiples of 3 between 1 and 30, which is 10, but it prints 1. Use the debugger to find the problem. Set a breakpoint on the `if` line and step through the first few iterations.

```python
# multiples.py: count the multiples of 3 from 1 to 30
count = 0
for n in range(1, 31):
    if n % 3 == 0:
        count = 1
print(count)
```

:::solution Show the fix
Watching `count` shows that it changes from 0 to 1 when `n` is 3, then stays at 1 when `n` is 6, 9, and so on. The line `count = 1` sets `count` to 1 each time instead of adding 1. It should be `count += 1`.
:::

## Key terms

- **Debugger**: A tool that runs a program one step at a time and shows the values of its variables.
- **Breakpoint**: A marked line where the debugger pauses the program before running that line.
- **Step Over**: A debugger command that runs the current line and pauses on the next one.
- **Continue**: A debugger command that runs the program until the next breakpoint.
