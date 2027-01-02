# Plugins and Where Skills Work

**COSC-300/500 Applied AI Essentials** · 4D focus: Description

> **Instructor note: preparation.** Set up a shared folder or Canvas page for the class skill library. Have one example plugin to show (installed or from a marketplace) and be ready to open its contents. Timing: 10 min plugins, 10 min skills in chat vs agent, 45 min lab, 10 min share-out.

## What You Will Be Able to Do

- Explain what a plugin is and why organizations use them.
- Check a skill or plugin before you install it.
- Explain why skills and instruction files are limited in chat without a working folder.
- Choose where to run a skill.

## Plugins

A skill is one procedure in one folder. Real work usually needs several things together: a few related skills, a connection to the system where the data lives, and some settings. A **plugin** bundles several pieces into one package that can be installed and shared.

| A plugin can contain | What it adds |
|---|---|
| **Skills** | Procedures the agent can follow |
| **Connectors** | Links to outside systems, such as a calendar or a database (the subject of [Connectors](/lessons/connectors/)) |
| **Commands** | Shortcuts you can call by name |
| **Other components** | Settings and helpers, depending on the product |

Organizations use plugins to package "the way we do things here": a set of skills for the sales team's proposals, connected to the customer database, installed by everyone on the team at once. Three reasons this matters to an organization:

- **Consistency.** Everyone's agent follows the same procedure and uses the same template, so a proposal looks the same whoever prepared it.
- **Onboarding.** A new employee installs the plugin and their agent knows the team's procedures on the first day.
- **Updating.** When the procedure changes, the plugin is updated once and everyone gets the new version.

Plugins are shared through **marketplaces**, which are catalogs you can browse and install from. Vendors run public ones, and an organization can run a private one for its own staff.

### Read Before You Install

A skill is a set of instructions that an agent will follow with your files and your permissions. That makes installing one closer to installing software than to reading a document. A poorly written or malicious skill can tell an agent to delete files, send data to an outside address, or run a script you didn't expect. Before you install a skill or plugin:

- **Consider the source.** A plugin from the vendor or from your own organization deserves more trust than one from an unknown author.
- **Read the `SKILL.md`.** It's plain Markdown. Does it do what its description says, and only that?
- **Look at the supporting files**, especially scripts. If a skill includes code you can't read, ask a model to explain what the script does before you run it.
- **Check what it connects to.** A plugin with connectors reaches outside your computer.
- **Try it on a copy** first, with approvals on.

The same care applies in the other direction. Before you share a skill, check that it contains no personal details, passwords, or file paths that reveal more than you intend.

> **Instructor note: demo.** Open an example plugin and show its contents. The point is that a plugin is just organized skills and connections, not something mysterious.

## Skills in Chat vs Skills in an Agent

Skills also work in a regular Claude chat. But they're more limited there, because a chat has no working folder. Claude is combining chat and its agent, Cowork, into one message box, so the difference is no longer which mode you opened. It is whether you have given Claude a folder. In the table below, "in chat" means a conversation without one.

| In chat | In an agent working in a folder |
|---|---|
| Works on uploaded **copies** of your files | Works on the **real files** |
| Standing instructions are typed into a settings field | An instruction file **lives with the work** |
| Can't run your project's tests or local tools | Can run scripts, tests, and local tools |
| You download the results | Results are saved in place |

So "skills work in chat" is true, and "skills work best in an agent with a folder" is also true. The accurate summary is that skills are **limited** in chat, not absent.

### Where to Run a Skill

Take the weekly-status skill from the last lesson. In an agent pointed at your notes folder, it reads the week's notes itself and saves the update to `status/`. In a chat, you would upload the notes, the skill would produce the update, and you would download it and file it yourself. The procedure is the same. The fetching and the filing fall to you.

| The task | Better place |
|---|---|
| Turns one pasted or uploaded item into another, such as notes into flashcards | Chat is fine |
| Reads or writes many files | An agent with the folder |
| Needs to follow the folder's conventions | An agent, where the instruction file is read |
| Runs a script or a test | An agent |
| You're on your phone, and your computer is off | Chat, because the agent can't reach the folder |

When you write a skill, decide where it will run and write for that place. A skill that says "read every file in `notes/`" has nothing to read in a chat.

## Key Terms

- **Plugin**: a package bundling skills, connectors, and other components for sharing.
- **Marketplace**: a catalog from which plugins and skills can be installed.
- **Working folder**: the folder an agent has been given to read and change.

> **Instructor note.** Save a copy of the class skill library; it feeds the midterm.
