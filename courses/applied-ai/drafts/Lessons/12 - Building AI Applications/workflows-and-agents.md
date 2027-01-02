# Workflows and Agents

**COSC-300/500 Applied AI Essentials** · 4D focus: Description

## What You Will Be Able to Do

- Connect tool use to the agents you've used.
- Distinguish workflows from agents, and say what each is good for.
- Recognize three common workflow patterns.
- Choose the simplest design that does a job.

## This Is What Agents Are

Every agent you've used in this course is the tool-use round trip, repeated:

| What you saw | What was happening |
|---|---|
| Cowork read a file | The model requested a file-reading tool, and the harness ran it |
| A connector listed your calendar | A tool call to a tool provided over MCP |
| Claude Code ran the tests | A tool call that ran a terminal command and returned the output |
| An approval prompt appeared | The harness paused before running a requested tool |
| A skill was loaded | The model read the skill's description and asked for its instructions |
| The agent kept going for ten minutes | The round trip, running again and again until the model stopped asking for tools |

An agent, then, is a short program around a model:

1. Send the model the task, the conversation so far, and the tool definitions.
2. If the model asks for a tool, run it (after any approval), add the result to the conversation, and go back to step 1.
3. If the model answers without asking for a tool, stop.

That loop is the **harness** from [From Chat to Agent](/lessons/from-chat-to-agent/). The model supplies the judgment about what to do next. The harness supplies everything else: the tools, the permissions, the approvals, and the limits.

## Workflows Versus Agents

There are two broad ways to build with models. In a **workflow**, you decide the steps in advance and write them into the program. In an **agent**, the model decides the steps as it goes.

| | Workflow | Agent |
|---|---|---|
| Who decides the steps | **You**, in code | **The model**, at run time |
| Behavior | Predictable: the same steps every time | Flexible: adapts to what it finds |
| Testing | Easier: each step can be checked separately | Harder: the path differs from run to run |
| Cost and time | Known in advance | Varies, and can run long |
| When it goes wrong | You can see which step failed | You have to read the trace to find out |
| Suits | Tasks that follow the same path every time | Tasks where the path can't be known in advance |

Sorting incoming support email into categories is a workflow. Each message gets the same treatment. Working out why a program crashes is an agent's job, since nobody can say beforehand which files will need reading.

## Three Workflow Patterns

### Chaining

The output of one call becomes the input of the next. Each call does one job.

```mermaid
flowchart LR
  N["Lecture notes"] --> C1["Call 1: outline the key points"]
  C1 -->|Outline| C2["Call 2: write quiz questions"]
  C2 -->|Questions| C3["Call 3: check each answer against the notes"]
  N -->|Notes| C3
```

Splitting the work lets each prompt be simple and lets you check the result between steps. If the outline is wrong, you find out before any questions are written.

### Routing

A first call classifies the input, and the program sends it down one of several paths.

```mermaid
flowchart LR
  E["Incoming email"] --> C1{"Call 1: what kind of email is this?"}
  C1 -->|Deadline question| A["Answer from the syllabus"]
  C1 -->|Technical problem| B["Use a troubleshooting prompt"]
  C1 -->|Anything else| P["Forward to a person"]
```

Each path has a prompt written for its kind of input. Routing also lets you send easy cases to a small, cheap model and hard ones to a larger model, and send the cases that shouldn't be automated to a person.

### Parallelization

Several calls run at the same time, and the program combines their results.

```mermaid
flowchart LR
  E["Essay"] --> A["Call A: check the argument"]
  E --> B["Call B: check the citations"]
  E --> C["Call C: check grammar and style"]
  A --> F["Program combines the comments"]
  B --> F
  C --> F
  F --> O["One piece of feedback"]
```

The program then combines the three sets of comments into one piece of feedback.

Each call concentrates on one thing, which tends to give better results than asking one call to watch for everything. Running them together is faster than running them in turn.

These patterns combine. A real product might route a request, chain three steps along one path, and run two checks in parallel at the end.

## Choose the Simplest Thing That Works

Agents are the most capable of these designs and the most expensive to run and supervise. A useful order of preference:

1. **One good call.** A clear prompt, with the right context, handles a large share of tasks.
2. **A workflow**, when the task has several steps that are always the same.
3. **An agent**, when the steps depend on what turns up along the way.

Many real products use workflows where they can and agents where they must. Reaching for an agent first is a common mistake, and it costs you predictability you didn't need to give up.

Whichever you choose, the supervision questions from earlier chapters still apply. What can it touch? How would you know that a run went badly? Where does a person check the result? A workflow that forwards uncertain cases to a person, as the routing example does, has that check built in.

If you're doing [the Final Project](/lessons/the-final-project/), ask which of the three your task needs. A weekly report that always follows the same steps is a workflow, even if you build it with an agent tool, and describing it accurately is part of your design justification.

## Key Terms

- **Workflow**: a fixed sequence of model calls defined in code.
- **Agent**: a model that chooses its own next steps, using tools in a loop.
- **Chaining**: passing one call's output to the next call as input.
- **Routing**: using one call to classify an input and choose a path for it.
- **Parallelization**: running several calls at once and combining their results.
