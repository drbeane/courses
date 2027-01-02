# Week 1: Habit: saving your work with git

**Introduction to Programming in Python** · Getting started

Each week of this course pairs new Python with one habit that working programmers rely on. The first habit is the most basic: saving your work with **git**, so that every version of your code is recorded and backed up. This lesson explains what git does and shows you how to save and submit your work with three buttons in VS Code. Next week, you will learn the typed commands that those buttons run.

## Why save versions?

Everyone who has written a paper knows the folder that ends up looking like this: `essay.docx`, `essay_v2.docx`, `essay_final.docx`, `essay_final_REALLY.docx`. It is a messy attempt at something useful: keeping old versions in case you need to go back.

Programmers need this even more. A program that worked an hour ago can stop working after a few small changes, and it is not always obvious which change broke it. Being able to look at, compare, and return to earlier versions turns a disaster into a five-minute fix.

**Version control** software keeps this history for you, neatly. **Git** is by far the most widely used version control system, and nearly every software team in the world uses it. **GitHub** is a website that stores git projects online, so your history is backed up and you can share it with others.

## Repositories and commits

Git works with two main ideas.

- A **repository**, or repo for short, is a project folder whose history git is tracking. The `cosc-python-week1` repository you made in the first lesson is one.
- A **commit** is a saved snapshot of the files in the repository at one moment, along with a short message describing what changed. The history of a repository is a list of commits, each one building on the last.

A commit is not the same as saving a file. Your codespace saves your files to disk every few seconds, but git does not record a new version until you make a commit. Think of saving as writing in pencil, and committing as taking a photograph of the page.

Your repository also exists in two places. The copy in your codespace is the **local** copy, the one you work on. The copy on GitHub is the **remote** copy, which is your backup and what your instructor sees. Commits you make in your codespace reach GitHub only when you **push** them, which VS Code calls syncing.

## Saving your work in VS Code

VS Code has a panel for git, called **Source Control**. Its icon is on the left side of the window, and it looks like a branching line with three dots. When you have changes that are not yet committed, the icon shows a small number, which is the number of files that have changed.

Suppose you have just written `hello.py` and want to record it. The steps below make a commit and send it to GitHub.

:::steps Committing and pushing with the Source Control panel
1. Select the **Source Control** icon on the left. Under **Changes**, the panel lists every file that is new or has changed since your last commit. You should see `hello.py` there.
2. Move the pointer over `hello.py` and select the **+** button beside it. The file moves to a list named **Staged Changes**, which holds the changes your next commit will include. To include every changed file at once, select the **+** beside the **Changes** heading instead.
3. In the **Message** box at the top of the panel, type a short description of the change, such as `Add hello world program`.
4. Select **Commit**. The snapshot is now recorded in your codespace.
5. Select **Sync Changes**, the button that takes the place of **Commit**. This pushes your commit to GitHub. The first time, VS Code may ask you to confirm, and you can choose **OK**.
:::

Open your repository on GitHub and refresh the page. You will see `hello.py` there, with your commit message beside it.

That is the whole cycle: **stage, commit, sync**. When the Source Control panel lists no changes and shows no **Sync Changes** button, everything you have written is safely on GitHub.

> **Instructor note**: Week 1 uses only the Source Control panel. The typed commands (`git status`, `add`, `commit`, `push` and `log`) are taught in the Week 2 lesson "Habit: git in the terminal". A codespace is already signed in to GitHub and sets the student's git name and email, so nothing needs configuring. The button labels above have not been checked against the current version of VS Code in Codespaces.

## Writing good commit messages

A commit message is a note to anyone reading the history later, most often you. A few weeks from now, `fixed stuff` and `asdf` will tell you nothing. A good message says what the commit does, in a few words.

| Weak | Better |
|---|---|
| `update` | `Add tip calculator` |
| `fixed it` | `Convert inputs to float before multiplying` |
| `changes` | `Format prices with two decimal places` |

By convention, messages are written as commands, as if finishing the sentence "This commit will...": "Add tip calculator", not "Added tip calculator". It is a small thing, but you will see it in nearly every project on GitHub.

## How often to commit

Commit whenever you reach a point you might want to come back to: a program that runs, a bug that is fixed, an exercise that is finished. Small commits with clear messages are much more useful than one giant commit at the end of the week called `lab 1`.

Sync at least at the end of every working session. A codespace can be deleted, and your laptop can be lost, but a commit that has been pushed is safe on GitHub.

## Looking at your history

The history of your repository is on GitHub. Near the top of your repository's page, beside a small clock icon, GitHub shows the number of commits. Select it to see every commit, newest first, with its message and the time it was made. Select a commit to see exactly which lines it changed, with added lines in green and removed lines in red.

This page is also how you, and your instructor, can check that your work has arrived. If a commit is listed there, it has been pushed.

## Exercise: your first commits

1. Commit `hello.py` and sync, if you have not already.
2. Add a comment to the top of `hello.py`, or change the message it prints. Run it to check that it still works.
3. Open the Source Control panel. It should list `hello.py` under **Changes**. Select the file's name to see what changed, with the old version on the left and the new one on the right.
4. Commit the change with a clear message, and sync.
5. Find both of your commits in your repository's history on GitHub.

:::solution Show what you should see
After step 4, the Source Control panel lists no changes. On GitHub, your repository's commit history shows two commits of your own above the one that created the repository, each with the message you typed. Selecting the newer one shows the line you added or changed.
:::

## Key terms

- **Version control**: Software that records the history of a set of files, so earlier versions can be viewed and restored.
- **Git**: The most widely used version control system.
- **GitHub**: A website that stores git repositories online, for backup and sharing.
- **Repository**: A project folder whose history git tracks. Often shortened to repo.
- **Commit**: A saved snapshot of a repository at one moment, with a message describing the change.
- **Stage**: To choose a change to include in the next commit.
- **Push**: Sending commits from your codespace to the copy of the repository on GitHub. In VS Code, the **Sync Changes** button pushes.
- **Source Control panel**: The part of VS Code that shows your changed files and has the buttons for staging, committing, and syncing.
