# Lab and Assignment: Data-to-Deliverable Package

**COSC-300/500 Applied AI Essentials** · 4D focus: Description

## Provided Dataset

You can bring your own dataset or use the [Workshop Attendance dataset](/files/workshop-attendance.csv), a CSV file with 612 rows. It is synthetic: it was made up for this course and describes no real people or events, so you can upload it to any of the tools we use.

The file is an export from a program that ran workshops from January through June 2026. The coordinator is planning the next round and wants to know which format, online or in person, has better attendance. Each row describes one scheduled session. The export hasn't been cleaned.

| Column | What it holds |
|---|---|
| `session_id` | The permanent ID of the session |
| `session_date` | The scheduled date, as year-month-day |
| `format` | Online or in person |
| `session_type` | A lecture or a small-group studio |
| `status` | Whether the session was held or cancelled |
| `registered` | The number of people who registered for the session |
| `attended` | The number of registered people who came |
| `feedback_forms` | The number of feedback forms returned. A blank means the count wasn't recorded. |

Keep the original file unchanged, and work on a copy.

## Guided Practice

Using your dataset or the provided one:

1. Upload it and ask for a cleaning plan. Approve it or change it.
2. Run two analyses that answer questions you care about. If you use the provided dataset, make one of them the coordinator's question, and say exactly what you mean by "better attendance."
3. Start your **verification log**: which numbers you recomputed, and anything you found wrong.

This is the first half of the assignment.

> **Instructor note.** The answer key for the provided dataset is kept outside this public repo. Some students will have no instinct for what questions to ask of data. Suggest: what's the trend over time, how do groups compare, what's unusual. Encourage everyone to recompute at least one number before leaving.

## Lab: Finish the Package

Complete the deliverable from the analysis you did in the guided practice:

1. A **2-page report** with charts.
2. A **5-slide** summary deck.
3. **One generated image or diagram**, labeled as AI-generated.
4. A **verification log**: three numbers you recomputed independently, and one error you caught and fixed. If you found no errors, describe one likely error you tested for and how you ruled it out.

> **Instructor note.** The most common shortfall is a thin verification log. Ask to see it before students leave. If someone genuinely found no error, ask which likely error they tested for and how they ruled it out; "no errors" is acceptable only with that evidence.

## Assignment: Data-to-Deliverable Package

Take the provided dataset, or one you found yourself with at least 500 rows and some mess. Have AI clean and analyze it, then produce the report, deck, labeled image or diagram, and verification log described above.

**500 extension:** add a methods appendix explaining each analysis step the AI ran and one alternative analysis you considered and rejected.

**Estimated time:** 4 hours.

## Looking Ahead: The Big Shift

The [Delegating to Agents](/lessons/from-chat-to-agent/) chapter moves from chatting with AI to **delegating work** to an agent that acts on files on your computer. To get ready for it:

- Claude Academy: **Introduction to Claude Cowork**, lessons 1–5.
- **AI Fluency: Framework and foundations**, lessons 6–7.
- **Make a backup copy** of the practice folder you plan to use.

## Key Terms

- **Verification log**: a record of what you checked and what you found.
