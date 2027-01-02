# Companies, Models, and Products

**COSC-300/500 Applied AI Essentials** · 4D focus: Delegation

## What You Will Be Able to Do

- Tell apart the company, the model, and the product when someone names an AI tool.
- Identify the major AI companies and the tiers of models they offer.
- Explain the difference between open-weight and closed-weight models.

## Company, Model, and Product

Names like ChatGPT and Claude can mean a company, a model, or an app, depending on who is talking. Keeping the three apart helps you compare tools and understand what you are actually choosing.

| | What it is | Examples |
|---|---|---|
| **Company** | The business that builds and sells the technology | Anthropic, OpenAI, Google, Microsoft, Meta, xAI (now part of SpaceX) |
| **Model** | A large language model (LLM), the trained system that reads your request and writes the reply | Claude Opus, Claude Sonnet, GPT Sol, GPT Terra, Gemini, Grok |
| **Product** | The software you open, which you use to send prompts to a model | The Claude app, Claude Code, ChatGPT, Codex, Gemini, Gemini Notebook, Copilot, Grok, Grok Build |

You will also see these companies called vendors, and the ones that train leading models are often called frontier labs.

Some companies build models, some build products, and many build both. The same name can refer to more than one of these: Claude is a family of models, and it is also the name of an app.

### The Model and the Product Do Different Jobs

The **product** is the software around the model, including the window you type in, file upload, web search, and memory. The **model**, a large language model (LLM), reads your request and writes the reply. The two work together. For example, the model might decide that a web search would help, and the product then runs the search and returns the results.

A surface is a kind of environment, such as a chat assistant, while a product is a particular piece of software that provides one or more of them.

Some companies, such as Anthropic, OpenAI, and Google, build both. Even so, models and products don't line up one to one, in the following two ways:

- One product can offer several models, sometimes from other companies. Grok Build, a coding assistant that was called Cursor until November 2026, offers SpaceX's own Grok and Composer models along with models from other companies.
- One model can appear in several products. Claude models answer you in the Claude app and in Claude Code, and also in some configurations of Microsoft's Copilot.

When an answer is poor, ask which **model** produced it. When a feature such as file upload is missing, the cause is usually the **product**.

## Open and Closed Weights

A model's **weights** are the billions of numbers it learned in training. When the model processes text, formulas that use these weights determine the probability it assigns to each possible next token. The weights are what make it that model. Companies take one of two approaches toward releasing them:

- **Closed-weight models** stay on the vendor's computers. You use them through the vendor's products, or through API access. Claude, GPT, Gemini, and most of Grok are closed.
- **Open-weight models** are released publicly for anyone to download, run on their own hardware, and modify.

Companies known for open-weight models include DeepSeek, Alibaba, Moonshot AI, Z.ai, and Mistral. Many companies release both kinds. Google keeps Gemini closed and releases Gemma, OpenAI keeps GPT closed and releases gpt-oss, and Meta has closed and open models in its Muse family. The table in the next section lists the two kinds in separate columns.

Open weights matter most for privacy and control. An organization can run an open model on its own computers, so its data never leaves the building, and it doesn't pay per message. The trade-offs are that the largest open models need expensive hardware to run well, and the strongest closed models are usually somewhat ahead. Open weights are also not the same as open source: you get the trained model, but usually not the data or code used to train it, and the license may limit how you can use it.

## Who Makes the Models and Products

A handful of companies build most of the AI models and products you will meet. The table below lists several of the major ones as of January 2027, and it separates each company's closed-weight models from its open-weight ones. A dash means that we don't know of a current main model of that kind. It begins with Anthropic, whose Claude is the main tool in this course, and ends with companies known mainly for open-weight models.

| Company | Closed-weight models | Open-weight models | Products |
|---|---|---|---|
| Anthropic | Claude (Haiku, Sonnet, Opus, Fable) | — | Claude app (including Cowork), Claude Code |
| OpenAI | GPT (Luna, Terra, Sol, Astra) | gpt-oss | ChatGPT, Codex |
| Google | Gemini (Neon, Helium) | Gemma | Gemini app, Gemini Notebook, Antigravity |
| Microsoft | MAI (MAI Code, MAI Image) | Phi | Copilot |
| Meta | Muse (Wonder, Ember) | Muse Spark Open, Muse Glimmer, Llama (no longer developed) | Muse personal agent |
| SpaceX | Grok, Composer | Grok 2.5, an older version | Grok app, Grok Build (formerly Cursor) |
| DeepSeek | — | DeepSeek | DeepSeek app |
| Alibaba | Qwen (Max, Plus) | Qwen (most other sizes) | Qwen app |
| Moonshot AI | — | Kimi | Kimi app |
| Z.ai | — | GLM | Z.ai chat |
| Mistral | — | Mistral | Vibe (formerly Le Chat) |

DeepSeek, Alibaba, Moonshot AI, and Z.ai are based in China, and Mistral is based in France. The companies behind these tools change hands and change course, and the tool your employer gives you may not be the one you'd choose, so it helps to know who makes what.

## Model Tiers

Most vendors offer a family of models at different sizes. Anthropic's and OpenAI's families each have four (at the time of this writing):

| Tier | Trade-off | Claude (Anthropic) | GPT (OpenAI) |
|---|---|---|---|
| Top | Most capable; slowest and most expensive | Fable | Astra |
| Large | Close to the top tier at a lower cost | Opus | Sol |
| Middle | A balance of capability, speed, and cost | Sonnet | Terra |
| Small | Fast and cheap | Haiku | Luna |

The two columns are matched by where each model sits in its own family. A model is not equal to the one beside it, and on a given task either vendor's model may do better. Each name also carries a version number, such as Sonnet 5.6 or GPT-6.2 Sol, which rises with each release. Google and SpaceX also sell their models at more than one size.

Families change. Vendors release new versions several times a year, and they add and rename tiers. These names were current in January 2027 and will be different by the time you graduate. The pattern of a few sizes, from most capable to fastest, has held for years.

Bigger is not always better. For a quick rewrite or a simple classification, a small model is faster and uses less of your allowance. For a hard analytical problem or a long chain of reasoning, the larger model may get it right where the small one doesn't. Choosing a model is a judgment about the task.

## Key Terms

- **Company**: a business that builds and sells AI models or products, also called a vendor.
- **Model**: the trained system that reads your request and writes the reply.
- **Product**: the software you open, which you use to send prompts to a model.
- **Weights**: the numbers a model learned in training, which make it that model.
- **Open-weight model**: a model whose weights are released for anyone to download and run.
- **Closed-weight model**: a model whose weights stay with the vendor, used only through its products or paid access.
- **Model tier**: a size class within a model family.
