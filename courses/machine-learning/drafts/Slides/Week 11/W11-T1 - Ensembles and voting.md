---
marp: true
title: "Week 11: Ensembles and voting"
paginate: true
---

# Ensembles and voting
### Week 11 · Lesson 1
DSCI 408/508 Machine Learning

---

## The wisdom of crowds

- Individual guesses of jelly beans in a jar are far off.
- The average guess is usually close: independent errors cancel.
- **Ensembles** combine diverse **base models** the same way.
- Identical models make identical mistakes, so diversity is essential.

---

## Bias and variance

| Error | Cause | Example | Ensemble fix |
|---|---|---|---|
| Bias | Too rigid | Depth-1 tree | Boosting |
| Variance | Too sensitive to the data | Deep tree | Averaging (random forests) |

---

## Hard and soft voting

Three models give $P(\text{class 1})$ = 0.45, 0.48, 0.95.

- **Hard voting**: 2 of 3 say class 0 → predict 0.
- **Soft voting**: average 0.63 → predict 1.

Soft voting accounts for confidence.

---

## The cost

- Slower to train and predict.
- Harder to interpret: 500 trees aren't a set of rules.
