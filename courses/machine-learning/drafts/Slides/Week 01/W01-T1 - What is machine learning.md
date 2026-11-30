---
marp: true
title: "Week 1: What is machine learning?"
paginate: true
---

# What is machine learning?
### Week 1 · Lesson 1
DSCI 408/508 Machine Learning

---

## A working definition

**Machine learning** is a subfield of AI in which algorithms learn patterns from previously collected data, and then use them to make predictions or decisions about new cases.

- Nobody writes the rules by hand.
- Example: from thousands of past loans, learn how likely a new applicant is to repay.

<!-- Ask the class for one prediction they think is made by machine learning in their daily lives. -->

---

## Two ways to get answers

|  | What goes in | What comes out |
|---|---|---|
| Traditional programming | Rules and data | Answers |
| Machine learning | Data and answers | A model, which acts as the rules |

Traditional programming encodes human knowledge as rules. Machine learning infers the rules from examples.

---

## When machine learning helps, and what it costs

- **Helps when** rules are hard to state, numerous, or change over time: images, spam, recommendations.
- **Costs**:
  - A model is only as good as its data.
  - Its behavior can be harder to explain than a rule.
  - It can make confident mistakes on unusual cases.

Much of this course is about measuring and managing those risks.

---

## Where it is used

| Area | Examples |
|---|---|
| Language | Spam detection, translation, chat assistants |
| Images | Medical imaging, reading handwriting |
| Forecasting | House prices, demand, weather |
| Fraud and anomalies | Card fraud, network intrusions |
| Healthcare | Disease risk, patient outcomes |
| Business | Customer churn, pricing, targeting |

---

## This course

1. The workflow for building and validating a model
2. Linear models and evaluation metrics
3. Preparing messy data
4. Trees, tuning, and ensembles
5. KNN, SVMs, and regularization
6. Neural networks for tabular data and images

Most weeks: lessons on **how a method works**, then an **"In code"** lesson in Python.
