# Week 7: Habit: peer code review

**Introduction to Programming in Python** · Building larger programs

On almost every software team, no code reaches the main branch until someone other than its author has read it. This is called **code review**, and it is one of the most effective ways known to catch bugs: a second reader spots the case you never thought of, the variable name that confused them, the test that is missing. It is also how programmers learn from each other. This week you will review a classmate's code, and they will review yours, using **pull requests** on GitHub.

## Branches

So far every commit has gone straight onto your repository's `main` branch. A **branch** is a separate line of commits, where you can work on a change without touching `main` until it is ready. To start a branch and switch to it:

```text
git switch -c add-input-checks
```

Choose a name that says what the change is. Now commit as usual. Your commits go on the new branch, and `main` stays as it was. The first time you push a new branch, tell git where to send it:

```text
git push -u origin add-input-checks
```

After that, a plain `git push` works. VS Code shows the current branch in the bottom-left corner of the window, and you can click it to switch branches.

## Pull requests

A **pull request** (PR) is a request to merge one branch into another, usually into `main`, together with a page on GitHub for discussing it. After you push a branch, GitHub shows a yellow banner on your repository's page with a **Compare & pull request** button. Click it, then:

1. Check that the PR merges **into** `main` **from** your branch.
2. Give it a title that says what it does, like "Handle bad lines in the data file".
3. In the description, say what you changed and why, and anything you would like the reviewer to look at closely.
4. Under **Reviewers**, choose your review partner, then click **Create pull request**.

If your repository has the workflow from the last lesson, the tests run on the pull request, and their result appears at the bottom of the page. A reviewer can see at once that the tests pass.

## Reviewing a pull request

When someone asks you to review, open their PR and click the **Files changed** tab. It shows every change: added lines in green, removed lines in red. To comment on a line, hover over it and click the blue **+** that appears. When you have read everything, click **Review changes**, write a summary, and choose one of:

- **Comment**: feedback without a decision.
- **Approve**: the change is ready to merge.
- **Request changes**: something should be fixed before it is merged.

## What to look for

Work through this checklist, roughly in order of importance.

1. **Does it work?** Do the tests pass? Run the program yourself, if you can, and try an input the author might not have: an empty file, a negative number, a blank line.
2. **Is it tested?** Is there a test for each function, including the boundaries and the bad-input cases? Is there a case the tests miss?
3. **Can you understand it?** Do the names say what things are? Does each function have a docstring that matches what it does? If you had to read a line three times, say so. That is useful information, not a criticism of you.
4. **Is it simple?** Is there repeated code that could be a function? A long function that could be split? A magic number that should be a constant?
5. **Style**, last. If a tool like ruff checks style automatically, leave style to it.

You do not have to find something wrong. "I read this carefully and it looks good" is a perfectly valid review, as long as it is true.

## Giving feedback

Review the code, not the person. Compare these comments on the same line:

| Less helpful | More helpful |
|---|---|
| "This is wrong." | "If the file has a blank line, I think `float(line)` raises a `ValueError` here. Should this be inside the `try`?" |
| "Bad name." | "I wasn't sure what `x2` holds. Would `total_rainfall` work?" |
| "Why didn't you use a function?" | "These three lines appear twice. Could they be a function, so a fix only needs making once?" |

Be specific, point to the line, explain why, and suggest a fix when you can. Asking a question is often better than making a claim, because you might be missing something. And say what is good, too: "Nice test for the tie case, I hadn't thought of that" tells the author what to keep doing.

## Receiving feedback

When your PR gets comments, read each one and either change the code or reply explaining why not. Both are fine. Push your changes to the same branch, and they appear in the PR automatically. Reply to each comment to say what you did, and click **Resolve conversation** once it is handled. Remember that the reviewer is helping you: every bug they find in review is one that did not reach your users, or your grade.

## Merging

Once the PR is approved and the tests pass, the author clicks **Merge pull request**, then **Delete branch**, since the branch's work is now on `main`. Back in your Codespace, switch to `main` and bring in the merged changes:

```text
git switch main
git pull
```

## Exercise: review a small change

Read this pull request's change to `scores.py` from Week 5, as if a classmate had asked you to review it. Write at least two review comments, following the advice above.

```python
def drop_lowest(s):
    s.remove(min(s))
    return s
```

:::solution Show sample comments
- "If `s` is empty, I think `min(s)` raises a `ValueError`. The lab says a list with fewer than two scores should come back unchanged. Could you add a check, and a test for an empty list and a one-item list?"
- "`s.remove` changes the list the caller passed in, so after `drop_lowest(scores)`, `scores` itself has lost a score. Could you work on a copy (`s[:]`) and return that? A test that checks the original list afterward would catch this."
- "Small one: could the parameter be called `scores`? And the function needs a docstring."

The first two are about correctness, so they come first. The last is minor, and worded as a suggestion.
:::

## Key terms

- **Code review**: Having someone other than the author read code before it is merged, to find problems and share knowledge.
- **Branch**: A separate line of commits, used to work on a change without affecting the main branch.
- **Pull request (PR)**: A request on GitHub to merge one branch into another, with a page for reviewing and discussing the change.
- **Merge**: To combine the commits from one branch into another.
- **Reviewer**: The person who reads and comments on a pull request.
