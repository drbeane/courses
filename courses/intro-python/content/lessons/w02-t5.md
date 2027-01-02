# Week 2: Habit: git in the terminal

**Introduction to Programming in Python** · Control flow

Last week you saved your work with the buttons in VS Code's Source Control panel. Each of those buttons runs a git **command**, and this short lesson shows you the commands themselves. They are worth knowing for three reasons: they work the same way on every computer, they are what you will find in documentation and online answers, and they make it clear what each step does. From here on, use the buttons or the commands, whichever you prefer.

## The same steps, typed

You type git commands in the terminal, the same place you run your programs. Suppose you have just written a new file, `ticket.py`.

### 1. See what has changed: git status

```bash
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        ticket.py

nothing added to commit but untracked files present (use "git add" to track)
```

`git status` shows what the Source Control panel lists under **Changes**. It is always safe to run, and it is the command you will type most often. Here, git has noticed a new file that it is not yet tracking. Git's messages are wordy, but they usually tell you what to do next, and this one suggests `git add`.

### 2. Choose what to include: git add

```bash
git add ticket.py
```

This does what the **+** button does. It puts `ticket.py` in the **staging area**, the list of changes to include in the next commit. It prints nothing when it works. To stage every changed file at once, use `git add .`, where the dot means "everything in this folder".

### 3. Take the snapshot: git commit

```bash
git commit -m "Add ticket price program"
```

```text
[main 3f2a9c1] Add ticket price program
 1 file changed, 12 insertions(+)
 create mode 100644 ticket.py
```

This is the **Commit** button. The `-m` is followed by the commit message, in quotation marks. The string of letters and digits, `3f2a9c1` here, is the commit's ID. Yours will be different.

### 4. Back it up: git push

```bash
git push
```

This is the **Sync Changes** button. It sends your new commits to GitHub.

The table below lists each button from last week beside the command that does the same job.

| In the Source Control panel | In the terminal |
|---|---|
| The list under **Changes** | `git status` |
| The **+** button | `git add ticket.py` |
| The **Message** box and **Commit** | `git commit -m "your message"` |
| **Sync Changes** | `git push` |

## Looking at your history

`git log --oneline` lists your commits, newest first, one per line. It shows the same history you have been reading on GitHub.

```bash
git log --oneline
```

```text
8c41d07 Print the base price for each age
3f2a9c1 Add ticket price program
a1b2c3d Initial commit
```

If the list is longer than the terminal, press the space bar to see more and `q` to return to the prompt.

## Checking before you submit

Two commands make a quick check at the end of any piece of work. Run `git status`. If it reports `nothing to commit, working tree clean` and says your branch is up to date, everything you wrote is committed and pushed. Then run `git log --oneline` and read your messages. The labs from this week on ask you to run both before you submit.

## Exercise: one commit by hand

1. In your `cosc-python-week2` repository, change any file from this week's exercises, such as by adding a comment.
2. Run `git status`, and find the file listed as modified.
3. Stage the file, commit it with a clear message, and push, using the commands.
4. Run `git status` again, then `git log --oneline`. Open the Source Control panel and check that it also shows no changes.

:::solution Show the commands
```bash
git status
git add bill.py
git commit -m "Add a comment describing bill.py"
git push
git status
git log --oneline
```
The file name and message will be your own. After the push, `git status` ends with `nothing to commit, working tree clean`.
:::

## Key terms

- **Command**: An instruction typed in the terminal, such as `git status`.
- **Staging area**: The list of changes, chosen with `git add`, that the next commit will include.
- **git status**: The command that lists which files have changed since the last commit.
- **git log**: The command that lists a repository's commits.
