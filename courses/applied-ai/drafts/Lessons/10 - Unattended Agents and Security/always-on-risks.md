# Always-On Risks and When It Is Worth It

**COSC-300/500 Applied AI Essentials** · 4D focus: Diligence

> **Instructor note: preparation.** Set up a scheduled Cowork task that does the same job as your Duet demo task, so you can compare them live. Timing: 20 min risks, 10 min when it's worth it, 35 min lab, 10 min monitoring plan.

## What You Will Be Able to Do

- Weigh the privacy and security trade-offs of an always-on agent.
- Monitor an always-on agent and recognize a run that is going wrong.
- Decide when an always-on agent is worth it compared with a scheduled task.

## Three Risks

### Prompt Injection, Everywhere

An always-on agent reads your email, browses the web, and receives messages from other people. Every one of those is **untrusted input**, and any of them could contain instructions (see [Prompt Injection and Defenses](/lessons/prompt-injection-and-defenses/)). The vendors say so themselves. Anthropic wrote during Duet's preview that its safeguards "will occasionally miss something," and Meta acknowledges that prompt injection is unresolved for Muse. The agent is exposed to untrusted content continuously, not just when you ask it to do something.

### Vendor Access to Your Data

The agent holds credentials to your accounts. The vendor may access data to operate and secure the service, and, depending on the product and your settings, may train on your interactions. When you connect an account, you're extending your trust to the vendor as well as to the agent.

### Mistakes While You're Not Watching

There's no plan review before each action. An error early in a multi-day task can compound for days. You may find out late, or not at all.

Recall the **dangerous combination** from [Prompt Injection and Defenses](/lessons/prompt-injection-and-defenses/): private data, untrusted content, and the ability to send data out. An always-on agent connected to your email has all three, running around the clock. That's why the field test setup uses a throwaway account.

### A Fourth: You Stop Paying Attention

The first three risks concern the agent and the vendor. The fourth is yours. Check-ins arrive in a messaging app, among everything else. After a week of harmless ones you approve them without reading, and after a month you stop opening the daily message. This is the approval fatigue from [Autonomy Controls and Usage](/lessons/autonomy-controls-and-usage/) over a longer period, and an agent that works well makes it worse, because a reliable agent gives you less reason to look.

## Monitoring

Since nothing puts the agent's work in front of you, set up the looking yourself:

| Check | How often | What you're looking for |
|---|---|---|
| The activity history | Daily during a new task | Actions you didn't expect. Sites or accounts outside the brief. |
| The output | Each time it arrives | Is it right? Spot-check one item against its source. |
| Approval requests | Each one, before answering | Does this request follow from the task I gave? |
| The connections list | Weekly | Anything connected that the task no longer needs |
| Whether it's still needed | Monthly | Am I still reading what it produces? |

Decide in advance what would make you shut it off, and write it down. In the lab you'll record this as part of your monitoring plan. Reasonable conditions: an action outside the brief, an approval request the task doesn't explain, output that contains unexplained instructions or links, or three days in which you didn't read what it sent.

## When Is an Always-On Agent Worth It?

For many jobs, a scheduled task does the same work with less risk.

| Question | Always-on agent | Scheduled task |
|---|---|---|
| Does it need to react to events as they happen? | ✓ | |
| Is it a fixed routine? | | ✓ |
| Is it easy to audit afterward? | | ✓ |
| How much access does it need? | Broad | Narrow |

An always-on agent earns its risk when the job really requires reacting to things as they happen: a reply that arrives, a price that drops, a message that needs routing. If the job is "every morning, summarize these sources," a scheduled task is simpler and safer.

### Weighing a Specific Case

For any task you're thinking of handing to an always-on agent, work through five questions:

1. **Does the timing depend on events?** If a fixed schedule would do, use a scheduled task.
2. **What access does it need?** List each account, and whether read access is enough.
3. **What is the worst thing it could do with that access?** Consider a mistake, and consider an injected instruction.
4. **Would I notice?** How, and how soon?
5. **What does it save me?** Minutes a day, or a task I'd otherwise forget?

| Task | Verdict | Reasoning |
|---|---|---|
| "Tell me when this textbook drops below $40." | Reasonable | Event-driven. Needs no private data and no ability to buy. The worst case is a missed or false alert. |
| "Reply to routine emails for me." | Not yet | Needs read and send access to real mail. That is the dangerous combination, and a wrong reply goes out under your name before you see it. |
| "Summarize three news sites every morning." | Use a scheduled task | The routine is fixed. An always-on agent adds exposure and no benefit. |
| "Draft replies to routine emails and ask me before sending." | Possible, with care | Approval breaks the chain at the send step. It still reads private mail, so the vendor's data terms matter. |

The second and fourth rows are the same job with one change, and that change is the difference between an agent that can act for you and one that can prepare work for you to approve. For most personal uses today, the second kind gives most of the benefit at a fraction of the risk.

These judgments will shift. Defenses against prompt injection are improving, and what is unwise this year may be routine in a few years. The five questions will still be the right ones to ask.

> **Instructor note: demo.** Show the scheduled Cowork task alongside the Duet task. Compare the results, how easy each is to audit, and what access each needed.

## Key Terms

- **Compounding error**: a mistake that later steps build on, so that it grows over time.
- **Audit**: reviewing a record of what an agent did.
- **Monitoring plan**: what you'll check, how often, and what would make you shut the agent off.
