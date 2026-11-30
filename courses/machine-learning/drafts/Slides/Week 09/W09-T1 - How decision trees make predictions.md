---
marp: true
title: "Week 9: How decision trees make predictions"
paginate: true
---

# How decision trees make predictions
### Week 9 · Lesson 1
DSCI 408/508 Machine Learning

---

## A tree of questions

<img src="/images/ml-tree-diagram.png" alt="A depth-2 decision tree" style="max-width:100%;max-height:440px;object-fit:contain;align-self:center">

---

## What a leaf predicts

- Classification: the most common class, with class proportions as probabilities.
- Regression: the mean label of its training observations.

---

## Boxes in feature space

<img src="/images/ml-tree-depths.png" alt="Tree regions at depths 1, 3, and 12" style="max-width:100%;max-height:380px;object-fit:contain;align-self:center">

---

## Strengths and weaknesses

| Strengths | Weaknesses |
|---|---|
| Easy to read | Overfit easily |
| No scaling needed | Unstable to small data changes |
| Capture interactions | Boxy boundaries |
