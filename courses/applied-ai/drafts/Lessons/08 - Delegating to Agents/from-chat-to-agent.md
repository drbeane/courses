# From Chat to Agent

**COSC-300/500 Applied AI Essentials** · 4D focus: Delegation

> **Instructor note: preparation.** This is the start of the course's centerpiece. Build the demo folder: 8–12 documents about one subject with planted inconsistencies (different dates for the same event, conflicting figures, a document that contradicts a policy). Keep a clean copy so you can rerun the demo. Prepare a small practice folder for students without suitable material (a mix of downloads, notes, and PDFs to organize). Make sure every student has the Claude desktop app installed and signed in to Pro before class. Timing: 20 min chat to agent, 15 min demo, 10 min task briefs, 30 min guided practice.

## What You Will Be Able to Do

- Explain the difference between a chat and an agent: the model, its tools, and the harness that runs them.
- Follow an agent's work as a sequence of tool calls.
- Describe how your role changes when you delegate.

## From Chat to Agent

Until now you've worked in chat. You ask, the AI answers, and you copy the result out. Even with projects, file uploads, and code execution, you are the one moving material in and out and running each step.

From now on, you **delegate**. You point an agent at a folder on your computer and describe a job. It reads the files, makes a plan, carries out the work over many steps, checks its own work, and saves finished results where they belong. Your role becomes the role of a manager: define the job, approve the plan, decide what the agent may do without asking, and review the result.

| Chat | Agent |
|---|---|
| Answers one message at a time | Works through many steps |
| Sees what you paste or upload | Reads your folder directly |
| Returns text for you to copy | Saves finished files in place |
| You run every step | It plans, acts, and checks its own work |

## What Makes an Agent

An agent has three parts:

- **The model** does the thinking.
- **Tools** let it act: read a file, write a file, run code, search the web.
- **The harness** is the program that runs the model, carries out the tool calls, and enforces the rules about what's allowed.

The same model can be a chat assistant or an agent. What changes is the tools and the harness around it.

### The Tool-Use Loop

An agent works in a loop:

1. The model decides it needs a tool ("read `report.docx`").
2. The harness runs the tool.
3. The result goes back into the model's context.
4. The model decides what to do next, and the loop repeats until the job is done.

This loop is what lets an agent check its own work: it can read the file it just wrote, run the code it just changed, or compare its output against the brief. You'll see the loop from the inside in [Tool Use](/lessons/tool-use/).

### What the Loop Looks Like

Suppose you ask an agent to find conflicting dates in a folder of event documents. Its work might go like this:

| Step | What the model decides | Tool call | What comes back |
|---|---|---|---|
| 1 | "I need to see what's here." | List the folder | Nine file names |
| 2 | "Start with the schedule." | Read `schedule.docx` | The text: the gala is on May 14 |
| 3 | "Check the invitation against it." | Read `invitation.pdf` | The text: the gala is on May 15 |
| 4 | "That's a conflict. Keep reading." | Read the next file | … |
| 5 | "I've read all nine. Write the report." | Write `conflicts.md` | Confirmation that the file was saved |
| 6 | "Check that the report is complete." | Read `conflicts.md` | The report's text |

You didn't tell it which file to open first or that it should reread its report. The model chose each step from what it had learned so far. Most agent tools show you these steps as they happen, and reading them is the best way to understand what an agent did.

The loop also explains two things you'll notice. Agent tasks **take longer** than chat answers, because each step is a separate round trip to the model. And they **use more of your allowance**, because every file the agent reads goes into its context, and the context is sent again at each step, as you learned in [Tokens and the Context Window](/lessons/tokens-and-the-context-window/).

### Agents Make Mistakes Differently

Everything from [Why AI Output Is Wrong](/lessons/why-ai-output-is-wrong/) still applies: an agent can misread an instruction or draw a wrong conclusion. Two things are new. A mistake early in the loop carries forward, since the agent builds later steps on it. And mistakes now have effects, because the agent changes files instead of only writing text. That is why the rest of this chapter is about briefs, plans, approvals, and review.

## The Local Agent: Claude Cowork

A **local agent** works directly on the files and folders on your computer. In this course it's **Claude Cowork**. You choose a folder in the Claude desktop app, and Cowork can read, write, and organize files there and produce finished deliverables.

Three details about Cowork are worth knowing, as of January 2027:

- **Chat and Cowork are merging.** Anthropic is combining them into a single message box, in stages. If your app still shows separate **Chat** and **Cowork** options, choose Cowork for work on a folder. If it shows one box, give Claude access to the folder and describe the task.
- **The work runs in the cloud.** On a Pro plan, a new session runs on Anthropic's computers and fetches copies of the files it needs. It reaches your folder through the desktop app, so the app has to stay open while it works on your files.
- **You choose how often it asks.** The permission setting in the message box is either **Manual**, which asks before each action, or **Auto**, which keeps working without asking about each step. Auto is becoming the default, so check the setting before you start. [Autonomy Controls and Usage](/lessons/autonomy-controls-and-usage/) explains how to choose.

> **Instructor note: demo.** Point Cowork at the demo folder with this brief: "Reconcile these documents. Produce a report listing every conflict you find, which documents disagree, and which version seems correct and why. Save it as conflicts.md." Ask for a plan first and read it aloud. Edit one step of the plan, then approve. While it runs, narrate the tool calls. Afterward, check two of its reported conflicts against the documents. If it missed one you planted, even better: that's the review lesson.

## Your New Role

When you delegate, the work you do changes from producing to managing:

| Before the task | During | After |
|---|---|---|
| Decide whether to delegate | Read the plan | Review the result against your criteria |
| Write the brief | Give or refuse approvals | Check a sample of the work yourself |
| Choose the folder and make a backup | Interrupt if it goes wrong | Decide what to fix and what to accept |

These are the four Ds in order. **Delegation** is deciding and briefing. **Description** is the brief. **Discernment** is the review. **Diligence** is taking responsibility for what the agent did, since it worked on your files and under your name.

## Key Terms

- **Agent**: an AI that uses tools in a loop to complete multi-step tasks.
- **Harness**: the program that runs the model and its tools and enforces permissions.
- **Tool-use loop**: the cycle of the model requesting a tool, the harness running it, and the result returning to the model.

> **Instructor note: book links.** Understanding Harnesses; Agents and Tool Use; Using Agents for Knowledge Work. Copilot Chat (Basic) has no local agent, so this chapter depends on the course subscription.
