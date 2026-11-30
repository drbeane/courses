---
marp: true
title: "Week 11: Random forests"
paginate: true
---

# Random forests
### Week 11 · Lesson 2
DSCI 408/508 Machine Learning

---

## Two sources of diversity

- **Bootstrap samples**: each tree trains on $n$ observations drawn with replacement (about 63% distinct). This is **bagging**.
- **Random feature subsets** at each split, so one strong feature can't dominate every tree.

---

## Why it works

<img src="/images/ml-tree-vs-forest.png" alt="One deep tree versus a random forest" style="max-width:100%;max-height:380px;object-fit:contain;align-self:center">

Deep trees overfit in different ways; the vote cancels the quirks.

---

## Hyperparameters

| Hyperparameter | Effect |
|---|---|
| `n_estimators` | More trees rarely hurt; diminishing returns |
| `max_features` | Fewer → more diverse trees |
| `max_depth`, `min_samples_leaf` | Size of each tree |

Works well with little tuning: a strong first model.

---

## Out-of-bag estimates

- Each observation is left out by about a third of the trees.
- Score it with those trees only: nearly free validation.
- `oob_score=True`
