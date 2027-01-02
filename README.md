# Courses

Course sites for Dr. Robbie Beane's classes at Maryville University, built as one site.

Live site: https://drbeane.vercel.app/

| Course | Address | Folder |
|---|---|---|
| Applied AI Essentials (COSC 300/500) | `/applied-ai/` | `courses/applied-ai/` |
| Math for AI (MATH 309/509) | `/math-for-ai/` | `courses/math-for-ai/` |
| AI, Ethics, and Society (COSC 443) | `/ai-ethics/` | `courses/ai-ethics/` |
| Machine Learning (DSCI 408/508) | `/machine-learning/` | `courses/machine-learning/` |
| Introduction to Programming in Python | `/intro-python/` | `courses/intro-python/` |

## Layout

- `site.json`: the home page title and the list of courses, in the order shown.
- `engine/`: the build script and the styles and scripts every course shares.
- `courses/<course>/`
  - `drafts/`: the working drafts, which are the source of truth for course content.
  - `content/`: what the site publishes, cleaned of instructor and speaker notes.
    - `course.json`: weeks or chapters, topics, stages, demos, and the course's settings and page text.
    - `lessons/wNN-tN.md` and `slides/wNN-tN.md`: a topic appears as posted once its file exists. In a course with chapters, the files are named for each lesson's `id` instead.
    - `demos/<slug>.html`, `widgets/<name>.html`, `images/`, and `files/` for downloads such as datasets. These have no draft copy.
    - `resources.md`, and `assessments.md` where a course has one.
    - `changes.md` (optional): becomes a "What changed" page at `/changes/`. Its intro is `text.changes`.
  - `style.css` (optional): rules this course adds to the shared styles.
- `tools/sync.mjs`: copies a course's drafts into its `content/`.
- `tools/serve.mjs`: serves the built site locally.
- `tools/check-runs.mjs`: runs every example that has a Run button and checks its saved output.

## Common tasks

- Build: `npm install` once, then `node engine/build.mjs`. It prints one "Built N lessons and N decks" line per course.
- Preview: `node tools/serve.mjs`, then open http://localhost:4173.
- Publish from drafts: `node tools/sync.mjs <course> [week numbers]`, or lesson ids in place of week numbers for a course in chapters. Without them it copies every lesson and deck in the drafts, so check `git status` before committing.
- Edit `drafts/` first, then sync. A change made only in `content/` is undone by the next sync.

## Course settings in course.json

| Setting | Effect |
|---|---|
| `description`, `stagesNote` | Text on the course's home page. |
| `text` | Intro text for the Lessons, Slides, Resources and Assessments pages, and `labKicker`. |
| `colors` | Stage colors. Without it, the shared seven colors are used. |
| `optional` (on a topic) | Marks the lesson "Optional" in the lesson list and on its page. |
| `tag` (on a topic or a demo) | `"new"` or `"updated"` shows that label in the lesson or demo list, and on the lesson's page. |
| `homeLessonCounts` | The home page shows each week's number of lessons instead of its assignment name. |
| `topicLabel` | The word before a topic's number. The default is "Topic". |
| `lessonNumbers` | Numbers lessons `NN-LL` and links those numbers, and "A1" style assessment numbers, in text. |
| `math` | Turns `$...$` and `$$...$$` into typeset math. |
| `sentenceCase` | Uses sentence case for built-in labels such as "On this page". |
| `runFolder` | The folder shown in error messages from examples with a Run button. `{week}` is the lesson's week number. |
| `demoHelper` | Loads `engine/demo.js` on demo pages. |
| `chapters` | Used in place of `weeks` to organize a course in chapters. See below. |
| `draftLayout` | How the drafts folder is laid out: `weeks` (the default), `chapters` or `modules`. |

## Examples with a Run button

In a lesson, start the code block with ```` ```python run total.py ```` and follow it with a ```` ```text ```` block holding its output. The page shows a console-style box, and the Run button reveals the saved output. After adding or changing one, run `node tools/check-runs.mjs`, which needs Python.

If the code calls `input()`, the button runs real Python in the reader's browser, so the reader can type answers. The output block is then a sample run, used in print and if Python can't load. List its answers in order, as in ```` ```text typed="40|20" ````. The program runs again from the top after each answer, so don't use this for programs that use random numbers.

`engine/runs.mjs` has the details.

## Courses in chapters

Applied AI uses `chapters` instead of `weeks`. Each chapter has a `key`, a `title`, a `stage`, an optional `focus`, and its `lessons` in order.

- Chapters and lessons are numbered by their order, so moving one means moving its entry. `"unnumbered": true` leaves a chapter out of the numbering.
- Each lesson has an `id`, which is its file name and its address. Labs carry `"lab": true` and can sit anywhere in the list.
- `"was"` holds a lesson's old address, such as `w02-t1`, and the build adds a page there that redirects to the new one.
- Demos and projects list the chapters they go with in `chapters`, by key.

## Adding a course

Create `courses/<name>/content/course.json`, add `<name>` to `site.json`, and build.

## Deploying

Vercel builds the site on every push to `main` by running `node engine/build.mjs`. If any course fails to build, the whole build fails and the previous version stays live.
