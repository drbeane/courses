# Week 7: Habit: peer code review

**Introduction to Programming in Python** · Building larger programs

On almost every software team, code is read by someone other than its author before it is accepted. This is called **code review**, and it is one of the most effective ways known to catch bugs. A second reader spots the case you never thought of, the variable name that confused them, and the test that is missing. It is also how programmers learn from each other. This week you will review a classmate's program, and they will review yours.

## How a review works

A review has three parts, in this order.

1. **The author shares finished work.** The code runs, its tests pass, and it is committed and pushed. A reviewer's time is better spent on problems the author could not find alone.
2. **The reviewer reads the code and writes comments.** Each comment points to a particular place in the code and says something specific about it.
3. **The author responds.** For each comment, the author either changes the code or explains why not, and then commits the result.

Professional teams do this with a feature of GitHub called a pull request, which shows a proposed change and lets reviewers comment on each line. You may meet pull requests in later courses. In this course, you will read your partner's files and write your comments in a short review, and Canvas explains where.

## Reading someone else's code

Reading code is a different skill from writing it, and it takes practice. These steps, in order, make it manageable.

1. **Run it first.** Run the tests, then run the program with the examples from the instructions. You will read the code differently once you know whether it works.
2. **Start at `main()`.** Read the program from the top level down. A well-organized `main()` tells you what the steps are, and each function it calls is a place to look next.
3. **Read one function at a time.** Read its name and docstring, decide what you expect it to do, and then check whether the body does that.
4. **Try to break it.** Think of an input the author might not have, such as an empty file, a negative number, or a blank line, and try it.

## What to look for

Work through this checklist, roughly in order of importance.

1. **Does it work?** Do the tests pass? Does the program give the right output for the examples, and for the unusual inputs you tried?
2. **Is it tested?** Is there a test for each function, including the boundaries and the bad-input cases? Is there a case the tests miss?
3. **Can you understand it?** Do the names say what things are? Does each function have a docstring that matches what it does? If you had to read a line three times, say so. That is useful information, not a criticism of you.
4. **Is it well divided?** Does each function do one job? Is there repeated code that could be a function, or a long function that could be split? Is there a magic number that should be a constant?
5. **Style**, last. If a tool such as ruff checks style automatically, leave style to it.

You do not have to find something wrong. "I read this carefully and it looks good" is a perfectly valid review, as long as it is true.

## Giving feedback

Review the code, not the person. Begin each comment with the file and line it is about, so the author can find it. Compare these comments on the same line.

| Less helpful | More helpful |
|---|---|
| "This is wrong." | "`rainfall.py`, line 14: if the file has a blank line, I think `float(line)` raises a `ValueError` here. Should this be inside the `try`?" |
| "Bad name." | "`rainfall.py`, line 22: I wasn't sure what `x2` holds. Would `total_rainfall` work?" |
| "Why didn't you use a function?" | "`report.py`, lines 30 to 32: these three lines also appear at line 41. Could they be a function, so a fix only needs making once?" |

Be specific, explain why, and suggest a fix when you can. Asking a question is often better than making a claim, because you might be missing something. Say what is good, too. "Nice test for the tie case, I hadn't thought of that" tells the author what to keep doing.

## Receiving feedback

When you receive a review, read each comment and either change the code or decide not to, with a reason. Both are fine. A comment you disagree with is still useful, because it shows you where a reader was confused. After each change, run your tests, and commit with a message that says what you fixed.

Remember that the reviewer is helping you. Every bug they find is one that did not reach your users, or your grade.

## Exercise: review a small function

Read this version of `drop_lowest` from Week 5, as if a classmate had asked you to review it. Write at least two review comments, following the advice above.

```python
def drop_lowest(s):
    s.remove(min(s))
    return s
```

:::solution Show sample comments
- "Line 2: if `s` is empty, I think `min(s)` raises a `ValueError`. The lab says a list with fewer than two scores should come back unchanged. Could you add a check, and a test for an empty list and a one-item list?"
- "Line 2: `s.remove` changes the list the caller passed in, so after `drop_lowest(scores)`, `scores` itself has lost a score. Could you work on a copy (`s[:]`) and return that? A test that checks the original list afterward would catch this."
- "Line 1: a small one. Could the parameter be called `scores`? And the function needs a docstring."

The first two are about correctness, so they come first. The last is minor, and worded as a suggestion.
:::

## Key terms

- **Code review**: Having someone other than the author read code before it is accepted, to find problems and share knowledge.
- **Reviewer**: The person who reads and comments on someone else's code.
- **Author**: The person who wrote the code being reviewed.
