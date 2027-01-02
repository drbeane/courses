# COSC-300 / COSC-500 Applied AI Essentials: course outline (draft)

_Drafted 2026-10-21 by Claude for review; sessions corrected to 75 minutes and resources added the same day. Built from the draft course outlines and module detail in Claude Access/Drafts, the Evidence master list, the course promo, the provost talking points, and the Claude Academy catalog (academy.claude.com/courses). 🔴 marks anything that needs a decision. Reorganized from 15 weeks into 13 chapters on 2026-12-28._

> **Status, 2027-01-02.** The site is now a resource for the course, not the course itself, and no longer carries grading, due dates or a schedule. The weights and required-badge wording in this file are out of date. The current weights are in the syllabus.

## Course description
This course introduces students to the practical use of modern AI tools in professional settings. The course emphasizes AI literacy, responsible use, prompt design, workflow integration, output evaluation, and human-AI collaboration. Students learn to use modern tools and platforms to support research, writing, analysis, coding, communication, and task automation. They also examine limitations, risks, ethics, privacy, bias, and organizational considerations involved in deploying AI in real-world environments.

No prerequisites. Open to all majors. COSC-300 (undergraduate) and COSC-500 (graduate) are cross-listed: same topics, different expectations for student work.

## Learning outcomes
By the end of the course, students will be able to:
1. Explain how large language models work well enough to predict where they succeed and fail.
2. Choose an appropriate AI tool, surface, and model for a task, and justify the choice on quality, cost, and risk.
3. Write prompts, instructions, and task briefs that reliably produce useful results.
4. Evaluate AI output for accuracy, sourcing, and fitness for purpose, and document that evaluation.
5. Delegate multi-step work to an AI agent, supervise it (plans, permissions, review), and recover when it goes wrong.
6. Customize and extend agents with instruction files, skills, and connectors.
7. Work with an AI coding assistant in a real development environment, using tests and version control as safeguards.
8. Describe how AI applications are built (APIs, tool use, retrieval, evaluation) and build a small one with AI assistance.
9. Analyze the privacy, security, bias, and organizational implications of an AI deployment and propose safeguards.

## Organizing framework
Two ideas give the course its shape.

**Chapters in five parts.** The first three parts are ordered by autonomy: talking to an AI (chat), grounding it in sources and files, and letting it act, first on a computer and then unattended. The fourth part turns to building software and AI applications, and the fifth to AI in organizations. Supervision skills grow with the autonomy granted.

**The 4D framework from Anthropic's AI Fluency course** (the [AI Fluency Framework](https://aifluencyframework.org/) by Rick Dakan and Joseph Feller) runs through every chapter: *Delegation* (what to hand to AI), *Description* (how to communicate the task), *Discernment* (evaluating what comes back), and *Diligence* (responsibility for the result). Each chapter names the D it emphasizes. Two threads run through every chapter rather than being held to the end: **output evaluation** and **responsible use**.

## Format
- Two 75-minute sessions a week (TTh 8:00–9:15), 2.5 contact hours a week.
- Content is organized in chapters, which are not tied to weeks or class meetings. A chapter has three to seven lessons, and most have at least one lab and assignment page. 🔴 The schedule that maps chapters, due dates, and project milestones to weeks is still to be written.
- Typical pattern: concepts and demonstrations with guided practice first, then a lab on the assignment, a share-out, and discussion.
- Every student has the required premium subscription (Claude Pro preferred). Other tools are used where they are the right fit (Copilot Chat, Gemini Notebook, GitHub Copilot Student, an image generator; Meta Muse only as a comparison).

## Chapters at a glance

