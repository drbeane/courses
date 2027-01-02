# Introduction to Programming in Python: course outline

Drafted 2026-12-02. This file is for the instructor and is not published.

## Structure

The course runs for 8 weeks. Each week teaches part of the Python language and one software engineering habit, in a lesson whose title begins with "Habit". Every week ends with a lab that uses that week's habit. All 8 weeks are written. Weeks 6 and 8 have three lessons; the others have four.

| Week | Topic | Python | Habit | Lab |
|---|---|---|---|---|
| 1 | Getting started | Programs, values, variables, types, input and output | Saving work with git (status, add, commit, push) | Lab 1: road trip cost |
| 2 | Making decisions | Booleans, comparisons, `if`/`elif`/`else`, `and`/`or`/`not` | Reading a traceback | Lab 2: movie ticket prices |
| 3 | Repeating with loops | `while`, `for`, `range`, counting and totals | Stepping through code with the debugger | Lab 3: savings goal |
| 4 | Functions | Parameters, return values, docstrings, scope, planning a program | Checking work with `assert` | Lab 4: loan payments |
| 5 | Lists and strings | Lists, looping over lists, string methods | A first pytest file | Lab 5: quiz scores, with student-written tests |
| 6 | Dictionaries and files | Dictionaries, reading and writing files | Writing the test first, refactoring | Lab 6: word counts, built test first |
| 7 | Errors and modules | `try`/`except`, modules and imports | Tests run by a GitHub Action; peer code review | Lab 7: rainfall data, with student-designed functions, merged through a reviewed pull request |
| 8 | Classes | Classes, attributes, methods, `__init__` | Testing methods | Lab 8: savings account class, rebuilding Lab 3 |

## Decisions to check

- **Workspace.** Students work in GitHub Codespaces (VS Code in the browser, with Python and git installed), not Colab. Git, the debugger, pytest and GitHub Actions all work the same way there as on a laptop, and nobody has to install anything in Week 1. The cost is that every student needs a GitHub account from day one.
- **Starter repository.** Lesson 1 assumes a template repository, linked from Canvas, that students copy with "Use this template". It should include a `.devcontainer/devcontainer.json` that adds the Python extension. GitHub Classroom would do the copying and collect repositories for grading.
- **Lessons run as scripts, not notebooks.** Programs are `.py` files run with `python file.py`. Quick experiments use the Python shell (`>>>`). This keeps the course close to how tests and git work, but differs from the old COSC 130 notebooks.
- **One lab per week.** The old course had 5 homeworks and 3 projects. This plan has 8 weekly labs, each laid out like the old homework: problem background, then numbered steps that name the exact variables. Lab 7 is the exception: students choose their own functions.
- **Exercises.** Each lesson has one or two exercises under their own headings, with a sample solution in a folded callout (`:::solution`).
- **Style.** Ruff and PEP 8 are optional, introduced at the end of Lesson 01-01. Snake case and meaningful names are taught in Lesson 01-02.
- **Decomposition and refactoring (added 2027-01-02).** Lesson 04-03 teaches planning a program before writing it, Lesson 06-03 has an exercise that splits a long, tested function, and Lab 7 assesses students' own choice of functions. Lab 7 was chosen over Lab 8 because it is built from functions and its peer review gives each design a second reader, while Lab 8 specifies a class and rebuilds Lab 3. Point values for the design part are not set.
- **Testing.** pytest's `parametrize` is not used. Several cases are tested with a loop over a list of cases, or with separate small test functions.
- **No course code yet.** `course.json` has no `code` or `term`; add them once the course is scheduled.
- **No slides yet.** The other courses have one deck per lesson; this one has none so far.
- **`main()` from Week 4.** Programs use `main()` and `if __name__ == "__main__":` from Week 4 as a recipe, so that Week 5's tests can import functions. Week 7 explains it.
- **Peer review (Week 7).** Lab 7 needs students to see a partner's repository. With private Classroom repositories that means adding partners as collaborators, or a group assignment; see the instructor note on Lab 7.
- **Fictional data.** Book titles, the review text in Lab 6 and the rainfall file in Lab 7 are made up, to avoid copyright and real people's data.

## Still to do

- Slides, if wanted.
- The starter repositories (`cosc-python-week1` to `week8`) and their Canvas links. From Week 5 on, they should have pytest installed in the Codespace and a `.gitignore`.
- Check the GitHub Actions minutes available to the class's organization before Week 7.
- How Lab 7's review partners get access to each other's repositories.
- The links in `03 - Supplementary Resources.md` have not been checked, since the drafting environment could not reach those sites.
