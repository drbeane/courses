# COSC-300/500 Applied AI Essentials: lesson texts

Full lesson text, with one folder per chapter. Lessons and labs are named for their page address, such as `writing-strong-prompts.md`. Lessons are not tied to a week or a class meeting: cover as many in a day as fit. Each file matches the slide deck of the same name in `../Slides/`, and both are built from `../Draft Outline/`.

The order and titles of chapters and lessons are set in `content/course.json`, and the site numbers them from that order. To move a lesson, move its entry there; its address stays the same. The numbered folders here are only for browsing, so rename them to match when convenient.

In lesson text, refer to another lesson by its title with a link, such as `[Writing Strong Prompts](/lessons/writing-strong-prompts/)`, and to a chapter by its name. Avoid chapter and week numbers, which go out of date when something moves.

## How each lesson is organized
- A header line with the lesson's 4D focus.
- "What you will be able to do."
- The topic's subtopics as sections, in the order they are taught, written as prose students can read.
- Key terms, for the terms that topic introduces. The site's glossary is built from these.

A lab and assignment file holds the guided practice, lab, share-out, and responsible-use note, then the assignment in full, followed by "What to Do Next."

## Collapsible callouts
Some material is useful to have but breaks up the reading, such as click-by-click steps. Put it in a callout, which the site shows folded until the reader opens it:

```
:::steps
1. Open your account menu.
2. Select **Settings**.
:::
```

- `:::steps` is titled "Step-by-step instructions". To give one callout its own title, write it after the type, as in `:::steps On a phone`.
- A callout can hold paragraphs, lists, and tables. It cannot hold another callout.
- New types are added in `build.mjs`, in the `CALLOUTS` list, each with its default title.
- On GitHub and in a plain Markdown preview, the `:::` lines show as text and the content is not folded.

## Instructor notes
Every instructor note is a blockquote that begins with **"Instructor note"**:

> **Instructor note: preparation.** ...

Preparation notes (materials, demos to set up, timing) sit at the top of the first topic they apply to. They were written for a two-meeting week, so their timings cover several topics. Other notes sit beside the section they refer to. Everything outside these blockquotes is written for students.

To make a student version, delete every blockquote that starts with `> **Instructor note`. The other blockquotes are example prompts that belong in the student text.

## Before each class
Notes flag claims about products, plans, prices, and eligibility that change quickly. Recheck them the week you teach. The always-on lessons (Claude Duet, with Muse for comparison) should be checked against Anthropic's Duet help pages. The Building AI Applications chapter depends on the API access decision, which is still open.
