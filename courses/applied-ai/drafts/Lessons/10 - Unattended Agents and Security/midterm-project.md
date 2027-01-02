# Lab and Assignment: Midterm Project: Agent Workflow

**COSC-300/500 Applied AI Essentials** · 4D focus: Diligence

## What You Will Be Able to Do

- Plan your midterm project.
- Write the risk section of your midterm report.

## The Midterm Project

The midterm project is an **agent workflow** for a real recurring task. It must use:

1. at least **one skill you wrote** (the one from [Write and Test a Skill](/lessons/write-and-test-a-skill/), or a new one);
2. at least **one connector or browser step**;
3. a **scheduled or handed-off run**.

You'll also write a 2-page design and risk report. Details are in the assignment below.

## Workshop: Plan and Get Feedback

Use the planning sheet to answer:

- What is the task, and who benefits?
- Which skill and which connector or browser step?
- What will the agent be allowed to touch, and why?
- How will you know if a run went badly?

Have someone else read your plan before you build.

> **Instructor note.** Steer students away from workflows that need write access to anything important. A digest, a tracker, or a report that's saved to a folder is ideal. Reject plans that involve real financial accounts, sending email to other people automatically, or anything involving other people's data.

## Midterm Lab

Build and test your workflow. Capture **two runs**, with their outputs and screenshots, and note anything unexpected.

> **Instructor note.** Check each workflow for the dangerous combination. If a student's has all three, help them remove one before they leave.

## The Risk Note: A Checklist

Your report must answer:

- What can the agent touch, and why does it need each permission?
- How would you **detect** a bad run?
- What is one **prompt-injection risk** in your workflow, and how is it mitigated?
- Is anything connected that doesn't need to be?

## Responsible Use

Connect only accounts you own. Keep secrets (passwords, keys) out of prompts and files. Default to least privilege.

## Midterm Project: An Agent Workflow

Build a working agent workflow for a real recurring task that uses (1) at least one skill you wrote, (2) at least one connector or browser step, and (3) a scheduled or handed-off run.

**What to produce:**
- The skills and instructions.
- Evidence of two runs: outputs and screenshots.
- A 2-page report covering the task, the design, what the agent is allowed to touch and why, how you would detect a bad run, and one prompt-injection risk with its mitigation.

**500 extension:** a threat model for the workflow (assets, entry points, mitigations) and one controlled test of a mitigation.

**Estimated time:** 6–8 hours.

## Suggested Next Steps

- Read [Always-On Agents](/lessons/always-on-agents/) and Anthropic's [Get started with Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet).
- Claude Academy: **Building effective human-agent teams** (beta).
- **Introduction to Claude Tag**.
- **AI Fluency: Framework and foundations**, lesson 12.
