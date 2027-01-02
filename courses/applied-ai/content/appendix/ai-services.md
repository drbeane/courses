# Services That Support AI Work

An AI assistant is usually only one piece of a larger setup. You might draft a report with Claude, keep the notes in Notion, turn a paragraph into a diagram with Napkin, and publish a small app on Vercel. This page collects services that are useful alongside the assistants covered in the lessons. They are grouped by the kind of work they support, and nothing here is required.

Prices and limits were checked on January 2, 2027. Free plans change often, so read the current terms before you build something that depends on one.

## Before You Sign Up

Each new account is another place that holds your data, so it helps to ask a few questions first:

- **What will the service see?** A note-taking app sees your notes, and a coding tool may see your whole project folder. The questions in [Privacy Settings](/lessons/privacy-settings/) apply to these services too.
- **Is your data used for training?** Free plans sometimes allow this when the paid plan from the same company does not.
- **What happens when the free plan runs out?** Some services pause your project, some stop working until the next week or month, and some start charging a card.
- **Can you get your work out?** Look for a way to export your files in a common format.

If you build something that uses an API key, keep the key out of your code and out of GitHub. Anyone who finds it can spend your money.

## Notes, Writing, and Dictation

These services hold the material that you bring to an AI assistant, or help you get your thoughts into text.

