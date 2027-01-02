---
marp: true
title: "AI Surfaces"
paginate: true
---

# AI Surfaces
COSC-300/500 Applied AI Essentials

---

## Same Model, Different Surfaces

A **surface** is the environment where you interact with an AI. It largely determines what the AI can see and change.

- The same model can sit behind a chat window, a writing app, a browser, or a program you write.
- In a chat, it sees only what you type or upload, and it changes nothing outside the conversation.
- As a local agent, it can read your folders, edit files, and run programs on your computer.

The surface often matters more than the model, because it decides what can go wrong.

---

## Surfaces in This Course

| Surface | Example | Where it's covered |
|---|---|---|
| Chat assistant | Claude, ChatGPT, Gemini, Copilot Chat | The early chapters |
| Embedded copilot | Copilot in Outlook, Gemini in Gmail | Documents, Data, and Media |
| Local agent | Claude Cowork, ChatGPT Work | Delegating to Agents |
| Browser agent | Claude in Chrome, Comet | Unattended Agents and Security |
| Cloud / background agent | Scheduled tasks, Codex cloud tasks | Unattended Agents and Security |
| Always-on agent | Claude Duet, Meta Muse, OpenAI dots | Unattended Agents and Security |
| Coding assistant | Claude Code, Codex, Grok Build, Antigravity | Coding With AI |
| API and agent platforms | The Claude, OpenAI, and Gemini APIs | Building AI Applications |

This course focuses primarily on chat assistants, local agents, always-on agents, coding assistants, and the API.

<!-- 2-minute live demo of each surface that's available today. Keep it brisk. -->

---

{{widget surface-screens}}

---

{{widget one-request}}

---

## Surface vs Interface

- **Interface**: what you look at and operate, such as a message box, buttons, or a microphone
- **Surface**: the interface *plus* what the AI can see and change behind it

Similar interface, different surfaces: a quick question and a task on a folder both start with a box you type into, but only one can change your files.

Different interfaces, same surface: typing and talking in the same chat app reach the same assistant with the same access.

When you decide how closely to supervise, look at the surface, not the interface.

<!-- Ask: which tells you more about how closely to supervise? The surface. -->
