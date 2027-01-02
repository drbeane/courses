# Course Synthesis

**COSC-300/500 Applied AI Essentials** · 4D focus: All four

## What You Will Be Able to Do

- Connect the course's surfaces and skills into one picture.
- Trace how each of the four skills develops across the chapters.
- Approach an AI tool you've never seen with a set of questions.
- Plan how you'll keep up as the tools change.

## AI Surfaces, Revisited

In [AI Surfaces](/lessons/ai-surfaces/) you saw a map of AI surfaces. The chapters cover each of them.

| Surface | Where it's covered |
|---|---|
| Chat assistant | From AI Models through Documents, Data, and Media |
| Embedded copilot | Documents, Data, and Media; AI in Organizations |
| Local agent | Delegating to Agents; Customizing Agents |
| Cloud and scheduled agents | Unattended Agents and Security |
| Browser agent | Unattended Agents and Security |
| Always-on agent | Unattended Agents and Security |
| Coding assistant | Coding With AI |
| API and agent platforms | Building AI Applications |

The chapters take these up in a deliberate order, which the home page shows as five parts:

| Part | What changed |
|---|---|
| Chat With an AI | You ask, and it answers from training and from what is in the chat |
| Work With Sources and Files | It works from material you supply |
| Work With Agents | It takes actions, first with you watching and then on its own |
| Build Software | It writes and runs code while you specify and review, and then you see the request, the tools, and the loop from the inside |
| AI in the Workplace | You choose and govern tools for an organization |

Through the first three parts the tool was given more: more of your material, more ability to act, more time without you. And at each step you took on more of the work of supervising it. That exchange, autonomy on one side and oversight on the other, is the thread of the whole course.

### One Mechanism Underneath

The surfaces look different and rest on the same few ideas:

- A **model** that predicts text ([Large Language Models](/lessons/large-language-models/)).
- A **context window** holding everything it can see ([Tokens and the Context Window](/lessons/tokens-and-the-context-window/)).
- **Tools** it can ask for, and a **harness** that runs them ([From Chat to Agent](/lessons/from-chat-to-agent/) and [Tool Use](/lessons/tool-use/)).
- **Instructions** that persist: system prompts, custom instructions, instruction files, skills ([Memory and Custom Instructions](/lessons/memory-and-custom-instructions/), [Standing Instructions](/lessons/standing-instructions/), and [Skills](/lessons/skills/)).
- **Retrieval** that brings in material when it's too large to fit ([Grounded Notebooks and How Tools Find Sources](/lessons/grounded-notebooks/) and [Retrieval-Augmented Generation](/lessons/retrieval-augmented-generation/)).

A chat app, a coding assistant, and an always-on agent are different arrangements of those five. When you meet a new product, working out which of them it uses, and how, tells you most of what you need to know about what it can do and where it will fail.

## The 4D Framework, Revisited

- **Delegation.** You learned what to hand off, and what not to: from choosing a task for a chatbot to deciding what an always-on agent may do unattended.
- **Description.** Your descriptions grew from prompts to task briefs, instruction files, skills, specifications, and tool definitions. Each is a more durable way of saying what you want.
- **Discernment.** Your checking grew from fact-checks to citation audits, code review, and evaluation sets.
- **Diligence.** Your responsibility grew from privacy settings to permissions, prompt injection, and organizational policy.

| Skill | Early chapters | Middle chapters | Later chapters |
|---|---|---|---|
| **Delegation** | Is this a job for a chatbot? | What may an agent do in my folder without asking? | What should run unattended, and what must a person decide? |
| **Description** | A prompt with a goal and an audience | A task brief with acceptance criteria. An instruction file. A skill. | A specification with tests. A tool definition. A policy. |
| **Discernment** | Checking a claim against a source | Auditing citations. Recomputing numbers. Reviewing a plan. | Reading a diff. Running a test suite. Building an evaluation set. |
| **Diligence** | Privacy settings. Disclosing AI use. | Least privilege. Approvals. Backups. | Prompt injection. Accountability. Governance. |

Read down a column and you have a snapshot of what you could do at that point. Read across a row and you see the same skill applied to a more capable tool. None of the early forms was replaced. You still write prompts and still check claims against sources.

### Habits That Ran Through the Course

- **One fluent answer proves nothing.** Test on several inputs.
- **Check where the risk is.** Match the checking to what a mistake would cost.
- **Plan before acting, and read the plan**.
- **Work in small steps you can undo**: copies, commits, one feature at a time.
- **Grant the least access the task needs**.
- **You are responsible for what goes out under your name**.

## What Has Changed in the Tools Recently?

AI products change often, so some details on this site may be out of date by the time you read them. Before you rely on one, check the vendor's documentation for the current models, features, limits, and prices.

> **Instructor note.** Walk through your prepared list. Ask students what they noticed changing. The point: much of what was specific about the tools at the start of the term is already different.

## How to Keep Up

The tools will keep changing faster than any course can. What lasts is a way of approaching them:

- Watch **surfaces and capabilities**, not product names. A new product is usually a new combination of things you already understand.
- Keep a **test set** for the work you care about, and run it on any new tool before you trust it.
- Read vendors' own changelogs and documentation, not only headlines.
- Keep the habits: **brief, review, verify, limit access.**

### Questions for a Tool You've Never Seen

Some time after this course, you'll be handed an AI tool that didn't exist when you took it. These questions will get you most of the way:

1. **What kind of surface is it?** A chat, an embedded copilot, an agent, something that runs alone?
2. **What can it see?** Only what I type, or my files, my accounts, the web?
3. **What can it do?** Answer, or act? Can its actions be undone?
4. **What stays in its context from one use to the next?** Memory, instructions, connections?
5. **Where does my data go**, and under what terms?
6. **How will I know when it's wrong?** What can I check, and how quickly?
7. **What does it cost**, and what happens when I reach a limit?

Then try it on your own test set before you rely on it.

### Sources Worth Following

- **The vendors' own documentation and release notes.** These are dull and accurate.
- **Model cards and system cards**, which you first looked up in [Reasoning and Choosing a Model](/lessons/reasoning-and-choosing-a-model/), for what a new model is and isn't good at.
- **People who test tools and show their method**, in preference to people who announce results.
- **Your own records.** If you keep an [AI use journal](/lessons/about-this-course/#keeping-an-ai-use-journal), it gives you a dated account of what worked for you.

Be skeptical of announcements, in both directions. Claims that a new release changes everything and claims that none of this works are both common, and both usually lack a test set.

## What Stays Yours

A good question to finish with is what you'll never delegate, and why. It's worth a considered answer.

The tools will keep getting more capable, and the list of tasks they can do will keep growing. What they can do is one question. What you want them to do is a different one, and it stays open however capable they become. Some work you'll keep because a mistake would be too costly. Some you'll keep because your name is on it. And some you'll keep because doing it yourself is how you learn, or because you'd simply rather do it.

Deciding that, task by task, is Delegation. It was the first skill in this course, and it's the one you'll use most.

## Key Terms

- **Surface**: the environment where you interact with an AI, such as a chat app, an embedded copilot, or an agent.
- **Autonomy**: how much a tool does without asking.
- **Oversight**: the checking a person does of a tool's work.
