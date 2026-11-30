---
marp: true
title: "Week 2: Features, labels, and models"
paginate: true
---

# Features, labels, and models
### Week 2 · Lesson 1
DSCI 408/508 Machine Learning

---

## The parts of the problem

- Predict a **label** $y$ from **features** $x^{(1)}, \ldots, x^{(p)}$.
- Train on a **labeled dataset** of observations.
- Example: 30,000 credit card customers. Features: limit, age, bills, payments, payment history. Label: did they **default**?

---

## Three ideas to keep apart

| Term | Meaning | Example |
|---|---|---|
| Learning algorithm | A general procedure | "Fit a decision tree" |
| Training (fitting) | Running it on one dataset | Fit to the 30,000 customers |
| Model | What training produces | A specific tree with specific splits |

---

## Feature and label arrays

- `X`: one row per observation, one column per feature. Shape `(30000, 23)`.
- `y`: one label per observation. Shape `(30000,)`.
- Row $i$ of `X` goes with `y[i]`.

---

## The workflow

1. Explore the data, including the label distribution.
2. Prepare the data.
3. Set data aside for evaluation.
4. Train candidate models.
5. Evaluate and compare.
6. Train the final model and apply it.

<!-- Stress the baseline: 78% paid, so always predicting "paid" is 78% accurate. -->

---

## Outputs and scores

- **Class prediction**: "default" or "paid".
- **Class probabilities**: 0.23 default, 0.77 paid.
- **Accuracy**: proportion of correct class predictions.
- Always compare with a **baseline**, such as predicting the most common class.
