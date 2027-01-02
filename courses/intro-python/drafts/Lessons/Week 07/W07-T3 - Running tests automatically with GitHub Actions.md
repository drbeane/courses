# Week 7: Running tests automatically with GitHub Actions

**Introduction to Programming in Python** · Building larger programs

This lesson is optional. It explains something that is already working in your repository, and nothing in it is required for the labs.

You now have tests, and running `pytest` before each commit is a good habit. But habits slip. It is late, the change was tiny, you are sure it is fine, and you push without running the tests. On a team it is worse, because you cannot know whether everyone else ran them. The professional answer is to have a machine run the tests every time anyone pushes, and to show the result next to each commit. This is called **continuous integration**, or CI, and on GitHub it is done with **GitHub Actions**.

## It is already set up

Your starter repositories for Weeks 7 and 8 come with this in place. Each time you push, GitHub runs `pytest` on your code and marks the commit with a green tick if every test passed, or a red cross if any test failed. You do not need to write or change anything for this to happen.

> **Instructor note**: This lesson was changed on 2027-01-02 from a required habit, in which students wrote the workflow file themselves, to an optional one. It assumes the Week 7 and Week 8 starter repositories include `.github/workflows/tests.yml` as shown below. Those repositories do not exist yet. Workflow runs in private repositories use the organization's Actions minutes, so check the allowance for the class size, or leave the workflow out and drop this lesson.

## Seeing a run

Open your repository on GitHub and select the **Actions** tab. You will see a list of runs, one for each push, each with a yellow dot while it is running and then a green tick or a red cross. The same mark appears next to the commit on your repository's main page and in its commit history.

Select a run, then the `test` job, to see the output of each step. Select the **Run the tests** step to see pytest's output, exactly as it would look in your own terminal.

A run on a repository with no test files yet ends with a red cross, because pytest reports that it found no tests. That is expected at the start of a lab, and it turns green once you push your first passing tests.

## When a run fails

If a push turns the mark red, GitHub sends you an email to say so. Open the run and the failed step, and read pytest's output the same way you would in your terminal: which test failed, on which line, and what the two sides of the comparison were.

There is one kind of failure you will not see in your codespace: a test that passes there but fails on GitHub. That nearly always means the test depends on something that is not committed, such as a data file you forgot to add, or a module you installed by hand. Those are the problems CI exists to catch, because the next person to copy your repository would hit them too.

To fix a failing run, fix the code in your codespace, run `pytest` there, commit, and push. GitHub runs the tests again on the new commit.

## How it works

GitHub Actions runs a list of steps on one of GitHub's computers whenever something happens in your repository, such as a push. The list of steps is called a **workflow**, and it lives in a file in your repository, so it is saved and shared like any other code. Yours is the file `.github/workflows/tests.yml`.

```yaml
name: Tests

on: [push]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - name: Get the code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install pytest
        run: pip install pytest

      - name: Run the tests
        run: pytest
```

This file is written in **YAML**, a format for settings files. Like Python, it uses indentation to show what belongs to what. You do not need to be able to write it, but you can read most of it.

- **`on: [push]`** says when to run the workflow, which is on every push.
- **`runs-on: ubuntu-latest`** asks for a fresh computer running Ubuntu Linux. Each run starts from a completely new machine, so nothing from your codespace is there except what is committed to the repository.
- **`steps`** is the list of steps, run in order. They are the same ones you would do on a new computer: get a copy of the code, install Python, install pytest, and run `pytest`.

Most programmers do not write a file like this from memory. They copy one from a project they trust and adjust it.

## Why this matters

Continuous integration turns "I think the tests pass" into "GitHub shows they pass, on a clean machine, for every commit." A green tick is something a teammate, an instructor, or a future employer can see at a glance.

## Exercise: read a run

After your next push to your Week 7 repository, open the **Actions** tab and find the run. In the **Run the tests** step, find the line that says `collected` followed by a number of tests. Does it match the number of test functions in your test file?

:::solution Show what to look for
The **Run the tests** step shows pytest's usual output, starting with a few lines of version information and then a line like `collected 12 items`. The number should match your count of `test_` functions, where a test with a loop over cases counts as one. If the run fails with `ModuleNotFoundError`, check that the module was committed and pushed, not only its test file.
:::

## Key terms

- **Continuous integration (CI)**: Automatically building and testing a project every time code is pushed.
- **GitHub Actions**: GitHub's tool for running workflows, such as tests, when something happens in a repository.
- **Workflow**: A YAML file in `.github/workflows` that lists when to run and what steps to run.
- **YAML**: A text format for settings files, which uses indentation to show structure.