| Chapter | Topic | Part | Surfaces | Capabilities | 4D emphasis | Labs and assignments |
|---|---|---|---|---|---|---|
| 1 | AI Models | 1. Chat With an AI | Chat assistant | Model selection and effort levels, Privacy settings | Delegation | Three-Vendor Comparison |
| 2 | Getting Started With AI Tools | 1. Chat With an AI | Map of all eight surfaces | Choosing a surface, Deciding what to delegate | Delegation | None |
| 3 | Prompting | 1. Chat With an AI | Chat assistant | Voice and dictation | Description | Prompt Revision Log |
| 4 | Evaluating AI Output | 1. Chat With an AI | Chat assistant | Model selection and effort levels | Discernment | Fact-Check and Failure Report |
| 5 | Context and Memory | 1. Chat With an AI | Chat assistant | Markdown and handoffs, Usage limits, Memory and custom instructions, Projects and project memory | Description | None |
| 6 | Research and Writing | 2. Work With Sources and Files | Chat assistant | Research agent, Grounded notebook | Discernment | Research Brief With Citation Audit |
| 7 | Documents, Data, and Media | 2. Work With Sources and Files | Chat assistant, Embedded copilot | Generative media, Data analysis with code execution, File and document creation, Multimodal input | Description | Data-to-Deliverable Package |
| 8 | Delegating to Agents | 3. Work With Agents | Local agent | Plan mode and autonomy controls, Usage and context commands | Delegation | Folder-Scale Delegation Task |
| 9 | Customizing Agents | 3. Work With Agents | Local agent | Instruction files and skills, MCP connectors | Description and Diligence | Write and Test a Skill |
| 10 | Unattended Agents and Security | 3. Work With Agents | Cloud and background agents, Browser and computer-use agents, Always-on agent (Claude Duet) | Plan mode and autonomy controls, MCP connectors | Diligence | Midterm Project: Agent Workflow; Always-On Agent Field Test |
| 11 | Coding With AI | 4. Build Software | Coding assistant, Local agent | Plan mode and autonomy controls, Instruction files and skills, Usage and context commands | Delegation and Discernment | First App From a Spec; Spec-Driven Build With Tests |
| 12 | Building AI Applications | 4. Build Software | API and agent platforms | Model selection and effort levels, MCP connectors | Description and Discernment | First API Program With Tool Use; Mini RAG App or MCP Server With an Eval |
| 13 | AI in Organizations | 5. AI in the Workplace | Embedded copilot, all | review | Diligence | None |

## Lessons by chapter

The order here matches `content/course.json`, which is what the site uses. Within a chapter, a lab can fall between lessons.

| Chapter | Lessons | Labs and assignments |
|---|---|---|
| Course Information | About This Course | None |
| 1 AI Models | Introduction to AI; Large Language Models; Companies, Models, and Products; Reasoning and Choosing a Model; Privacy Settings | Three-Vendor Comparison |
| 2 Getting Started With AI Tools | AI Surfaces; The 4D Framework | None |
| 3 Prompting | Writing Strong Prompts; Testing and Revising Prompts; Voice Mode and Dictation | Prompt Revision Log |
| 4 Evaluating AI Output | Why AI Output Is Wrong; Verification Habits; Effort, Models, and the Description–Discernment Loop | Fact-Check and Failure Report |
| 5 Context and Memory | Tokens and the Context Window; Markdown and Handoffs; Managing Usage Limits; Memory and Custom Instructions; Projects | None |
| 6 Research and Writing | AI as a Writing Partner; Research Agents; Grounded Notebooks and How Tools Find Sources | Research Brief With Citation Audit |
| 7 Documents, Data, and Media | Structured Files; Data Analysis With Code Execution; Creating Files, Multimodal Input, and Generative Media; AI Inside an Application | Data-to-Deliverable Package |
| 8 Delegating to Agents | From Chat to Agent; The Task Brief; Autonomy Controls and Usage | Folder-Scale Delegation Task |
| 9 Customizing Agents | Standing Instructions; Skills; Plugins and Where Skills Work; Connectors | Write and Test a Skill |
| 10 Unattended Agents and Security | Browser Agents and Scheduled Tasks; Prompt Injection and Defenses; Always-On Agents; Setting Up an Always-On Agent Safely; Always-On Risks and When It Is Worth It | Midterm Project: Agent Workflow; Always-On Agent Field Test |
| 11 Coding With AI | From Chat Window to Coding Assistant; The Development Environment and Claude Code; Comparing Coding Assistants; Specifications and Tests; Reviewing AI-Written Code; Debugging, Changing Code, and Sub-Agents | First App From a Spec; Spec-Driven Build With Tests |
| 12 Building AI Applications | From Chat to API; A First API Program and What It Costs; Tool Use; Workflows and Agents; Retrieval-Augmented Generation; Evaluation; MCP From the Inside | First API Program With Tool Use; Mini RAG App or MCP Server With an Eval |
| 13 AI in Organizations | Choosing Tools for an Organization; Data Governance and Local Models; Bias, Reliability, and Accountability; Workforce Effects and AI-Use Policy | None |
| Final Project | The Final Project; Final Project Presentations | Final Project Draft and Peer Review; Final Project Submission |
| Closing Lesson | Course Synthesis | None |

