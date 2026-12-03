# Week 7: Habit: running tests automatically with GitHub Actions

**Introduction to Programming in Python** · Building larger programs

You now have tests, and running `pytest` before each commit is a good habit. But habits slip. It is late, the change was tiny, you are sure it is fine, and you push without running the tests. On a team it is worse: you cannot know whether everyone else ran them. The professional answer is to have a machine run the tests every time anyone pushes, and to show the result next to each commit. This is called **continuous integration**, or CI, and on GitHub it is done with **GitHub Actions**.

## What GitHub Actions does

GitHub Actions runs a list of steps on one of GitHub's computers whenever something happens in your repository, such as a push. The list of steps is called a **workflow**, and it lives in a file in your repository, so it is saved and shared like any other code. For testing, the steps are the same ones you would do on a new computer:

1. Get a copy of the repository's code.
2. Install Python.
3. Install pytest.
4. Run `pytest`.

If `pytest` reports any failure, the workflow fails, and GitHub marks the commit with a red cross. If every test passes, it gets a green tick.

## Writing the workflow

Workflow files go in a folder named `.github/workflows` in your repository. Both folder names matter, and note the dot at the start of `.github`. Create the file `.github/workflows/tests.yml` with these lines:

```yaml
name: Tests

on: [push, pull_request]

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

This file is written in **YAML**, a format for settings files. Like Python, it uses indentation to show what belongs to what, and getting the indentation wrong is the most common mistake. Here is what each part means.

- **`name: Tests`** is the workflow's name, shown on GitHub.
- **`on: [push, pull_request]`** says when to run it: on every push, and on every pull request, which you will use in the next lesson.
- **`jobs`** lists the jobs to run. This workflow has one, called `test`.
- **`runs-on: ubuntu-latest`** asks for a fresh computer running Ubuntu Linux. Each run starts from a completely new machine, so nothing from your Codespace is there except what is committed to the repository.
- **`steps`** is the list of steps, run in order. A step with `uses` runs a ready-made **action** that someone else wrote: `actions/checkout` copies your repository onto the machine, and `actions/setup-python` installs Python. A step with `run` runs a command, exactly as if you typed it in a terminal.

You do not need to memorize this. Most programmers copy a workflow like this one from a project they trust and adjust it.

## Seeing it run

Commit the file and push. Then open your repository on GitHub and click the **Actions** tab. You will see a run of the Tests workflow, with a yellow dot while it runs, which turns into a green tick or a red cross after a minute or so. The same mark appears next to the commit on your repository's main page and in its commit history.

Click a run, then the `test` job, to see the output of each step. Click the **Run the tests** step to see pytest's output, exactly as it would look in your own terminal.

## When it fails

Break a test on purpose (change an expected value) and push. The run fails, and GitHub sends you an email to say so. Open the run and the failed step, and read pytest's output the same way you would in your terminal: which test failed, on which line, and what the two sides of the comparison were.

There is one kind of failure you will not see locally: a test that passes in your Codespace but fails on GitHub. That nearly always means the test depends on something that is not committed, such as a data file you forgot to `git add`, or a module you installed by hand. Those are exactly the problems CI exists to catch, because the next person to clone your repository would hit them too.

To fix a failing run, fix the code in your Codespace, run `pytest` there, commit, and push. The workflow runs again on the new commit.

## Adding a style check (optional)

If you have been using ruff to check PEP 8 style, you can have the workflow check it too, by adding two steps at the end:

```yaml
      - name: Install ruff
        run: pip install ruff

      - name: Check style
        run: ruff check .
```

Now a push fails if the tests fail **or** ruff finds a problem. Whether to do this is a choice for each project. Many teams do, so that nobody ever needs to comment on style in a code review.

## Why this matters

Continuous integration turns "I think the tests pass" into "GitHub shows they pass, on a clean machine, for every commit." A green tick is something a teammate, an instructor, or a future employer can see at a glance. From here on, keep your workflow green: if a push turns it red, fixing it comes before anything else.

## Exercise: add CI to an earlier lab

Add the workflow above to your Week 6 repository, where `test_wordcount.py` already exists. Push, and check that the run is green. Then find the step in the run's output that shows the line `collected` followed by a number of tests. Does it match the number of test functions in your file?

:::solution Show what to look for
The **Run the tests** step shows pytest's usual output, starting with a few lines of version information and then a line like `collected 12 items`. The number should match your count of `test_` functions (a test with a loop over cases counts as one). If the run fails with `ModuleNotFoundError: No module named 'wordcount'`, check that `wordcount.py` was committed and pushed, not only `test_wordcount.py`. If it fails because `review.txt` is missing, a test is reading the file, so commit `review.txt` too.
:::

## Key terms

- **Continuous integration (CI)**: Automatically building and testing a project every time code is pushed.
- **GitHub Actions**: GitHub's tool for running workflows, such as tests, when something happens in a repository.
- **Workflow**: A YAML file in `.github/workflows` that lists when to run and what steps to run.
- **Action**: A ready-made step for a workflow, such as `actions/checkout`, used with `uses:`.
- **YAML**: A text format for settings files, which uses indentation to show structure.
