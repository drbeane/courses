---
marp: true
title: "Week 10: Grid search and randomized search"
paginate: true
---

# Grid search and randomized search
### Week 10 · Lesson 2
DSCI 408/508 Machine Learning

---

## Grid search

- Every combination of listed values.
- `max_depth` (8 values) × `min_samples_leaf` (5 values) = 40 combinations.
- Thorough and easy to plot, but costly.

---

## Randomized search

<img src="/images/ml-grid-vs-random.png" alt="Grid tests 3 values of the important hyperparameter, random tests 9" style="max-width:100%;max-height:400px;object-fit:contain;align-self:center">

Same budget, many more distinct values of the hyperparameter that matters.

---

## Which to use

| Situation | Method |
|---|---|
| 1–2 hyperparameters, few values | Grid |
| 3+ hyperparameters, wide ranges, slow models | Randomized |
| Both | Random wide, then a small grid |

---

## After the search

- Refit the best combination on all training data.
- Look at the top few combinations, not just the winner.
- Best value at the edge? Extend the range.
