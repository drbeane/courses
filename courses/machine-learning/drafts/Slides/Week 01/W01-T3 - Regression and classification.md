---
marp: true
title: "Week 1: Regression and classification"
paginate: true
---

# Regression and classification
### Week 1 · Lesson 3
DSCI 408/508 Machine Learning

---

## Two kinds of label

- **Regression**: the label is a continuous number.
  - Credit score, home price, blood pressure, fuel efficiency
- **Classification**: the label is one of a fixed set of **classes**.
  - Loan risk, flower species, handwritten digit, spam
- Two classes: **binary**. Three or more: **multiclass**.

---

## A quick test

Labels are sometimes stored as numbers even when they are categories.

> Can an answer be "close"?

- \$301,000 for a \$300,000 house is nearly right → regression.
- Species 1 for a flower of species 2 is simply wrong → classification.

---

## Models as prediction functions

<img src="/images/ml-three-models.png" alt="Three classifiers on the same data draw different boundaries" style="max-width:100%;max-height:420px;object-fit:contain;align-self:center">

Same data, three algorithms, three **decision boundaries**.

---

## Too rigid or too flexible

- Too rigid: misses real patterns.
- Too flexible: chases noise in the training examples.
- Choosing and tuning models to strike the balance is a theme of the whole course.

---

## Probabilities, not just classes

Many classifiers also estimate the probability of each class.

| Applicant | P(repay) | P(default) | Predicted class |
|---|---|---|---|
| A | 0.82 | 0.18 | Repay |
| B | 0.55 | 0.45 | Repay |

Probabilities show how confident the model is, and let us choose how cautious to be (Week 6).