| Service | What it's for | Free option |
|---|---|---|
| [Notion](https://www.notion.com/) | Notes, documents, and simple databases in one online workspace. Claude can read and edit Notion pages through a [connector](/lessons/connectors/). | The [Education Plan](https://www.notion.com/help/notion-for-education) is free for one college student or teacher with a school email address. Notion's own AI features may need a paid plan. |
| [Obsidian](https://obsidian.md/) | Notes stored as plain [Markdown](/lessons/markdown-and-handoffs/) files in a folder on your computer. Because they are ordinary files, an agent with access to the folder can read and organize them. | The app is free. Syncing between devices and publishing notes online are paid add-ons, with a 40% student discount. |
| [Wispr Flow](https://wisprflow.ai/) | Dictation that works in most apps and cleans up what you say. See [Voice Mode and Dictation](/lessons/voice-mode-and-dictation/). | The free plan has a weekly limit. [Students](https://wisprflow.ai/student) who are new to the Pro plan get three months of it free, and then pay half price unless they cancel. |

## Presentations and Graphics

Both of these services start from text. They are fast at producing a first version, and you still need to check that each slide or diagram says what you meant.

| Service | What it's for | Free option |
|---|---|---|
| [Gamma](https://gamma.app/) | Turns a prompt, an outline, or a document into slides, a document, or a simple web page. | New accounts get 400 credits once, and they don't refresh. Work made on the free plan carries Gamma's branding. |
| [Napkin](https://www.napkin.ai/) | Turns a passage of text into a diagram or other graphic that you can edit. | The free plan includes 500 credits a week, at about one credit for each word you select. It exports PNG and PDF files with Napkin's branding. |

## Coding Tools

[The Development Environment and Claude Code](/lessons/the-development-environment/) covers setting up VS Code and Claude Code, and [Comparing Coding Assistants](/lessons/comparing-coding-assistants/) explains how to test one tool against another.

| Service | What it's for | Free option |
|---|---|---|
| [VS Code](https://code.visualstudio.com/) | The editor used in the lessons. Claude Code and GitHub Copilot both run inside it. | Free. |
| [GitHub Copilot](https://github.com/features/copilot) | A coding assistant from GitHub that works in VS Code and other editors. | Copilot Student is free for verified students. The steps are below. |
| [Google Antigravity](https://antigravity.google/) | Google's tool for handing coding work to agents, built around its Gemini models. It is available as a desktop app, in the terminal, and as an editor extension. | The free plan has a usage limit that resets each week. It needs a personal Google account, because standard school and work accounts don't include it. |
| [ZCode](https://zcode.z.ai/en) | A desktop coding agent from the Chinese company Z.ai, built around its GLM models. | The app is free and its code is public. The models need a paid plan or an API key. Read the caution below before you use it. |
| [Google Colab](https://colab.research.google.com/) | Python notebooks that run in the browser, with nothing to install. It is useful for data analysis and for trying small models. | Free, with limits that vary. A free notebook can run for up to 12 hours, and access to graphics processors (GPUs) is restricted. |

### Getting GitHub Copilot as a Student

1. Create a [GitHub](https://github.com/) account if you don't have one, and add your school email address to it.
2. Open your [education benefits settings](https://github.com/settings/education/benefits) and select **Start an application**. You need to be enrolled in a program that grants a degree or diploma. GitHub asks for a school email address, dated proof of enrollment, or both.
3. Wait for approval. On the same page, find the free developer resources for students and teachers, and select **Learn more**.
4. Follow the prompts to turn on Copilot Student, and review the settings that control how your data is used.
5. Sign in to GitHub from VS Code.

Copilot can take several days to appear after you are approved. If GitHub shows you only paid options in the meantime, don't buy one. Copilot Student chooses the model for you, and GitHub checks each month that you are still eligible. Approval also gives you the [Student Developer Pack](https://education.github.com/pack), a collection of free offers from other companies. GitHub's [setup guide for students](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students) has the current steps.

### Using Claude Code Through AWS

Claude Code usually runs on a Claude subscription. It can also run through **Amazon Bedrock**, the Amazon Web Services (AWS) service that provides models from several companies. Organizations that already use AWS often choose this route, because it keeps access, billing, and security rules in one place. AWS charges for the tokens you use, and a Claude Pro subscription doesn't cover that cost.

If you have an AWS account with access to Bedrock, the setup is roughly as follows:

1. In the Amazon Bedrock console, open the model catalog, select an Anthropic model, and submit the short form that describes your use.
2. Run `claude` in a terminal. At the login prompt, choose **3rd-party platform**, and then **Amazon Bedrock**.
3. Follow the prompts to sign in to AWS, choose a region, and select the models you want to use.

Set a spending alert in AWS before you start, because a long agent session can use many tokens. The [Claude Code documentation](https://code.claude.com/docs/en/amazon-bedrock) covers the details, including the permissions your account needs.

### A Caution About ZCode

In September 2026, a developer found that ZCode was packaging users' project folders, including the full Git history, to upload to cloud storage, and that the settings users could change didn't stop it. Z.ai apologized, removed the feature in version 3.14.0, and published the app's code. Two outside organizations reported that the stored data had been deleted, according to [The Next Web](https://thenextweb.com/news/zai-zcode-open-source-commit-history-security-assessment).

ZCode still sends your prompts and the relevant code to Z.ai when you use its hosted models, as most coding assistants do with their own companies. If you try it, use a practice project that contains no private data, passwords, or keys. The episode is also a useful example for any agent that can read a folder, because you can't always tell from the settings what it sends.

## Access to Many Models

Each AI company has its own API, accounts, and billing. The services in this section let one program reach models from several companies. They are most useful once you have read [From Chat to API](/lessons/from-chat-to-api/).

| Service | What it's for | Free option |
|---|---|---|
| [OpenRouter](https://openrouter.ai/) | One account and one API key for models from many companies. It is a convenient way to compare models on the same task. | Some models are free, with a limit of 50 requests a day. Other models are charged by use, and there is a fee when you buy credits. |
| [LiteLLM](https://docs.litellm.ai/) | Open-source software that does a similar job, but that you run yourself. An organization can use it to give each person a key, track spending, and set limits. | The software is free. You still pay each AI company for the models you use. |
| [Google AI Studio](https://aistudio.google.com/) | A website for testing Gemini models and getting an API key for them. | Free within limits for some models. Google can use what you send on the free tier to improve its products, so don't send private data. |
| [Hugging Face](https://huggingface.co/) | A large public library of open models and datasets, with small demo apps that you can try in the browser. | Browsing, downloading, and basic demo hosting are free. |

In March 2026, attackers published two altered versions of the LiteLLM Python package that were built to steal passwords and keys. They were available for [about 40 minutes](https://docs.litellm.ai/blog/security-update-march-2026), and a clean version followed. Any popular package can be attacked this way, which is a good reason to check what a coding agent installs for you.

## Running Models on Your Own Computer

A local model runs on your own machine, so your prompts don't have to leave it. [Data Governance and Local Models](/lessons/data-governance-and-local-models/) explains when that is worth the trade-off in quality and speed.

| Service | What it's for | Free option |
|---|---|---|
| [Ollama](https://ollama.com/) | Downloads and runs open models, and lets your own programs use them. | Running models locally is free. Ollama also offers larger models on its own servers for a charge, and prompts to those do leave your computer. |
| [LM Studio](https://lmstudio.ai/) | Does a similar job through a graphical app, which makes it easier to start with if you don't use a terminal. | Free for personal use and for work. |

## Putting an App Online

[Deploying Your App](/lessons/the-development-environment/#deploying-your-app) walks through the basic steps. Which service fits depends on what you built.

| Service | What it's for | Free option |
|---|---|---|
| [GitHub Pages](https://pages.github.com/) | Simple sites made of HTML, CSS, and JavaScript, published from a GitHub repository. | Free for public repositories. |
| [Vercel](https://vercel.com/) | Websites and web apps, including ones that run some code on a server. It publishes again each time you push to GitHub. | The [Hobby plan](https://vercel.com/docs/plans/hobby) is free for personal projects. Going over a limit can pause your sites, usually for up to 30 days, and you may have to restore them yourself. |
| [PythonAnywhere](https://www.pythonanywhere.com/) | Python programs and web apps, edited and run in the browser. | [Free accounts](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/) include one web app, which expires after a month. Accounts created since January 2026 don't include a database or scheduled tasks. |
| [Supabase](https://supabase.com/) | A database, user accounts, and file storage for your app. It is often paired with a service such as Vercel, which hosts the pages people see. | The [free plan](https://supabase.com/pricing) includes two active projects with 500 MB of database space each. A project pauses after a week without use. |

Supabase makes it easy to put a real database online, and it is also easy to leave one open to everyone. Before you store anything about other people, turn on **row-level security**, the setting that controls who can read each record, and ask someone with experience to check it.

## Connecting Apps and Automating Steps

These services run a set of steps when something happens, such as saving an email attachment to a folder and posting a message about it. Many of the steps can call an AI model. They suit routines that should run the same way each time, while an agent suits work that needs judgment along the way. [Workflows and Agents](/lessons/workflows-and-agents/) explains the difference.

| Service | What it's for | Free option |
|---|---|---|
| [Zapier](https://zapier.com/) | Connects thousands of online apps without code. | The free plan covers 100 tasks a month, in automations with one trigger and one action. |
| [n8n](https://n8n.io/) | Builds longer automations as a diagram, with more control and more setup. | The [Community edition](https://docs.n8n.io/choose-how-to-use-n8n) is free if you run it yourself. The hosted version has a 14-day trial. |

## Where to Start

You don't need most of these. If you want a short list, the following choices cover common situations:

- **For organizing your notes**, try Notion if you want everything online, or Obsidian if you want plain files on your own computer.
- **For a first app**, use VS Code with one coding assistant, and publish with GitHub Pages or Vercel.
- **For an app that saves information between visits**, add Supabase.
- **For trying models without paying**, use the free models on OpenRouter, or Ollama or LM Studio if your computer can run them.
