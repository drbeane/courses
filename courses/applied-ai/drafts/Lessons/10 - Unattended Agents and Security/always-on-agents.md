# Always-On Agents

**COSC-300/500 Applied AI Essentials** · 4D focus: Diligence

> **Instructor note: preparation.** The Duet facts were checked on Anthropic's help pages on 2027-01-02. Recheck plans, regions, and limits before class. Muse facts still come from news and third-party reports, including the payment card at signup. Anthropic's Duet pages that were read don't say how Duet data is used for training, so confirm that before telling students. Set up the demo account with a throwaway email account, one low-risk connection, and approvals on, and start a multi-day task a few days early so you can show its history. Students on a free Claude account can use Muse or pair with the demo account; say this without making anyone explain why. Timing: 15 min landscape, 20 min demo, 10 min settings, 30 min guided setup.

## What You Will Be Able to Do

- Describe how an always-on agent differs from a scheduled task and a local agent.
- Explain what a trigger and a check-in are.
- Name the kinds of task an always-on agent suits.
- Explain how your supervision changes when an agent runs continuously.

## The Top of the Autonomy Ladder

The chapters move from chat, to grounding in sources, to acting on your computer, to scheduled runs that you don't watch. An agent that keeps working while you're away is the top of that ladder.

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
| Where it runs | Your computer, or the cloud with access to your folder | The vendor's cloud | The vendor's cloud |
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

The products below were current in January 2027. They are listed with the one we use first.

- **Claude Duet**: Anthropic's always-on agent. It is included in the Claude Pro, Max, Ultra, and Team plans, and it is not available on the free plan. You reach it through the Duet app or at [claude.ai/duet](https://claude.ai/duet).
- **Meta Muse**: Meta's personal agent, launched in September 2026. You reach it through the Muse app, WhatsApp, or the web. It has a free tier.
- **OpenAI dots**: an always-on agent included in several paid ChatGPT plans, including Plus.
- **OpenClaw**: open-source software you run yourself, on a machine that stays on, with your own model access. Powerful and demanding; it carries real security risk if misconfigured.

In this chapter we use **Claude Duet**, because it comes with the Claude Pro plan used in the rest of the course and needs no separate signup. Muse is our comparison, and it is also the option for anyone on a free Claude account. The scheduled tasks from [Browser Agents and Scheduled Tasks](/lessons/browser-agents-and-scheduled-tasks/) are a second comparison point, since a schedule is often all that a job needs.

## Key Terms

- **Always-on agent**: an agent that runs continuously in the cloud, acts across your accounts, and checks in when needed.
- **Trigger**: the event that causes an agent to act.
- **Check-in**: a message from an agent reporting, asking a question, or requesting approval.

> **Instructor note.** Book links: none specific; draw on Prompt Injection and Untrusted Input and Guardrails and Tool Permissions. The always-on lessons use Claude Duet, with Muse for comparison (changed 2027-01-02).
