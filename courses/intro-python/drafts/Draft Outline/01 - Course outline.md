# Introduction to Programming in Python: course outline

Drafted 2026-12-02. This file is for the instructor and is not published.

## Structure

The course runs for 8 weeks. Each week teaches part of the Python language and one software engineering habit, in a lesson whose title begins with "Habit". Every week ends with a lab that uses that week's habit. Only Week 1 is written; Weeks 2 to 8 are titles in `content/course.json` and appear on the site as not yet posted.

| Week | Topic | Python | Habit | Lab |
|---|---|---|---|---|
| 1 | Getting started | Programs, values, variables, types, input and output | Saving work with git (status, add, commit, push) | Lab 1: road trip cost |
| 2 | Making decisions | Booleans, comparisons, `if`/`elif`/`else`, `and`/`or`/`not` | Reading a traceback | Lab 2 |
| 3 | Repeating with loops | `while`, `for`, `range`, counting and totals | Stepping through code with the debugger | Lab 3 |
| 4 | Functions | Parameters, return values, docstrings, scope | Checking work with `assert` | Lab 4 |
| 5 | Lists and strings | Lists, looping over lists, string methods | A first pytest file | Lab 5 |
| 6 | Dictionaries and files | Dictionaries, reading and writing files | Writing the test first | Lab 6 |
| 7 | Errors and modules | `try`/`except`, modules and imports | Tests run by a GitHub Action; peer code review | Lab 7 |
| 8 | Classes | Classes, attributes, methods, `__init__` | Testing methods | Lab 8 |

## Decisions to check

- **Workspace.** Students work in GitHub Codespaces (VS Code in the browser, with Python and git installed), not Colab. Git, the debugger, pytest and GitHub Actions all work the same way there as on a laptop, and nobody has to install anything in Week 1. The cost is that every student needs a GitHub account from day one.
- **Starter repository.** Lesson 1 assumes a template repository, linked from Canvas, that students copy with "Use this template". It should include a `.devcontainer/devcontainer.json` that adds the Python extension. GitHub Classroom would do the copying and collect repositories for grading.
- **Lessons run as scripts, not notebooks.** Programs are `.py` files run with `python file.py`. Quick experiments use the Python shell (`>>>`). This keeps the course close to how tests and git work, but differs from the old COSC 130 notebooks.
- **One lab per week.** The old course had 5 homeworks and 3 projects. This plan has 8 weekly labs, each laid out like the old homework: problem background, then numbered steps that name the exact variables.
- **Exercises.** Each lesson has one or two exercises under their own headings, with a sample solution in a folded callout (`:::solution`).
- **Style.** Ruff and PEP 8 are optional, introduced at the end of Lesson 01-01. Snake case and meaningful names are taught in Lesson 01-02.
- **Testing.** pytest's `parametrize` is not used. Several cases are tested with a loop over a list of cases, or with separate small test functions.
- **No course code yet.** `course.json` has no `code` or `term`; add them once the course is scheduled.
- **No slides yet.** The other courses have one deck per lesson; this one has none so far.

## Still to do

- Slides for Week 1, if wanted.
- Weeks 2 to 8.
- The starter repository and its Canvas link.
- The links in `03 - Supplementary Resources.md` have not been checked, since the drafting environment could not reach those sites.
