# Week 1: Habit: saving your work with git

**Introduction to Programming in Python** · Getting started

Each week of this course pairs new Python with one habit that working programmers rely on. The first habit is the most basic: saving your work with **git**, so that every version of your code is recorded and backed up. This lesson explains what git does and teaches the four commands you will use at the end of every working session.

## Why save versions?

Everyone who has written a paper knows the folder that ends up looking like this: `essay.docx`, `essay_v2.docx`, `essay_final.docx`, `essay_final_REALLY.docx`. It is a messy attempt at something useful: keeping old versions in case you need to go back.

Programmers need this even more. A program that worked an hour ago can stop working after a few small changes, and it is not always obvious which change broke it. Being able to look at, compare, and return to earlier versions turns a disaster into a five-minute fix.

**Version control** software keeps this history for you, neatly. **Git** is by far the most widely used version control system, and nearly every software team in the world uses it. **GitHub** is a website that stores git projects online, so your history is backed up and you can share it with others.

## Repositories and commits

Git works with two main ideas.

- A **repository**, or repo for short, is a project folder whose history git is tracking. The `cosc-python-week1` repository you made in the first lesson is one.
- A **commit** is a saved snapshot of the files in the repository at one moment, along with a short message describing what changed. The history of a repository is a list of commits, each one building on the last.

A commit is not the same as saving a file. Your codespace saves your files to disk every few seconds, but git does not record a new version until you make a commit. Think of saving as writing in pencil, and committing as taking a photograph of the page.

Your repository also exists in two places. The copy in your codespace is the **local** copy, the one you work on. The copy on GitHub is the **remote** copy, which is your backup and what your instructor sees. Commits you make locally reach GitHub only when you **push** them.

## The everyday workflow

You can do everything in this lesson with four commands, typed in the terminal. Suppose you have just written `hello.py` and want to record it.

### 1. See what has changed: git status

```bash
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        hello.py

nothing added to commit but untracked files present (use "git add" to track)
```

`git status` is always safe to run, and it is the command you will type most often. Here, git has noticed a new file that it is not yet tracking. Git's messages are wordy, but they usually tell you what to do next; this one suggests `git add`.

### 2. Choose what to include: git add

```bash
git add hello.py
```

This puts `hello.py` in the **staging area**, a list of changes to include in the next commit. It prints nothing when it works. To stage every changed file at once, use `git add .`, where the dot means "everything in this folder".

### 3. Take the snapshot: git commit

```bash
git commit -m "Add hello world program"
```

```text
[main 3f2a9c1] Add hello world program
 1 file changed, 1 insertion(+)
 create mode 100644 hello.py
```

The `-m` is followed by the commit message, in quotation marks. The string of letters and digits, `3f2a9c1` here, is the commit's ID. Yours will be different.

### 4. Back it up: git push

```bash
git push
```

This sends your new commits to GitHub. Open your repository on GitHub and refresh the page, and you will see `hello.py` there, with your commit message beside it.

That is the whole cycle: **status, add, commit, push**. Run `git status` once more and git reports that there is nothing left to commit.

> **Instructor note**: A codespace is already signed in to GitHub and sets the student's git name and email, so no `git config` step is needed. Students who later use git on their own computer will need it.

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

Push at least at the end of every working session. A codespace can be deleted, and your laptop can be lost; a pushed commit is safe on GitHub.

## Looking at your history

`git log --oneline` lists your commits, newest first, one per line.

```bash
git log --oneline
```

```text
8c41d07 Add tip calculator
3f2a9c1 Add hello world program
a1b2c3d Initial commit
```

The history of your repository is also on GitHub. Select the commit count near the top of your repository's page to see every commit, and select a commit to see exactly which lines it changed.

## The Source Control panel

VS Code can do the same steps with buttons. The **Source Control** icon on the left side of the window opens a panel that lists your changed files. You can stage a file with its **+** button, type a message in the box at the top, choose **Commit**, and then choose **Sync Changes** to push.

Use whichever you like. This course shows the terminal commands, because they work the same way everywhere, they are what you will find in documentation and online answers, and they make it clear what each step does.

## Exercise: your first commits

1. Commit `hello.py` and push it, if you have not already.
2. Add a comment to the top of `hello.py`, or change the message it prints. Run it to check that it still works.
3. Run `git status`. Git should list `hello.py` as modified.
4. Commit the change with a clear message, and push.
5. Run `git log --oneline` and check that both of your commits are listed. Then find them on GitHub.

:::solution Show the commands
```bash
git status
git add hello.py
git commit -m "Add a comment describing hello.py"
git push
git log --oneline
```
:::

## Key terms

- **Version control**: Software that records the history of a set of files, so earlier versions can be viewed and restored.
- **Git**: The most widely used version control system.
- **GitHub**: A website that stores git repositories online, for backup and sharing.
- **Repository**: A project folder whose history git tracks. Often shortened to repo.
- **Commit**: A saved snapshot of a repository at one moment, with a message describing the change.
- **Staging area**: The list of changes, chosen with `git add`, that the next commit will include.
- **Push**: Sending local commits to a remote copy of the repository, such as the one on GitHub.
