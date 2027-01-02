---
marp: true
title: "Lab and Assignment: Midterm Project: Agent Workflow"
paginate: true
---

# Midterm Project: Agent Workflow
COSC-300/500 Applied AI Essentials

---

## Midterm Project: An Agent Workflow

A real recurring task using:

1. At least **one skill you wrote**
2. At least **one connector or browser step**
3. A **scheduled or handed-off run**

Plus a 2-page design and risk report.

---

## Workshop: Plan and Get Feedback

- What's the task, and who benefits from automating it?
- Which skill and which connector will it use?
- What will the agent be allowed to touch, and what will it be kept away from?
- How will you know a run went badly?

Have someone else read your plan before you build.

---

## Midterm Lab

- Build your workflow, then test each piece on its own before running it end to end.
- Capture **two runs**: the outputs and screenshots of what the agent did.
- Note anything unexpected, including runs that went fine for the wrong reason.
- Check each run against your plan: did it touch only what you allowed?

---

## Risk-Note Checklist

- What can the agent touch, and why does the task need it?
- How would you **detect** a bad run?
- One **prompt-injection risk** and its mitigation
- What's connected that doesn't need to be?

---

## Responsible Use

- Connect only accounts **you own**. Never a classmate's, a shared login, or an employer's without permission.
- Keep secrets out of prompts and files: no passwords, API keys, or account numbers.
- Start from least privilege, and add access only when the task proves it needs it.

---

## Midterm Project: What to Produce

Produce: skills and instructions, evidence of two runs, 2-page report (task, design, permissions and why, detecting bad runs, one injection risk and mitigation)

- **500 extension:** threat model (assets, entry points, mitigations) and one controlled test of a mitigation
- About 6–8 hours

---

## Suggested Next Steps

- Read: **Always-On Agents** and Anthropic's Claude Duet help page
- Claude Academy: **Building effective human-agent teams** (beta)
- **Introduction to Claude Tag**
- **AI Fluency**, lesson 12
