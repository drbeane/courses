# Introduction to Programming in Python: course outline

Drafted 2026-12-02. This file is for the instructor and is not published.

## Structure

The course runs for 8 weeks. Each week teaches part of the Python language and one software engineering habit, in a lesson whose title begins with "Habit". Every week also has a short set of practice problems and ends with a lab that uses that week's habit. All 8 weeks are written.

The workload was lightened on 2027-01-02 for a 3-credit freshman course with no programming experience assumed. The changes are listed under "Workload changes" below.

| Week | Topic | Python | Habit | Lab |
|---|---|---|---|---|
| 1 | Getting started | Programs, values, variables, types, input and output | Saving work with git, using VS Code's Source Control buttons | Lab 1: road trip cost |
| 2 | Making decisions | Booleans, comparisons, `if`/`elif`/`else`, `and`/`or`/`not` | Reading a traceback; git in the terminal (status, add, commit, push, log) | Lab 2: movie ticket prices |
| 3 | Repeating with loops | `while`, `for`, `range`, counting and totals | Stepping through code with the debugger | Lab 3: savings goal |
| 4 | Functions | Parameters, return values, docstrings, scope, planning a program | Checking work with `assert` | Lab 4: loan payments |
| 5 | Lists and strings | Lists, looping over lists, list comprehensions (brief, not assessed), string methods | A first pytest file | Lab 5: quiz scores, with student-written tests |
| 6 | Dictionaries, tuples, sets, and files | Dictionaries, tuples and sets (brief), reading and writing files | Refactoring with tests, with a brief introduction to writing a test first | Lab 6: word counts, with tests and one refactoring |
| 7 | Errors and modules | `try`/`except`, modules and imports | Peer code review; GitHub Actions is an optional lesson | Lab 7: rainfall data, with student-designed functions and a written peer review |
| 8 | Classes | Classes, attributes, methods, `__init__` | Testing methods | Lab 8: savings account class, rebuilding Lab 3 |

Each week's last lesson is "Practice problems". Week 2 has six lessons, Weeks 6 and 7 have five including one brief or optional lesson, Week 8 has four, and the others have five.

## Workload changes (2027-01-02)

- **Git in Week 1 is buttons only.** Lesson 01-04 teaches stage, commit and sync in the Source Control panel. The typed commands moved to a new short lesson, 02-05. Lab 1 is submitted with the buttons, and labs from Lab 2 on use `git status` and `git log --oneline` in their submission steps.
- **GitHub Actions is optional and set up in advance.** Lesson 07-03 is marked optional and explains a workflow that the Week 7 and 8 starter repositories are assumed to include. Labs 7 and 8 no longer ask students to add it or to check the Actions tab.
- **No branches or pull requests.** Lesson 07-04 teaches code review as reading a partner's files and writing comments that name a file and line. Lab 7 keeps the student-chosen functions and `PLAN.md`, and ends with a written review and a response to it.
- **Test first is a brief introduction.** Lesson 06-04 (was 06-03, "Writing the test first") is now "Refactoring with tests". It keeps the refactoring material and the split-a-function exercise, and introduces test-driven development in one section as something students are not required to do. Lab 6 asks for tests after each function and one refactoring at the end.
- **Practice problems.** Each week has four short problems with a check script students run themselves, `python check_weekN.py`. Weeks 1 to 3 check whole programs by their output. Weeks 4 to 8 check functions and classes in `practice.py`. The scripts are in `content/files/` and use only plain Python, so they work before pytest is introduced. All eight were run against the sample solutions on the pages.
- **Tuples, sets and list comprehensions.** Tuples and sets have a brief lesson, 06-02, and two Week 6 practice problems. List comprehensions are a short section of Lesson 05-02, stated as not graded.

## Decisions to check

- **Workspace.** Students work in GitHub Codespaces (VS Code in the browser, with Python and git installed), not Colab. Git, the debugger and pytest all work the same way there as on a laptop, and nobody has to install anything in Week 1. The cost is that every student needs a GitHub account from day one.
- **Starter repository.** Lesson 1 assumes a template repository, linked from Canvas, that students copy with "Use this template". It should include a `.devcontainer/devcontainer.json` that adds the Python extension. GitHub Classroom would do the copying and collect repositories for grading.
- **Lessons run as scripts, not notebooks.** Programs are `.py` files run with `python file.py`. Quick experiments use the Python shell (`>>>`). This keeps the course close to how tests and git work, but differs from the old COSC 130 notebooks.
- **One lab per week.** The old course had 5 homeworks and 3 projects. This plan has 8 weekly labs, each laid out like the old homework: problem background, then numbered steps that name the exact variables. Lab 7 is the exception: students choose their own functions.
- **Exercises.** Each lesson has one or two exercises under their own headings, with a sample solution in a folded callout (`:::solution`).
- **Style.** Ruff and PEP 8 are optional, introduced at the end of Lesson 01-01. Snake case and meaningful names are taught in Lesson 01-02.
- **Decomposition and refactoring (added 2027-01-02).** Lesson 04-03 teaches planning a program before writing it, Lesson 06-04 has an exercise that splits a long, tested function, and Lab 7 assesses students' own choice of functions. Lab 7 was chosen over Lab 8 because it is built from functions and its peer review gives each design a second reader, while Lab 8 specifies a class and rebuilds Lab 3. Point values for the design part are not set.
- **Testing.** pytest's `parametrize` is not used. Several cases are tested with a loop over a list of cases, or with separate small test functions.
- **No course code yet.** `course.json` has no `code` or `term`; add them once the course is scheduled.
- **No slides yet.** The other courses have one deck per lesson; this one has none so far.
- **`main()` from Week 4.** Programs use `main()` and `if __name__ == "__main__":` from Week 4 as a recipe, so that Week 5's tests can import functions. Week 7 explains it.
- **Peer review (Week 7).** Lab 7 needs students to see a partner's code and exchange written reviews. The pages leave the mechanism to Canvas. A Canvas peer review assignment is the simplest route; see the instructor note on Lab 7.
- **Practice problems are not tied to a grade.** The check scripts print a pass count and report nothing to Canvas. Whether practice counts, and how, is undecided.
- **Fictional data.** Book titles, the review text in Lab 6 and the rainfall file in Lab 7 are made up, to avoid copyright and real people's data.

## Still to do

- Slides, if wanted.
- The starter repositories (`cosc-python-week1` to `week8`) and their Canvas links. From Week 5 on, they should have pytest installed in the Codespace and a `.gitignore`. Each should include that week's `check_weekN.py` from `content/files/`, and Weeks 7 and 8 should include `.github/workflows/tests.yml` as shown in Lesson 07-03.
- Check the GitHub Actions minutes available to the class's organization before Week 7, or leave the workflow out and drop the optional lesson.
- How Lab 7's review partners see each other's code and where they write their reviews.
- Check the Source Control button labels in Lesson 01-04 against the current VS Code in Codespaces.
- The links in `03 - Supplementary Resources.md` have not been checked, since the drafting environment could not reach those sites.
