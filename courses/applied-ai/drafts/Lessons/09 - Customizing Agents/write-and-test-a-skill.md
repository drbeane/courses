# Lab and Assignment: Write and Test a Skill

**COSC-300/500 Applied AI Essentials** · 4D focus: Description

## What You Will Be Able to Do

- Write a first skill and run it on a real input.
- Write, test, and revise a skill for a recurring task.

## Guided Practice: Instructions for Your Working Folder

Write standing instructions for the folder you used in the Folder-Scale Delegation Task:

- what's in the folder and how it's organized;
- naming conventions and formats;
- what the agent must never do.

Add them as project instructions in Claude (or as an instruction file, if your setup reads one). Then run a small task in the folder and watch whether the agent follows them.

> **Instructor note.** Ask students to include one deliberately checkable rule (for example, "always add a line at the end of any file you create saying 'Edited by agent'") so they can tell whether the instructions were actually read.

## Lab: Write and Test a Skill

### Pick a Task You Do Repeatedly

Some ideas: formatting a lab report to your department's standard, turning lecture notes into flashcards, triaging a messy downloads folder, writing a weekly status update, preparing a meeting agenda from a template. The best choices are tasks you genuinely repeat, so the skill will be useful after the assignment.

### Write It

1. **Description**: what it does and when to use it.
2. **Steps**: what to do, in order.
3. **Output**: what format, and where to save it.
4. **Rules**: what it must never do.
5. **Supporting files** if the task needs them: a template, an example of good output.

### Test It

Run it on **three different inputs**. For each run, check:

- Did it trigger when it should have (and only then)?
- Did it follow every step?
- Is the output right?
- What broke?

Then **revise** the skill and run it again. Keep a short change log: what you changed and why.

> **Instructor note.** The most common failure is a vague description, so the skill doesn't trigger. The second is steps that assume knowledge the agent doesn't have ("format it properly"). When a student's skill misbehaves, ask them to read it as if they'd never seen the task before.

## Share-Out and the Class Skill Library

If you're working with a class, add your skill to a shared library and describe one thing that surprised you while testing it. The library is a resource for the [Midterm Project](/lessons/midterm-project/), which asks you to build a workflow using at least one skill.

## Responsible Use

Skills are instructions that an agent will follow, which makes them a lot like code. Before you install someone else's skill, read it. A skill can tell an agent to do things you didn't intend, including sending data somewhere or deleting files. Check skills before you share them, too.

## Assignment: Write and Test a Skill

Write a skill for a task you do repeatedly.

**What to produce:**
- The skill files.
- Three test inputs and the outputs from each run.
- A short change log covering at least one revision.

**500 extension:** have a classmate use your skill without any help from you. Report what broke and revise the skill based on that test.

**Estimated time:** 3–4 hours.

## Suggested Next Steps

- Claude Academy: **Introduction to Model Context Protocol** (the concept lessons).
- **Introduction to Claude Cowork**, lessons 9–11.
- If you plan to do the [Midterm Project](/lessons/midterm-project/), think about a real recurring task worth automating.
