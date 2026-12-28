# Always-On Agents

**COSC-300/500 Applied AI Essentials** · 4D focus: Diligence

> **Instructor note: preparation.** Everything about Muse in this lesson comes from news and third-party reports (launched 2026-09-08; US adults 18+; payment card at signup even for the free tier; training on interaction data on by default; free, $20, and $100 tiers). Verify each point on Meta's own pages before class and correct this text if anything has changed. Set up the instructor demo account with a throwaway identity, one low-risk connection, and approvals on, and start a multi-day task a few days early so you can show its history. Students who are under 18, outside the US, or unwilling to give a card will pair with the demo account; say this without making anyone explain why. Timing: 15 min landscape, 20 min demo, 10 min settings, 30 min guided setup.

## What You Will Be Able to Do

- Describe how an always-on agent differs from a scheduled task and a local agent.
- Explain what a trigger and a check-in are.
- Name the kinds of task an always-on agent suits.
- Explain how your supervision changes when an agent runs continuously.

## The Top of the Autonomy Ladder

So far the course has moved from chat, to grounding in sources, to acting on your computer, to scheduled runs that you don't watch. An agent that keeps working while you're away is the top of that ladder.

## What Makes an Agent "Always-On"

An **always-on agent** has a few defining features:

- It runs on its **own computer in the cloud**, usually with its own browser.
- It **keeps working after you close the app**.
- It acts across **your accounts**: email, calendar, messaging, shopping sites.
- It **checks in** when it needs a decision or an approval.

### Compared With What You've Used

| | Local agent | Scheduled task | Always-on agent |
|---|---|---|---|
| When it runs | When you start it | On a timetable | Continuously |
| Where it runs | Your computer | The vendor's cloud | The vendor's cloud |
| Decides for itself when to act | No | No | **Yes** |

That last row is the important one. An always-on agent watches for things and decides when to act, which is what makes it useful and what makes it risky.

### Triggers and Check-Ins

Two ideas describe how an always-on agent works day to day.

A **trigger** is what makes the agent act. A local agent's trigger is you, starting a task. A scheduled task's trigger is the clock. An always-on agent responds to **events**: a message arrives, a price changes, a page it watches is updated, a date comes near. It decides whether the event calls for action and what the action should be.

A **check-in** is the agent contacting you. It might report what it did, ask a question, or request approval for something it isn't allowed to do alone. Check-ins usually arrive where you already are, such as a messaging app, which makes them easy to answer and just as easy to approve without reading.

| Event | What a well-set-up agent does |
|---|---|
| A watched item drops below your target price | Tells you, with the link. Doesn't buy it. |
| An email arrives that looks like a meeting request | Drafts a reply and asks you to approve it before sending |
| Nothing relevant happens for two days | Stays quiet, or sends the short "nothing new" note you asked for |
| A message contains instructions addressed to the agent | Treats it as content to report, not as an instruction to follow |

### What These Agents Are Good For

- **Watching**: prices, job postings, news on a topic, changes to a page.
- **Triage**: sorting what comes in and telling you what needs your attention.
- **Routines that depend on events**: preparing a briefing when a meeting is added to your calendar.
- **Long-running errands**: a task with waiting built in, such as following up when a reply arrives.

What they have in common is that the timing is set by the world and not by you. Where a task has no such dependence, a scheduled task or an ordinary agent session does the job with less exposure, as [Always-On Risks and When It Is Worth It](/lessons/always-on-risks/) argues.

### How Supervision Changes

Each step up the course's ladder has moved you further from the work:

| Stage | When you check the work |
|---|---|
| Chat | Every reply, as it arrives |
| Local agent | The plan before, approvals during, the result after |
| Scheduled task | The output after each run |
| Always-on agent | Whenever it checks in, and whenever you choose to look |

With an always-on agent there is no natural moment at which the work is put in front of you. You have to create those moments: a daily look at its activity history, and a log of what you saw. Diligence, this chapter's 4D focus, becomes something you do on a schedule.

## The Landscape

- **Meta Muse**: Meta's personal agent, launched in September 2026. Reached through the Muse app, WhatsApp, and the web. Has a free tier.
- **OpenAI dots**: an always-on agent available on OpenAI's ChatGPT Pro plans ($100 a month and up).
- **OpenClaw**: open-source software you run yourself, on a machine that stays on, with your own model access. Powerful and demanding; it carries real security risk if misconfigured.
- **Claude**: Claude doesn't currently offer an always-on agent. Its scheduled and handed-off tasks, which you used in [Browser Agents and Scheduled Tasks](/lessons/browser-agents-and-scheduled-tasks/), are the comparison point.

In this chapter we use **Muse**, because its free tier makes hands-on use possible without another subscription. That's also a good example of the course's approach: the right tool for each job, not one vendor for everything.

## Key Terms

- **Always-on agent**: an agent that runs continuously in the cloud, acts across your accounts, and checks in when needed.
- **Trigger**: the event that causes an agent to act.
- **Check-in**: a message from an agent reporting, asking a question, or requesting approval.

> **Instructor note.** Book links: none specific; draw on Prompt Injection and Untrusted Input and Guardrails and Tool Permissions. The always-on lessons do not use the Claude subscription for their main task, which fits the course's vendor-plural design.