## Assessment (suggested)

| Component | Weight | Notes |
|---|---|---|
| Assignments (12) | 40% | All twelve count |
| Midterm project (Unattended Agents and Security) | 15% | An agent workflow built on skills and a connector |
| Final project | 25% | Proposal, checkpoint, draft, final; dates to be set in the schedule |
| AI use journal and reflections | 10% | Short weekly entry: what was delegated, which course tools or skills were used, what was checked, and what the results were |
| Claude Academy courses | 10% | Completion certificates or badges for the assigned courses (see the Resource Map) |

**COSC-500 expectations.** Graduate students complete a "500 extension" on most assignments (listed on each assignment page): typically a larger scope, a written critical analysis drawing on published sources, or a short teaching demo for the class. The graduate final project includes an evaluation with measured results and a short literature-grounded discussion.

## Final project
Students design, prototype, and evaluate an AI-supported workflow for a real or realistic task in their own field: tool and surface choice with justification, a working prototype (agent workflow, skill set, app, or always-on setup), an evaluation plan with results, and a risk and governance section. Milestones: proposal, checkpoint, draft and peer review, presentation and final report. In the 15-week plan these fell in weeks 10, 12, 14, and 15.

## Coverage check
Every item on the Evidence master list is placed.
- Surfaces (chapter numbers): Chat assistant (1–7), Embedded copilot (7, 13), Local agent (8–9), Cloud and background agents (10), Browser and computer-use agents (10), Always-on agent (10), Coding assistant (11), API and agent platforms (12).
- Capabilities: Plan mode and autonomy controls (8, 10, 11), Instruction files and skills (9, 11), Projects and project memory (5), Research agent (6), Model selection and effort levels (1, 4, 12), MCP connectors (9, 12), Grounded notebook (6), Usage and context commands (8, 11), Voice (3), Generative media (7), Data analysis with code execution (7), File and document creation (7), Multimodal input (7), Memory and custom instructions (5).

## Changes from the 8-module draft
This list describes the 15-week plan of October 2026, so its numbers are weeks.

- Spread over 15 weeks: agent work now gets three weeks (6–8), coding gets two (9–10).
- Output evaluation gets its own week (3) in addition to the thread.
- **AI engineering added as two hands-on weeks (11–12).** These replace the single API demo in the old Module 8. Students build with AI assistance, so no prior coding is required, but the focus is understanding how AI products are put together.
- **Always-on assistants moved near the end (13), using Claude Duet** (changed from Meta Muse 2027-01-02), after agent security and connectors are understood.
- AI in organizations (old Module 8) is week 14; the final project takes week 15.

## Open decisions 🔴
1. **API access for Building AI Applications (on hold).** Claude Pro does not include API usage. Likely approach: a combination of the department's Bedrock account and local open models. Details to be settled later.
2. **Duet access.** Included in Claude Pro, but not in the free plan. Plan an instructor demo for students on free accounts who cannot or will not use Muse, and require a throwaway setup with no sensitive accounts connected.
3. **Building AI Applications for non-programmers.** Students can complete the chapter by directing Claude Code, but it may feel steep for some majors. The second assignment already offers an analysis track for students who prefer not to build.
4. **Claude Academy as graded work.** Confirm students can earn completion badges on free Academy accounts and how they submit them.
5. **Spring calendar.** Chapters, due dates, and milestones still need to be mapped to weeks, allowing for spring break and the final exam slot; final project presentations could move to the exam period.

## Files in this folder
- `00 - Course Outline.md` (this file)
- `01 - Assignments Overview.md`: all assignments in one place
- `02 - Claude Academy Resource Map.md`: Academy courses mapped to chapters
- `03 - Supplementary Resources.md`: outside videos, courses, articles, and standards mapped to chapters and outcomes
- `Archive - Week outlines/`: the original outline for each of the 15 weeks, with goals, class timing, and instructor notes. Useful when mapping chapters to weeks
