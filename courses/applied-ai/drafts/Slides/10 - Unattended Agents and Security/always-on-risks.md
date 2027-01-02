---
marp: true
title: "Always-On Risks and When It Is Worth It"
paginate: true
---

# Always-On Risks and When It Is Worth It
COSC-300/500 Applied AI Essentials

---

## Risk 1: Prompt Injection, Everywhere

An always-on agent reads:

- your email
- the web
- messages from other people

Every one is untrusted input. Anthropic says Duet's safeguards "will occasionally miss something." Meta says the problem is **unresolved** for Muse.

And unlike a chat, nobody is watching when the injected instruction arrives.

---

## Risk 2: Vendor Data Access

- The agent holds credentials to your accounts, so it can sign in as you.
- The vendor may access your data to run and secure the service.
- Your interactions may be used for training, depending on the product and your settings.

Read the vendor's terms the way you'd read a permission screen: what can they see, and for how long?

---

## Risk 3: Mistakes While You're Not Watching

- There's no plan review before each action. It decides and acts on its own.
- Errors compound over days: one wrong assumption on Monday shapes everything through Friday.
- You find out late, or not at all.

**The dangerous combination, running 24/7.**

---

## Risk 4: You Stop Paying Attention

- Check-ins arrive among everything else on your phone.
- After a week, you approve without reading.
- After a month, you stop opening them.

A reliable agent gives you less reason to look, which is exactly when a mistake gets through.

---

## Monitoring

| Check | How often |
|---|---|
| Activity history | Daily, for a new task |
| The output | Each time |
| Approval requests | Each one, **before** answering |
| Connections | Weekly |
| Is it still needed? | Monthly |

Decide in advance what would make you shut it off.

---

## When Is It Worth It?

Compare with a **scheduled Cowork task** for the same job:

| Question | Always-on | Scheduled task |
|---|---|---|
| Needs to react to events? | ✓ | |
| Fixed routine? | | ✓ |
| Easy to audit? | | ✓ |
| Access needed | Broad | Narrow |

<!-- Show the scheduled Cowork task beside the Duet task. Compare results, ease of audit, and access. -->

---

## Five Questions

1. Does the timing depend on **events**, or would a schedule do?
2. What **access** does it need, and could it do the job with less?
3. What's the **worst** it could do with that access?
4. Would I **notice** if it did, and how soon?
5. What does it **save** me, compared with doing it myself?

---

## Weigh These

| Task | Verdict |
|---|---|
| "Tell me when this textbook drops below $40." | Reasonable |
| "Reply to routine emails for me." | Not yet |
| "Summarize three news sites every morning." | Scheduled task |
| "Draft replies and ask me before sending." | Possible, with care |

Act for you, or prepare work for you to approve?
