# Notes

Log of site edits. Add an entry whenever you change the site. The courses came from three
repos, `drbeane/cosc-300`, `drbeane/math-309` and `drbeane/cosc-443`, which were deleted after the
merge on 15 November 2026. Their history was not carried over, so this log starts at the merge.

## 2027-01-02: Intro Python, trial of Run buttons in Lesson 01-03

- Eight examples in "Input and output" now sit in a console-style box with a Run button. Four show saved output. The four that call `input()` run real Python in the browser (Pyodide 314.0.8 from jsDelivr, about 6 MB, downloaded at the first Run), so the reader can type answers.
- Left as they were: two examples that depend on variables from an earlier one, the `age + 1` error that the text below it explains, and the "fix the bug" exercise.
- The paragraph after the first `input()` example is reworded to tell the reader to select Run.
- How to add one is in `README.md`. `tools/check-runs.mjs` checks the saved output against Python.
- Engine: new `runs.mjs`, `run.js` and `run.css`, loaded only on pages that have a Run button. No other page changed in any course.

## 2027-01-02: Applied AI, outdated content corrected

- The hands-on always-on agent is now Claude Duet instead of Meta Muse (Robbie's decision). Muse stays as the comparison and as the option for people on a free Claude account. Changed in the three always-on lessons, the field test, the midterm project, their decks, the glossary, resources, and the draft outline.
- Cowork: chat and Cowork are merging, new sessions run in the cloud, and Auto is becoming the default permission setting. Changed in From Chat to Agent, AI Surfaces, Autonomy Controls and Usage, Plugins and Where Skills Work, and two labs. The Development Environment now says that Claude Code starts in auto mode.
- API sample code no longer sends a temperature, prints text blocks by type, and allows 2,000 tokens. The cost example uses Claude Sonnet 5.6 rates ($2 and $10). The code has not been run.
- Companies, Models, and Products: Gemini 4 and Muse model names, Cursor renamed Grok Build, version examples. ChatGPT Atlas removed from AI Surfaces.
- Also updated: tier cost gap (lesson, deck, model picker widget), token estimates, Gemini Notebook web sources, usage limits, copyright cases, and two entries on the Resources page.
- Facts were checked on 2027-01-02. Nothing was tried in a live account.

## 2027-01-02: Applied AI, open-weight column in the companies table

- Companies, Models, and Products (lesson and deck): the table now lists closed-weight and open-weight models in separate columns. This answers the open request in Course Edits for a way to mark open-weight models.
- Corrected the statement that Meta's Muse models are closed. Meta released Muse Glimmer (August 2026) and Muse Spark Open (October 2026) with open weights.
- The model tiers table and its version numbers were not rechecked.

## 2027-01-02: Applied AI services appendix and new outside resources

- New appendix page, Services That Support AI Work (`/appendix/ai-services/`): 22 services in seven groups, with student steps for GitHub Copilot and for Claude Code through Amazon Bedrock. Prices and limits were checked on 2027-01-02 and will need rechecking.
- Resources: added WWT labs, DataCamp, The AI Daily Brief, Nate B. Jones, Ben AI, and an IBM Technology video.
- No `engine/` changes.

## 2027-01-02: Applied AI model map

- Reasoning and Choosing a Model: new section "A Map of Current Models" and a matching slide, with a new widget, `widgets/model-map.html`. It places 23 models by capability score, price, and open or closed weights.
- Scores are from the Epoch Capabilities Index (CC BY 4.0, credited in the widget). Artificial Analysis scores are linked but not copied, because its terms don't allow republishing. Prices are from models.dev. To update the map, edit the list at the top of the widget's script and the date in its source line.

## 2027-01-02: Applied AI becomes a resource, with grading removed

- The site is now presented as a resource for COSC-300/500, not the course itself. It can hold more than the course uses, and the chapters can be read in any order. The lesson "About This Course" is rewritten as "About This Resource", at the same address, and its chapter is renamed "About This Site".
- Removed: grade weights, due dates, mentions of the course schedule, project milestones listed as due in other labs, class logistics (presentation order, course evaluation), and wording that made Claude Academy courses or journal entries required. The home page no longer shows the term or meeting times.
- The labs, the midterm project and the final project stay as activities. "Submit" is now "What to produce", and "What to Do Next" is "Suggested Next Steps".
- The two labs that named old Claude 101 lessons now suggest the whole course.
- Text that assumed the reader had just finished an earlier chapter now links to it. References to "the last lesson" within a chapter are unchanged.
- The matching drafts and decks are updated. No `engine/` changes.

## 2027-01-02: Intro Python workload lightened, practice problems added

- Git: Lesson 01-04 now teaches only the Source Control buttons (stage, commit, sync). The typed commands moved to a new short lesson, 02-05 "Habit: git in the terminal". Lab 1 is submitted with the buttons.
- GitHub Actions: Lesson 07-03 is marked optional, drops "Habit" from its title, and explains a workflow that the Week 7 and 8 starter repositories are assumed to include. Labs 7 and 8 no longer ask students to add it.
- Code review: Lesson 07-04 no longer teaches branches or pull requests. Lab 7 keeps the student-designed functions and `PLAN.md`, and ends with a written peer review and a response to it.
- Testing: Lesson 06-03 "Habit: writing the test first" is now 06-04 "Habit: refactoring with tests", with test-first development as one brief section. Lab 6 no longer requires tests first and adds a small refactoring step.
- New Lesson 06-02 "Tuples and sets", so "Reading and writing files" moved from 06-02 to 06-03. Week 6 is renamed "Dictionaries, tuples, sets, and files". Lesson 05-02 has a new section on list comprehensions.
- Practice problems: a new last lesson in every week, with four short problems and sample solutions. Each has a check script in `content/files/` (`check_week1.py` to `check_week8.py`) that students run themselves. All eight were run against the sample solutions.
- `course.json`, the resources page and the course outline match. No `engine/` changes.

## 2027-01-02: Intro Python adds decomposition and refactoring

- Lesson 04-03: new section "Planning a program before you write it" and an exercise (a pizza order) to plan and then write. "Decomposition" added to the key terms.
- Lesson 06-03: new exercise, "Split a long function", on a tested `order_summary` function.
- Lab 7: students now choose their own functions, and the design is assessed against five listed standards. New `PLAN.md` step, and the peer review includes a comment on the design. The program's output, file names and error messages are unchanged. Point values are not set.
- The course outline is updated. No `engine/` changes.

## 2027-01-02: Machine Learning Weeks 2 and 3 revised, new Lab 1

- New lesson and deck 03-02, Validation sets, with a new figure `ml-train-val-test.png`. K-fold cross-validation moves to 03-03 (`w03-t3`) and the code lesson to 03-04 (`w03-t4`), now titled "In code: validation sets and cross-validation". No redirects were added for the two moved addresses.
- 02-02 and 02-03 compare a shallow and a deep tree. The scaling step and logistic regression were removed from 02-03.
- 03-04 uses the credit card data throughout and holds out a test set. Its outputs were computed with scikit-learn 1.10.
- Lab 1 moves from Week 2 to Week 3 (`w03-lab`) and is a new lab on the heart disease data. Its notebooks are not in this repo.
- `course.json`, the Resources page, and the course outline are updated. No `engine/` changes.
- Reviewed on the branch `ml-weeks-2-3` and merged to main on 2027-01-02.

## 2026-12-28: Applied AI dataset for the Data-to-Deliverable lab

- Added `content/files/workshop-attendance.csv`, 612 rows of synthetic data, with a description on the lab page. The Research Brief lab and Data Analysis lesson link to it. The answer key is not in this repo.
- `engine/build.mjs`: a course's `content/files/` is now served at `/<course>/files/`. No other course has that folder yet.

## 2026-12-28: Applied AI fixes after an outside review

- Research Brief lab: the citation audit now comes before the brief, and the audit table records what the student did with each claim.
- Data-to-Deliverable lab: the verification log accepts an error the student tested for and ruled out.
- Three-Vendor lab: the five runs are listed. Run 5 repeats run 1 with nothing changed.
- Fact-Check lab: added the practice handout, in a `:::handout` callout. The answer key is not in this repo.
- Data Analysis: replacing names with ID numbers is no longer suggested as enough before an upload.
- Projects, Memory and Custom Instructions, Privacy Settings, their decks, and the glossary: corrected what project memory and temporary chats can use, following the Claude and OpenAI help pages.
- `widgets/next-token.html`: the message after a random pick now also gives the token's chance in the draw, which uses only the tokens shown.
- Privacy Settings moved from Getting Started With AI Tools to AI Models, just before the Three-Vendor lab. Its address is the same.

## 2026-12-28: Applied AI moves from weeks to chapters

- 13 numbered chapters in five parts, plus Course Information, Final Project and a Closing Lesson. All 58 lessons and 15 labs are kept. The mapping to weeks and due dates will follow.
- Pages are named by title (`/lessons/writing-strong-prompts/`). The old addresses (`/lessons/w02-t1/`, `/slides/w02-t1/`) redirect. `was` in `course.json` records them.
- Week references in lessons, decks, labs, the glossary, resources, demos, the appendix and the project page now name a lesson or chapter. Transitions were rewritten where lessons moved. The "Before Next Week" lists are now "What to Do Next", and those for the midterm, always-on and RAG/MCP labs were swapped to match the new order.
- Week and due-date mentions for the midterm and final project now point to the course schedule, which is not written yet.
- The Three-Vendor Comparison lab now asks students to go through Privacy Settings first, since that lesson comes after the lab.
- `engine/build.mjs` and `tools/sync.mjs`: a course can list `chapters` instead of `weeks` (see the README). The other four courses build to identical files.
- The 15 week outlines are kept unchanged in `drafts/Draft Outline/Archive - Week outlines/`.

## 2026-12-02: New course, Introduction to Programming in Python (draft)

- Added `courses/intro-python/`, served at `/intro-python/` and listed last in `site.json`.
- 8 weeks, each pairing Python with one software engineering habit ("Habit: ..." lessons) and a lab.
  Week 1 is written: 4 lessons and the Lab 1 page. Weeks 2 to 8 are titles only. No slides yet.
- Students work in GitHub Codespaces. Exercises put sample solutions in `:::solution` callouts.
- `drafts/Draft Outline/01 - Course outline.md` lists the decisions to check and what is left to do.
- No `engine/` changes.

## 2026-12-02: Applied AI demo, Attention Explorer

- New demo at `/demos/attention/` (Week 1, tagged "new"), listed after the Next-Token Sampler. Three pairs
  of sentences ("bank", "bat", "it") show how a word splits its attention over earlier words, how the
  match scores become shares, and how an ambiguous word's meaning shifts. Queries, keys and meaning
  values are hand-set labels, not learned. Not linked from a lesson yet.

## 2026-12-02: Applied AI Tokenizer Explorer shows real tokenizers

- New "Real Tokenizers" section in `demos/tokenizer.html`: GPT-2, GPT-4 (cl100k), GPT-4o (o200k), Llama 3 and Gemma. Each is loaded only when the student selects it, then run in the browser.
- Source: the `tokenizer.json` files of the Xenova mirrors on the Hugging Face Hub, pinned to commit hashes, run by `@huggingface/tokenizers@0.2.0` from jsDelivr. The files are not in the repo. About 2, 4, 10, 9 and 17 MB.
- Checked against the Rust `tokenizers` package (all five) and `js-tiktoken` (GPT-2, GPT-4, GPT-4o): identical token IDs on nine test strings. If a mirror disappears, repoint `repo` and `rev` in the `REAL` list.
- Claude is not included because Anthropic has not published its tokenizer. The panel links to the Claude API token counting docs.
- The three teaching tokenizers and the step-through were then removed at Robbie's request, so the demo shows only the real tokenizers. GPT-2 and GPT-4 (about 6 MB) are selected when the page opens. Also added a Japanese sample and new "What to Notice" items, and updated text in the appendix page (`Try It`) and the demo's `about` line in `course.json`.
- Token boxes now have a border, and each tokenizer uses one color for all its tokens (the old pattern cycled five colors within a result). The tokenizer name in each result carries a small swatch of its color. Partial-character tokens keep the gray hatch.
- Only the Applied AI course changed. No `engine/` changes. Demos have no draft copy, so only `content/` was edited, and the appendix change is in both `drafts/` and `content/`.

## 2026-11-30: New course, Machine Learning (DSCI 408/508)

- Added `courses/machine-learning/`, served at `/machine-learning/` and listed last in `site.json`.
- 15 weeks, 55 lessons, 55 slide decks, and 8 lab pages, drafted from the DSCI 408 lesson and lab
  notebooks. Each week pairs theory lessons with an "In code" lesson. Settings: `lessonNumbers`,
  `math`, `sentenceCase`, six stages with the shared colors, no demos yet.
- 22 figures in `content/images/ml-*.png`, made by `drafts/Figures/make_figures.py`.
- Slide images use inline `style` on `<img>`, since course `style.css` does not reach decks.
- Lab pages have no Colab links yet. `drafts/Draft Outline/01 - Course outline.md` lists the
  editorial decisions and what is left to do.

## 2026-11-25: Applied AI W1 Lesson 6, shorter model and product section

- The two subsections are now one of about 180 words. The slide says the model "might decide" to search.

## 2026-11-25: Slide menu and more keys in the slide view (all courses)

- The slide count in the deck bar is now a button that opens a list of slide titles. G opens it too; the arrows, Home, End, Enter and Esc work inside it.
- Up and Down now change slides, like Left and Right, except inside a widget.
- On phones the deck bar is tighter and has no Full screen button.

## 2026-11-25: Applied AI W1 Lesson 6, how weights are used

- Open and Closed Weights now says formulas use the weights to set next-token probabilities, and introduces the two release approaches by company.

## 2026-11-25: Applied AI W1 Lesson 6 wording

- Closed weights: "through API access". Open weights: "released publicly" and "modify". Tiers: "at the time of this writing".
- Companies table (lesson and slide): dropped "formerly NotebookLM". It stays in Week 4 and the glossary.

## 2026-11-25: Applied AI W1 Lesson 6 split in two

- "Vendors, Models, and Effort" is now "Companies, Models, and Products" (Lesson 6) and "Reasoning and Choosing a Model" (Lesson 7), with matching decks. Privacy Settings moves to Lesson 8.
- The companies table follows Open and Closed Weights and includes open-weight providers. The paragraphs under it are cut to one.

## 2026-11-25: Applied AI W1 vendors lesson, model names and frontier labs

- The companies table and its slide list model names in parentheses. "AI labs" is now "frontier labs".

## 2026-11-25: Applied AI NotebookLM is now Gemini Notebook

- Renamed across Applied AI content and drafts, with "formerly NotebookLM" where students first need it, and the help link updated.

## 2026-11-25: Applied AI table of companies, models, and products

- W1 vendors lesson and deck: companies may build models, products, or both; the "Who Makes the Models" bullets are now a table of models and products.

## 2026-11-25: Applied AI key term is now Company

- The W1 key term and glossary entry "Vendor" are now "Company", noting that companies are also called vendors.

## 2026-11-25: Applied AI W1 vendors and LLM edits

- Vendors lesson: new intro reason, company defined first with "vendor" and "AI lab" noted, LLM named for "model", Cursor and Grok history added, product versus surface rewritten, repeated Cursor purchase line trimmed.
- Large language models lesson, both decks and the glossary: "model" means a large language model unless stated.

## 2026-11-25: Applied AI W1 vendors lesson, small wording fixes

- Product is now "the software you open, which you use to send prompts to a model" (table, key term, glossary). In the web search example, the model "might decide" to search.

## 2026-11-25: Applied AI Week 9 lab requires deployment

- The W9 assignment now requires a deployed copy of the app and its link, replacing the optional step. Updated the lab, deck, week outline and assignments overview.

## 2026-11-25: Widget showing each surface's screen

- New widget "What Each Surface Looks Like" (`widgets/surface-screens.html`) in the W1 AI Surfaces lesson and deck, after the surfaces table. It rebuilds the eight screens of the "AI Tool Types" slide artifact in responsive HTML, using the course's surface names. A closing disclaimer line was then removed at Robbie's request.

## 2026-11-25: Surfaces widget replaced, deploying code added

- W1 AI Surfaces: four more Notion edits (full sentences, deployment, check-ins, a qualified table lead-in) and no more bold in the surfaces table, in the lesson and the deck.
- New widget "One Request, Different Surfaces" (`widgets/one-request.html`) replaces "Compare Two Surfaces", which is deleted.
- W9 development environment: new section Deploying Your App, with an objective, two key terms, glossary entries and two slides. The W9 lab has an optional, ungraded deploy step.

## 2026-11-25: Applied AI definition of "surface"

- W1 AI Surfaces: seven Notion edits. A surface is now defined as the environment where you interact with an AI, which largely determines what it can see and change. Fragment bullets became full sentences.
- Also fixed the claim that a chat model sees only what you paste in, and changed the "same surface" example to typing versus talking in one chat app.
- The new definition is carried into that deck, the glossary, W1 Vendors, models, and effort, and W15 Course synthesis.

## 2026-11-24: Lesson widgets on slides

- A slide whose only content is `{{widget name}}` now shows that lesson widget, working, titled from the widget's own header (built in `engine/build.mjs`, `deck()`). All 26 Applied AI widgets (weeks 1–3) are in their decks, each right after the slide on the same idea.
- `engine/deck.css`: decks set the root size to 21px so widgets (sized in rem) are readable in a room, and supply the variables widgets use. A widget taller than the slide scrolls inside itself. The slide's list, table and code rules no longer reach inside widgets. The bar's spacing is now in px so the root size doesn't change it.
- `engine/deck.js`: typing in a widget's text box, list or slider no longer changes slides, and Space or Enter on a widget button presses the button. The arrow keys still change slides after a button click. Also fixed the overflow shrink, which still started from the old 34px slide size.

## 2026-11-24: Denser Applied AI slides

- All 72 Applied AI decks reviewed. Fragment bullets became full sentences (for example, "Fluent ≠ correct" is now "A fluent, well-written answer is not necessarily a correct one."), and sparse slides gained a sentence of explanation or an example. Facts, tables, assignment requirements and speaker notes are unchanged. Edited in the drafts, then copied to `content/slides/`.
- `engine/deck.css`: slide text is 30px (was 34px) so sentence bullets fit. Code blocks are now 0.7em monospace in a shaded box, and inline code is monospace; before, code had no styling and two code slides ran off the bottom. Only Applied AI has decks.

## 2026-11-23: Icon on interactive widgets

- Every widget heading ("Try It: ...") now has a pointer-click icon before the title, in the lesson's color. One rule in `engine/site.css`. Demos are unchanged.

## 2026-11-23: Settings menu, W1 Lesson 3 edits

- New settings button (gear) in the lower right, above the text size control. Its menu has one option, Contents alignment (Left or Right), which moves the contents list to either side of lesson, project and appendix pages. The choice is kept in the reader's browser. On narrow screens the contents list stays above the text. Code is in `engine/page.js`, `engine/site.css` and the head script in `engine/build.mjs`; this affects every course.
- W1 Lesson 3: about twenty wording edits from the Notion tracker. Added a paragraph on temperature to Why Answers Vary, a Temperature key term, and a longer knowledge cutoff explanation. Tuning now mentions human feedback (RLHF). The reliability widget is retitled "More or Less Reliable?".

## 2026-11-23: W1 Lesson 2 widget moved

- The "Rules or Learned?" widget moved from "AI You Already Use" to the end of "A Brief History of AI", where rules and learning are introduced, with a new lead-in sentence.

## 2026-11-23: Tokenization appendix page and demo, W1 edits

- New Appendix page "How Tokenization Works" and a "Tokenizer Explorer" demo (three toy tokenizers and a step-through). Lesson W1 T3 links to both, says a token is not literally a word but can be thought of as one, and has a Demo button.
- W1 T3 objectives: split the first bullet in two; "Predict" became "Anticipate".
- Engine: the outer border around Mermaid diagrams was removed (affects all courses that use diagrams).

## 2026-11-23: Applied AI W1 Lesson 1 wording

- "The topics in this course are loosely ordered by autonomy" and "where you ask questions and it answers", per two Notion edit notes.

## 2026-11-23: Applied AI home page shows lesson counts

- Added the `homeLessonCounts` course setting. When set, the home page shows each week's number of lessons instead of its assignment name. Applied AI uses it, as the notes in Notion asked; Math for AI still shows its lab names.

## 2026-11-15: Combined the three course sites

- Merged `cosc-300`, `math-309` and `cosc-443` into this repo. Each course is served from its own
  path: `/applied-ai/`, `/math-for-ai/` and `/ai-ethics/`. The home page lists the courses.
- One build script, `engine/build.mjs`, replaces the three copies. Differences between courses are
  now settings in each `course.json` (see the README).
- Pages are written with links that start at "/", and the build adds the course's path to them.
- Shared styles are in `engine/site.css`. Math for AI and AI Ethics keep their own page widths and
  centering in `courses/<course>/style.css`, so each course looks as it did before.
- Every built page was compared with the old build of the same course. The only changes are the
  path prefix, an "All courses" link in the footer, and a wrapper around names in the lesson lists.
- Dropped from Math for AI: the `/v2` build and the "New" and "Updated" tags, which were unused.
- The build empties `dist/` instead of deleting it, so the Dropbox-ignore mark on the folder stays.
- `tools/sync.mjs` takes a course name. It handles both draft layouts.

## 2026-11-15: AI Ethics course plan and lesson template

- Stages renamed before the merge: AI and the Individual (Weeks 2–4) and AI and Society (Weeks 5–6).
- `courses/ai-ethics/drafts/Course Docs/01 - Course Outline.md` is the planned outline. It adds one
  lesson per module where the system clearly helps, paid for by five merges, so the count stays
  at 76. The lesson files and the site lesson list still follow the v1 titles and numbering until
  the lessons are rewritten.
- The A2, A3 and A5 recommendations on the Assessments page must state the benefit lost, or the
  cost of not deploying, if the answer is no.
- `04 - Lesson Template.md` replaces the single nine-section structure with three fixed elements
  (an "In this lesson" line, Check your understanding, Sources) and six lesson types: System in the
  world, Idea, How it works, Rules, Case study and Lab. This was pushed to the old `cosc-443` repo
  after the merge and is restored here. No lesson has been rewritten yet, so the site is unchanged.

## 2026-11-15: Optional lessons in AI Ethics

- New engine setting: `"optional": true` on a topic in `course.json` adds an Optional label in the
  lesson list and on the lesson's page. No other course uses it, and their pages are unchanged.
- AI Ethics keeps all 76 lessons as a learning resource. The course assigns 54 of the lessons now
  on the site, and 22 are marked Optional. In the planned outline this is 55 core and 21 optional,
  because some v1 lessons are due to be merged or replaced.
- The Lessons and Assessments pages explain the difference.

## 2026-11-15: Sample rewritten lesson in AI Ethics (02-04)

- Lesson 02-04, Facial Recognition in Policing: Wrongful Arrests, is rewritten in the new structure
  as a sample for review: prose instead of bullets, a section on the case for the system, "Where
  People Disagree", and "Check Your Understanding" with folded answers (`:::answer Answer`).
- The glossary is built from each lesson's Key Terms section, so the new template keeps a short
  Key Terms list. A lesson's type is recorded in the outline, not in the lesson file.
- Five claims in the rewrite need sources. They are listed at the end of
  `drafts/Course Docs/06 - Verification Checklist.md`.

## 2026-11-15: New and Updated tags and the changes page, Math for AI

- New engine setting: `"tag": "new"` or `"updated"` on a topic or a demo in `course.json` shows that
  label in the lesson or demo list and on the lesson's page. No other course uses it, and their
  pages are unchanged.
- A course with `content/changes.md` gets a "What changed" page at `/changes/`. It is not in the top
  navigation. Math for AI links to it from the intro on the Lessons page.
- Math for AI marks 5 lessons and 4 demos New and 21 lessons Updated, for the November 2026
  revision. Lessons that were only corrected are not marked. To retire the tags, remove `tag` from
  `course.json`.

## 2026-11-15: AI Ethics Module 1 rewritten

- All nine Module 1 lessons (01-01 to 01-09) are rewritten in the new structure: prose, headings
  that name the idea, "Check Your Understanding" with folded answers, one "Your Turn" prompt, a
  short Key Terms list and a Core reading. Lesson titles and numbers are unchanged.
- 01-01 adds a fifth case where AI clearly helped (AlphaFold) beside the four 2026 cases.
- The planned outline now has a Type column for all 76 lessons.
- New claims that need sources are listed at the end of `06 - Verification Checklist.md`.

## 2026-11-15: Week 3 widgets for Applied AI

- Eight new widgets in `courses/applied-ai/content/widgets/`, placed in the Week 3 lessons:
  `name-the-error`, `leading-or-neutral` and `risk-spotter` (T1); `check-level`, `claim-picker`
  and `check-match` (T2); `effort-fix` and `feedback-builder` (T3).
- Each placement adds one lead-in sentence and one `{{widget ...}}` line, in the draft and in `content/`.
- `name-the-error`, `leading-or-neutral` and `check-match` reuse the quiz script of `reliability-sort`.
  `risk-spotter` and `claim-picker` share one script: the reader marks parts of a passage, then checks.
- The garden answer in `risk-spotter` is invented, including its ordinance, grant and study, and
  the widget says so. The facts in the `claim-picker` paragraph are real but were not rechecked;
  its superintendent quotation is invented and unattributed on purpose.
- The verdicts in `effort-fix` follow the lesson's "Match the Fix to the Error" table.

## 2026-11-15: Week 2 widgets for Applied AI

- Nine new widgets in `courses/applied-ai/content/widgets/`, placed in the Week 2 lessons:
  `prompt-builder`, `fix-output` and `advice-sort` (T1); `token-estimator` and
  `conversation-growth` (T2); `memory-sort` and `voice-or-type` (T3); `check-sort` and
  `revision-loop` (T4).
- Each placement adds one lead-in sentence and one `{{widget ...}}` line, in the draft and in `content/`.
- The five quiz widgets (`fix-output`, `advice-sort`, `memory-sort`, `voice-or-type`, `check-sort`)
  reuse the markup and script of `reliability-sort` with new items.
- The token counts in `conversation-growth` and `token-estimator` are round numbers or the
  three-quarters-of-a-word rule, and both widgets say so. The context sentence in `prompt-builder`
  and the "Be concise" detour in `revision-loop` are invented for the example.

## 2026-11-15: Week 1 widgets for Applied AI

- Five new widgets in `courses/applied-ai/content/widgets/`, each placed in a Week 1 lesson:
  `reliability-sort` (T2), `surface-explorer` (T3), `delegation-check` (T4), `model-picker` (T5)
  and `opt-out-check` (T6). T2 keeps its `next-token` widget as well.
- Each lesson gained one sentence and one `{{widget ...}}` line, in the draft and in `content/`.
- The numbers in `model-picker` are made up to show the pattern, and the widget says so. Its
  effort levels (Low, Medium, High, Max) were not checked against Claude's menu.
- The surface descriptions in `surface-explorer` are new text, not taken from the lesson.

## 2026-11-15: AI Ethics Module 2 rewritten

- All ten Module 2 lessons are rewritten in the new lesson structure, and Module 2 now follows the
  planned outline.
- 02-07 is now "Always-On Devices: Assistants, Glasses, and Bystanders," which merges the v1
  lessons on always-on assistants and smart glasses.
- 02-08 is new: "Sensing That Helps: Assistive Vision, Captioning, and Access," on blind and deaf
  users of the same sensing technology and what privacy rules would cost them.
- The lesson count is unchanged (10), so no other lesson numbers moved. `course.json` and the
  Topics index are updated. New claims to verify are at the end of `06 - Verification Checklist.md`.

## 2026-11-15: AI Ethics Module 3 rewritten

- All ten Module 3 lessons are rewritten in the new lesson structure, and Module 3 now follows the
  planned outline.
- 03-05 is now "Credit, Insurance, and Housing," which merges the v1 lessons on lending and on
  insurance, housing and tenant screening.
- Criminal justice moves from 03-07 to 03-06, and predictive policing from 03-08 to 03-07.
- 03-08 is new: "Compared to What? When Algorithms Outperform Human Judgment," on the human
  baseline (mammography screening, bail, hiring) and the cost of not deploying.
- The 03-10 lab now asks for the cost of the alternative; its answer key stays in an instructor
  section that the sync removes.
- `course.json`, the Topics index, Resources and lesson references in 05-08, 08-07 and 08-08 are
  updated for the new numbers. New claims to verify are at the end of `06 - Verification Checklist.md`.

## 2026-11-15: AI Ethics Module 4 rewritten

- All ten Module 4 lessons are rewritten in the new lesson structure, and Module 4 now follows the
  planned outline.
- 04-04 is now a case study, "Non-Consensual Intimate Imagery: The Grok Case and the Legal
  Response," which merges the v1 Grok lesson with the lesson on law and platform duties.
- Elections moves from 04-06 to 04-05, and provenance from 04-07 to 04-06.
- 04-07 is new: "Synthetic Media That Helps: Translation, Access, and Restored Voices," on voice
  banking, AI translation and audio description, and consent as the line between help and harm.
- 04-08 and 04-10 no longer point to instructor files; 04-08 now describes its fictional app inline.
- `course.json`, the Topics index, Resources, the design notes and lesson references in 07-09 and
  08-01 to 08-03 are updated for the new numbers. New claims to verify are at the end of
  `06 - Verification Checklist.md`.

## 2026-11-15: AI Ethics Module 5 rewritten

- All nine Module 5 lessons are rewritten in the new lesson structure, and Module 5 now follows the
  planned outline.
- 05-03 is new: "What AI Assistance Does for Workers: Productivity and Skill," on the field
  evidence that AI raises productivity most for less experienced workers, the jagged frontier,
  and whether people learn or come to depend on the tools.
- "Who Captures the Gains?" moves from 05-03 to 05-04.
- 05-05 is now "Algorithmic Management and Workplace Monitoring," which merges the v1 lessons on
  algorithmic management and on monitoring, and holds the Week 5 debate preparation.
- `course.json`, the Topics index and lesson references in 06-06, 07-01 and 07-02 are updated for
  the new numbers. New claims to verify are at the end of `06 - Verification Checklist.md`.

## 2026-11-15: AI Ethics Module 6 rewritten

- All eight Module 6 lessons are rewritten in the new lesson structure, and Module 6 now follows
  the planned outline. No lessons were renumbered.
- The rebound effect (Jevons paradox) moves into 06-02.
- 06-05 is new: "AI for Climate and Science: Forecasting, Grids, and Discovery," replacing
  "Efficiency, Rebound, and AI for Climate." It covers the best-evidenced uses (weather and flood
  forecasting, methane and deforestation monitoring, grid management) and why claims of net climate
  benefit need scrutiny.
- The 06-08 workshop now asks what the county gives up by its recommendation; its instructor notes
  stay in a section the sync removes.
- `course.json` and the Topics index are updated. New claims to verify are at the end of
  `06 - Verification Checklist.md`.

## 2026-11-15: AI Ethics Module 7 rewritten

- All ten Module 7 lessons are rewritten in the new lesson structure, and Module 7 now follows the
  planned outline.
- 07-02 is now "The Cases for Open and Closed Weights," which merges the v1 lessons on each side.
- The v1 lessons 07-04 to 07-09 move up one place, to 07-03 to 07-08.
- 07-09 is new: "AI for Defenders: Finding and Fixing Vulnerabilities," on AI finding and fixing
  software flaws, who gains first, and the cost to open-source maintainers.
- The 07-10 lab no longer points to an instructor file; its notes stay in a section the sync removes.
- `course.json`, the Topics index, Resources, the design notes and lesson references in 01-01 and
  08-01 to 08-08 are updated for the new numbers. New claims to verify are at the end of
  `06 - Verification Checklist.md`.

## 2026-11-15: AI Ethics Module 8 rewritten; course rewrite complete

- All ten Module 8 lessons are rewritten in the new lesson structure. No lessons were renumbered.
- 08-09 now asks for the cost of not deploying alongside the risks of deploying, drawing on the
  "system that helps" lessons in Modules 2 to 7. 08-10's synthesis is updated to match.
- All 76 lessons now follow the new lesson structure, and the outline and Topics notes say so.
- New claims to verify are at the end of `06 - Verification Checklist.md`, grouped by module.

## 2026-11-15 — AI Ethics: verification pass on rewrite claims
- Checked the claims added in the rewrite. Corrected 01-01, 02-04, 02-08, 03-06, 03-07, 03-08, 04-07, 05-06, 05-07, 06-03, 06-05, 06-06, 07-04 and 07-09; added sources across Modules 1-8.
- Verification Checklist: the rewrite sections are replaced by one status list. Still open: 01-03, 01-08 and 07-08.

## 2026-11-15: Applied AI Weeks 1–2 restructured; search, text size, layout, glossary, projects and appendix

Content (Applied AI):
- New Week 1, Topic 2, What Is AI? The old Topics 2 to 6 are now 3 to 7.
- Week 2 now has seven topics: Writing Strong Prompts; Tokens and the Context Window; Markdown and
  Handoffs (new); Managing Usage Limits (new); Memory and Custom Instructions (voice removed);
  Voice Mode and Dictation (new); Testing and Revising Prompts. Each new topic has a deck and a
  widget (`what-is-ai`, `handoff-check`, `usage-saver`).
- Week 5, Topic 1 keeps a short Markdown recap that links to Week 2, Topic 3.
- New Projects section with a draft page, Build a Personal Assistant. New Appendix, linked from the
  footer, with The History of AI.
- Planning list: `drafts/Draft Outline/04 - Planning Notes.md`.

Engine (all three courses):
- Lesson layout: the reading column is centered on the page on wide screens, with the contents list
  in the left margin. Below 79rem the contents list and column sit side by side, centered as a pair.
  Lesson pages use a wider main area (`main.reading`, 86rem). Math for AI's `.lesson` width rule
  was removed so it uses the shared layout.
- New sizes:
  - Lesson text column: 42rem (672px) → 48.5rem (776px), about 15% wider.
  - Lesson text: 1.16rem (18.6px) → 1.06rem (17px).
  - Lesson h2: 1.75rem (28px) → 1.5rem (24px). Lesson h3: 1.2rem (19.2px) → 1.1rem (17.6px).
  - Lesson page title: clamp(2.2rem, 5vw, 3.6rem), at most 57.6px → clamp(1.9rem, 4vw, 2.85rem),
    at most 45.6px.
- Text size control in the lower right of every page (`engine/page.js`): small (93.75%), standard,
  large (112.5%). It scales the whole page and is remembered in the reader's browser.
- Search box in each course's top bar. It searches that course's lessons, projects and appendix
  pages, from `/<course>/search.json`, which the build writes. Results open at the matching
  section. "/" focuses the box; arrow keys and Enter pick a result.
- Glossary: `content/glossary.md` can hold a longer description for any term under a `## Term`
  heading. `tools/sync.mjs` copies it from `drafts/Glossary.md`. Applied AI has descriptions for
  the Week 1 and 2 terms. Terms in each lesson's Key Terms section link to the glossary.
- `course.json` settings: `projects` and `appendix` (slug, name, about, optional weeks and tag),
  with pages in `content/projects/` and `content/appendix/`, synced from `drafts/Projects/` and
  `drafts/Appendix/`. New tag value: `"draft"`.

## 2026-11-15: Glossary pop-ups and filter; title alignment; code blocks; voice lesson

- Glossary (engine, all courses): the list is back to term, short definition and lessons. A term
  with an entry in `content/glossary.md` is a button that opens a pop-up with a detailed
  definition, links to the lessons that use it, and resources (a `### Resources` list under the
  term's `##` heading). A filter box above the list matches terms and definitions. A link to
  `/glossary/#term` opens that term's pop-up, so Key Terms links in lessons open it directly.
- Applied AI: detailed entries and resource links for all 219 glossary terms. Every link was
  checked; the few that refuse automated checks are already on the Resources page.
- Lesson pages: the title block starts at the contents list's left edge again, while the reading
  column stays centered. Project and appendix pages match.
- Fenced code blocks are one shaded box (`.prose pre`), instead of shading each line.
- Applied AI 02-06 (Voice Mode and Dictation): removed the "interface, not a surface" section and
  slide. 14-02: split the combined FERPA/HIPAA key term so HIPAA has its own glossary entry.

## 2026-11-15: Interactive widgets folded by default

- Engine: every `{{widget ...}}` in a lesson is wrapped in a fold (`details.wfold`), closed by
  default. The fold's label is the title and subtitle from the widget's own header, and that
  header is hidden inside the fold. Folds open when the page is printed. Applies to all 26 Applied
  AI widgets; the other courses have none.

## 2026-11-16: Applied AI corrections, Week 1 and "Final project"

- 01-01 About This Course: the course is "loosely" ordered by autonomy; weekly assignments no
  longer drop the lowest score; new "What Claude Academy Is" subsection (the list of required
  courses and how to submit them is still to be filled in); "In many courses, AI use might be
  restricted"; the journal's four questions are now delegate, tools or skills used, check, and
  results. Slides and the draft outline match.
- 01-02 What Is AI?: "A Working Definition of AI"; AI defined as a subfield of computer science;
  section renamed "From Machine Learning to Large Language Models", with LLMs as a fifth level in
  the diagram, a definition, and a paragraph on what "AI tools" means in this course. The "LLM"
  key term (01-02 and 01-03) and glossary entry are now "Large language model (LLM)".
- Renamed "capstone" to "final project" everywhere in Applied AI: lessons, slides, course.json
  titles, the RAG demo, two widgets, resources, and the draft file names.

## 2026-11-16: Applied AI Week 1 revisions from toolbar comments

- Lesson 6 (Vendors, Models, and Effort): new opening line; xAI/SpaceX, more models and products
  in the table; new sections on what the model and the product each do, open and closed weights,
  how reasoning works, and price and benchmarks; Cursor added as a product that uses other
  companies' models. Matching slides added. Vendor facts checked 2026-11-16.
- New widget `widgets/reasoning-trace.html` ("Watch a Model Think"): one problem with no
  thinking, a small budget, and a large budget, step by step.
- Lesson 5 (The 4D Framework): removed the Delegation Check widget and deleted its file.
- Lesson 7 (Privacy Settings): instructor note marks the Claude incognito and ChatGPT temporary
  chat screenshots as pending.
- Renamed the Lesson 4 drafts to "W01-T4 - AI surfaces" and updated the "surfaces map" references
  in the resources page, the slides README, and the Week 1 outline.
