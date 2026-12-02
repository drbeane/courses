# Week 1: Programs, Python, and your workspace

**Introduction to Programming in Python** · Getting started

This lesson explains what a program is, sets up the workspace you will use all term, and walks you through writing and running your first Python program. By the end, you will have a file named `hello.py` that runs and says hello. That may not sound like much, but every program you write in this course will be made the same way.

## What is a program?

A **program** is a list of instructions that a computer carries out, one after another. Computers are very fast and very obedient, but they are not clever. They do exactly what the instructions say, even when the instructions are not what you meant. Much of learning to program is learning to say precisely what you mean.

Programs are written in a **programming language**, which has a small vocabulary and strict rules of grammar, called its **syntax**. A sentence like "add these up and show me the total" means nothing to a computer, but the line below does.

```python
print(12 + 30 + 7)
```

```text
49
```

## Why Python?

This course uses **Python**, one of the most widely used programming languages in the world. Python is a good first language for three reasons.

- **It is readable.** Python code looks a lot like plain English, with little punctuation to get in the way.
- **It is used everywhere.** Python runs websites, analyzes data, automates office work, controls lab equipment, and trains machine learning models. What you learn here carries straight into later courses and jobs.
- **It is free.** Python, and nearly every tool built around it, costs nothing to install or use.

The Python we use is version 3. You may see old examples online written for Python 2, which ended in 2020. If an example uses `print "hello"` without parentheses, it was written for Python 2 and will not run.

## Your workspace: GitHub Codespaces

Programmers write code in an **editor**, run it from a **terminal**, and keep it in a **repository** that tracks every change. Setting all of this up on your own computer can take an afternoon, and it works a little differently on every machine. So in this course, you will work in **GitHub Codespaces**, which gives you a complete programming setup that runs in your web browser.

A **codespace** is a computer in the cloud that GitHub sets up for you. It comes with Python and git already installed, and you work in it through **Visual Studio Code** (VS Code), the most popular code editor in use today. Everything you learn here works the same way in VS Code on your own computer, if you later want to set that up.

Codespaces is free for students within a monthly allowance of hours, which is far more than this course needs. A codespace that sits idle stops on its own after a while, and your files are kept.

:::steps Creating your first codespace
1. Create a free account at [github.com](https://github.com/), if you do not already have one. Use a username you would be happy for an employer to see.
2. Open the link to the Week 1 starter repository on Canvas, and choose **Use this template > Create a new repository**. Name it `cosc-python-week1`, leave it public or private as your instructor asks, and choose **Create repository**.
3. On your new repository's page, choose **Code > Codespaces > Create codespace on main**.
4. Wait a minute while the codespace starts. When it is ready, you will see VS Code in your browser.
5. The next time you want to work, open the repository on GitHub and choose **Code > Codespaces**, then the codespace you already made. You do not need to create a new one each time.
:::

> **Instructor note**: The starter repository needs a `.devcontainer/devcontainer.json` that installs the Python extension, so students are not prompted to install it. The Canvas link and the repository name above are placeholders.

## A tour of VS Code

VS Code has three areas you will use every day.

- The **Explorer**, on the left, lists the files in your repository. Select a file to open it.
- The **editor**, in the middle, is where you read and write code. Each open file gets its own tab.
- The **terminal**, along the bottom, is where you type commands for the computer to run. If you do not see it, choose **Terminal > New Terminal** from the menu (the three-line icon at the top left).

The terminal shows a **prompt**, usually ending in `$`, and waits for you to type a command and press Enter. The terminal may look old-fashioned, but it is the most direct way to tell a computer what to do, and programmers use it constantly.

## Your first program

In the Explorer, create a new file named `hello.py`. The `.py` at the end tells the computer, and you, that the file holds Python code. Type the line below into it.

```python
print("Hello, world!")
```

Your codespace saves your files automatically after a moment. Now run the program by typing this command in the terminal and pressing Enter.

```bash
python hello.py
```

```text
Hello, world!
```

Congratulations: you are now a programmer. Writing "Hello, world!" has been the traditional first program for about fifty years, so you are in good company.

Let's look at what happened. `print()` is a **function**, a named piece of code that does a job. The job of `print()` is to show whatever is inside its parentheses. The text inside the quotation marks is a **string**, Python's name for a piece of text. The quotation marks are not part of the text. They only show Python where the text starts and ends.

## How Python runs a program

Python runs a program one line at a time, from the top of the file to the bottom. Change `hello.py` to the three lines below and run it again.

```python
print("Hello, world!")
print("My name is Ada.")
print("I am learning Python.")
```

```text
Hello, world!
My name is Ada.
I am learning Python.
```

Each `print()` starts a new line of output, in the same order as the lines of code.

A line that starts with `#` is a **comment**. Python ignores comments completely. They are notes for the people who read the code, which very often means you, a few weeks from now.

```python
# hello.py: my first Python program
print("Hello, world!")  # A comment can also follow code on the same line.
```

## When something goes wrong

Sooner or later, usually sooner, you will type something Python cannot understand. Try removing the closing parenthesis from your first line, so it reads `print("Hello, world!"`, and run the program.

```text
  File "/workspaces/cosc-python-week1/hello.py", line 1
    print("Hello, world!"
         ^
SyntaxError: '(' was never closed
```

This is an **error message**. It is not a sign that you have broken anything. It is Python telling you, as clearly as it can, what it did not understand and where. Read the last line first: it names the kind of error and describes the problem. The lines above it point to the file and line number. In Week 2, you will learn to read longer error messages, called tracebacks, in detail.

Every programmer, at every level, sees error messages all day long. The skill that matters is reading them calmly. Put the parenthesis back and run the program again to make sure it works.

## Exercise: introduce yourself

Change `hello.py` so that it prints three lines: a greeting, your name, and one thing you hope to be able to do with programming. Add a comment at the top that says what the file is. Run it to check the output.

:::solution Show a sample solution
```python
# hello.py: my first Python program
print("Hello, world!")
print("My name is Ada Lovelace.")
print("I want to write a program that tracks my running times.")
```
:::

## Optional: a style checker

Python has an official style guide, called **PEP 8**, that describes how Python code is usually laid out: spacing, line length, how to name things, and so on. Code that follows it is easier for other people to read. You will pick up the main points as you go, and you do not need to study the guide now.

If you would like a tool to check your style for you, you can install **ruff**, a free style checker, by running the command below in your codespace's terminal.

```bash
pip install ruff
```

After that, `ruff check hello.py` lists anything in the file that breaks the usual rules, and `ruff format hello.py` tidies the file's layout for you. Ruff is optional in this course. Nothing you submit is graded on whether it passes.

## Key terms

- **Program**: A list of instructions that a computer carries out in order.
- **Syntax**: The rules of grammar of a programming language. Code that breaks them produces a syntax error.
- **Codespace**: A ready-to-use programming setup that GitHub runs in the cloud and that you use through a web browser.
- **Terminal**: A window where you type commands for the computer to run, such as `python hello.py`.
- **Function**: A named piece of code that does a job, such as `print()`, which shows output.
- **String**: A piece of text in a program, written between quotation marks.
- **Comment**: A note in code that starts with `#` and that Python ignores.
- **Error message**: Python's description of a problem it found while reading or running a program.
