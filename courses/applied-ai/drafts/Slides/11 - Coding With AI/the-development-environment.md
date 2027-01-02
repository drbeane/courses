---
marp: true
title: "The Development Environment and Claude Code"
paginate: true
---

# The Development Environment and Claude Code
COSC-300/500 Applied AI Essentials

---

## The Tour

| Tool | What it does |
|---|---|
| **VS Code** | The editor: files, terminal, extensions |
| **Terminal** | Run commands |
| **Git** | Track every change; undo any of them |
| **GitHub** | Store and share the repository online |

Git is on your computer. GitHub is a website.

---

## Git in Four Moves

- **commit**: save a snapshot of the project, with a message saying what changed
- **diff**: see exactly which lines changed since the last snapshot
- **revert**: undo a change by going back to an earlier snapshot
- **push**: send your commits to GitHub, as a backup and to share

**Small commits are your safety net.** Each one is a point you can return to.

---

## Reading a Diff

```diff
 function total(expenses) {
-  return expenses.length;
+  return expenses.reduce((sum, e) => sum + e.amount, 0);
 }
```

Minus: removed. Plus: added.

One line, inside `total`. A count became a sum.

<!-- Students don't need to follow the code. Ask what they can tell without it. -->

---

## Questions to Ask of a Diff

- Is it the **size** I expected? A one-line fix shouldn't touch five files.
- Is it in the **places** I expected, given the feature I asked for?
- Was anything **deleted**, and did I ask for that?
- What should I ask about before I accept it?

When in doubt: "Explain this change in plain language." You don't need to read code to ask good questions about it.

---

## Small Commits

| | One big commit | One per working step |
|---|---|---|
| Something breaks | Which change? | The last one |
| Undo | Lose everything | Go back one |
| Review | Hundreds of lines | Readable |

Broken, and the fix isn't obvious? **Go back** and try again.

---

## Claude Code in VS Code

- Plan mode: `Shift+Tab` or `/plan`
- Permission modes: new sessions start in **auto**; switch to **Manual** to approve each action
- Instruction file: `CLAUDE.md` (or `AGENTS.md`)
- `/context`: what's filling the context window
- `/usage`: what you've used against your plan

<!-- Verify current shortcuts and command names in the installed version before class. -->

---

## An Instruction File for a Project

```markdown
# Budget tracker
## Technology
- Plain HTML, CSS, JavaScript. No frameworks.
## How to run
Open `index.html` in a browser.
## Rules
- One feature at a time, then stop.
- Don't add dependencies without asking.
- I'm not a programmer. Explain each change.
```

---

## `/context` Is a Lesson in Itself

Run it on a fresh session, before you type anything:

- The system prompt and tool descriptions use tokens **before you type**.
- Instruction files and connectors have a **standing cost** on every message.
- Compaction (`/compact`) summarizes the conversation to free space, and discards detail.

The context window, made visible.

---

## A Working Rhythm

1. **Describe** one feature
2. **Plan**: read and edit
3. **Build**
4. **Run** it yourself
5. **Read the diff**
6. **Commit**

Then the next feature. The rhythm feels slow at first, and it's much faster than untangling five features at once.

---

## Deploying Your App

**Deploying** means putting a copy of your app where other people can reach it.

1. Check that the app works on your computer.
2. Commit your changes and push them to GitHub.
3. Connect the repository to a hosting service, such as GitHub Pages or Vercel.
4. Visit the web address and test the app again.

Not every project needs to be deployed.

---

## Before You Deploy

- Treat the deployed page as public, even if you haven't shared its address.
- Never put API keys or passwords in code that a browser receives.
- GitHub Pages on a free account requires a public repository, so anyone can see its history.
- Replace real names, grades, and expenses with made-up examples.
- Data saved in a browser's local storage stays in that browser.
