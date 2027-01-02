---
marp: true
title: "A First API Program and What It Costs"
paginate: true
---

# A First API Program and What It Costs
COSC-300/500 Applied AI Essentials

---

## A First Program

```python
client = Anthropic()   # key comes from the environment

response = client.messages.create(
    model="MODEL-ID",
    max_tokens=2000,
    system="You are a concise tutor.",
    messages=[{"role": "user", "content": "Explain recursion."}],
)

for block in response.content:
    if block.type == "text":
        print(block.text)
print(response.usage)
```

Same parts as the request: model, limit, system prompt, messages.

<!-- Use the code for the access route chosen. Claude Code writes it; students recognize the parts. -->

---

## Live Build

1. Make a first call and print the reply.
2. Add a system prompt, and watch the same question get a different answer.
3. Run the same prompt several times and compare. Then change the **effort** level.
4. Turn it into a multi-turn loop that keeps the conversation.
5. Ask for **structured JSON** output that another program could use.

---

## The System Prompt Does the Specializing

| System prompt | Reply to "Explain recursion" |
|---|---|
| "A concise tutor for first-years" | Three plain sentences |
| "A strict code reviewer" | "No code was provided" |
| "Only the course catalog" | A polite refusal |

Many products are a system prompt, some tools, and an interface.

---

## Keeping a Conversation

1. Add the user's message to a list
2. Send the **whole list**
3. Add the reply to the list
4. Repeat

Your program, not the model, decides what a conversation remembers. That's how chat apps implement memory, summaries, and "start a new chat."

---

## Structured Output

```json
{
  "term": "recursion",
  "definition": "A function solving a problem by calling itself on a smaller version.",
  "example": "Counting files folder by folder."
}
```

- **Validate** before you use it
- Use the API's schema feature where there is one
- Valid JSON can still be wrong

---

## Cost and Tokens

- Every response reports how many **input** and **output** tokens it used.
- Price = tokens × rate, and output tokens usually cost several times more than input.
- To estimate a monthly bill: calls per day × tokens per call × price × days.

> Your Claude Pro subscription does **not** include API usage. It's billed separately.

---

## A Worked Example

Claude Sonnet 5.6 rates, January 2027: $2 per million in, $10 per million out.

| | Tokens | Cost |
|---|---|---|
| Input | 1,200 | $0.0024 |
| Output | 300 | $0.0030 |
| **Total** | | **$0.0054** |

200 students × 10 calls × 30 days = **$324 a month**

<!-- Look up the current price list for the model in use and redo the sum live. -->

---

## What Drives the Cost

- Long conversations: the whole history is resent every turn.
- Big system prompts and many tool definitions, sent with every call.
- Long outputs, which cost the most per token.
- A bigger model than the task needs.
- Agent loops, where one request becomes many calls.

A subscription has a ceiling. The API doesn't, unless you set one.

---

## Keeping the Key Safe

- Never put the key in your code. Load it from the environment instead.
- Never commit it to a repository, even a private one.
- Never paste it into a chat.
- If it leaks, **revoke it** right away and make a new one.
- Set a **spending limit** in the console, so a mistake can't run up a large bill.
