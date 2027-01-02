---
marp: true
title: "Setting Up an Always-On Agent Safely"
paginate: true
---

# Setting Up an Always-On Agent Safely
COSC-300/500 Applied AI Essentials

---

## Demo: Claude Duet, Set Up Safely

- Any **real accounts** you connected to Claude earlier, disconnected first
- A **throwaway email account**, created just for this, with nothing in it you'd miss
- **One** connection, the one the task needs
- **Approvals on** for anything that sends, posts, or buys
- A task that runs over several days, so you see how it behaves unwatched

<!-- Show the demo account: one connection, the permission screen, approvals on, and one check-in asking for approval. -->

---

## Why Each Rule

| Rule | Protects against |
|---|---|
| Throwaway account | Your real data entering its reach |
| One connection | Extra untrusted content, extra places to err |
| Approvals on | Actions that can't be taken back |
| Low-stakes task | Costly mistakes while you learn |

The prompt injection defenses, applied before the agent starts.

---

## Keep a Permission Record

| Requested | Granted? | Why |
|---|---|---|
| Read the throwaway inbox | Yes | The task needs it |
| Send email | No | A check-in message will do |
| Contacts | No | Not needed |
| Purchases | No | It tracks a price, nothing more |

Record the refusals too.

---

## A Brief for a Multi-Day Task

- **Goal**: what to do, and how often
- **Scope**: which sites or sources, and nothing else
- **Check-ins**: when to report, and what to say when there's nothing new
- **Limits**: never send, post, or buy
- **End**: stop after five days

Give it an end date. A task with no end keeps its access until you remember to take it away.

---

## Settings Walk-Through

- **Training**: check the model-improvement setting, and decide before you start.
- **Permissions**: check which connections can only read and which can send.
- **Purchase approvals**: make sure nothing can be bought without your yes.
- **Vendor access**: read what the vendor can access to operate the service.
- **Usage**: Duet's background work counts toward your weekly limit.

---

## Shutting It Down

1. Stop the task
2. Disconnect each connection
3. **Revoke access in the connected service's own settings**
4. Delete stored data
5. Close the throwaway account

Know how to stop it before you start it. Disconnecting in the agent's app doesn't always remove the access it was granted on the other service.

---

## Who Can Use It

- **Claude Duet**: Claude Pro, Max, Ultra, and Team plans, at no extra cost
- It isn't on the free plan, or available to accounts billed in the UK, Switzerland, or the EEA

On a free account? Use **Meta Muse**, or watch a **demo account** run a task, and do the same planning, logging, and assessment.
