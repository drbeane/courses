---
marp: true
title: "Week 9: Tree hyperparameters and overfitting"
paginate: true
---

# Tree hyperparameters and overfitting
### Week 9 · Lesson 3
DSCI 408/508 Machine Learning

---

## Unlimited trees overfit

- Keep splitting until every leaf is pure.
- 100% training accuracy, unreliable tiny leaves.
- **Pre-pruning**: limit growth. **Post-pruning**: cut back afterward.

---

## The main hyperparameters

| Hyperparameter | Simpler tree when it is... |
|---|---|
| `max_depth` | smaller |
| `min_samples_leaf` | larger |
| `min_samples_split` | larger |
| `max_leaf_nodes` | smaller |

---

## A tuning curve

| `max_depth` | 2 | 3 | 4 | 5 | 6 | 8 | 12 | 16 |
|---|---|---|---|---|---|---|---|---|
| CV accuracy | 0.904 | 0.904 | 0.904 | 0.920 | 0.910 | 0.910 | 0.910 | 0.910 |

Differences are small; prefer the simplest tree near the best.

---

## Trees and preprocessing

- No scaling needed.
- scikit-learn trees still need one-hot encoding.
- No need to drop a dummy.
