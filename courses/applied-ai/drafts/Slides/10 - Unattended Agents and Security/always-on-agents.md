---
marp: true
title: "Always-On Agents"
paginate: true
---

# Always-On Agents
COSC-300/500 Applied AI Essentials

---

## The Top of the Autonomy Ladder

1. Chat
2. Grounded in sources
3. Acting on your computer
4. Running on a schedule
5. **Working while you're away** ← this lesson

Each step gave the AI more room to act without you. This one gives it the most: it decides when to act, not just how.

---

## What Makes an Agent "Always-On"

- It has its **own cloud computer** with a browser, so it doesn't need your laptop to be on.
- It keeps working after you close the app, for days at a time.
- It acts across **your accounts**: email, calendar, shopping, messaging.
- It **checks in** with you when it needs an answer or an approval.

---

## Compared With What You've Used

| | Local agent | Scheduled task | Always-on agent |
|---|---|---|---|
| Runs | When you start it | On a timetable | Continuously |
| Where | Your computer, or the cloud with your folder | Vendor's cloud | Vendor's cloud |
| Decides when to act | No | No | **Yes** |

The last row is the new part. Everything before this acted only when you or a clock told it to.

---

## Triggers and Check-Ins

**Trigger**: what makes the agent act
- You (local agent) · the clock (scheduled task) · **events** (always-on)

**Check-in**: the agent contacts you
- to report, to ask, or to request approval

Check-ins arrive in a messaging app: easy to answer, easy to approve without reading.

---

## What They're Good For

- **Watching**: prices, job postings, news, and pages that change
- **Triage**: deciding what in a stream of messages needs your attention
- **Event-driven routines**: "when the grade posts, add it to my tracker"
- **Long-running errands** with waiting built in, such as following up if no one replies

The timing is set by the world, not by you.

---

## How Supervision Changes

| Stage | When you check the work |
|---|---|
| Chat | Every reply |
| Local agent | Plan, approvals, result |
| Scheduled task | After each run |
| Always-on | When it checks in, and when you choose to look |

You have to create the moments.

---

## The Landscape

- **Claude Duet**: included in Claude Pro and higher plans; not on the free plan
- **Meta Muse**: free tier; Muse app, WhatsApp, web
- **OpenAI dots**: in several paid ChatGPT plans, including Plus
- **OpenClaw**: open source, self-hosted

The demo and lab use Claude Duet, with Muse for comparison. The supervision questions are the same for all of them.

<!-- Verify current Duet plans, limits, and eligibility on Anthropic's help pages before class. -->
