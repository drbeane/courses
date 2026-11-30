---
marp: true
title: "Week 10: Hyperparameters and tuning"
paginate: true
---

# Hyperparameters and tuning
### Week 10 · Lesson 1
DSCI 408/508 Machine Learning

---

## Two levels of search

- **Training** finds the best parameters within a hypothesis space.
- **Tuning** finds the best hypothesis space: the hyperparameters.
- Preprocessing choices can be tuned too.

---

## The recipe

1. Choose hyperparameters and candidate values.
2. Score each candidate by cross-validation.
3. Pick the best.
4. Refit on all training data; score once on a test set.

Use log scales, start wide then narrow, and check the edges.

---

## The cost

- 8 values × 2 hyperparameters × 10 folds = 640 fits.
- Add a third: 5,120 fits.
- Tune what matters, use fewer folds, randomize, search smarter, use `n_jobs=-1`.

---

## Overfitting the validation data

- The best of many candidates is partly lucky.
- Hold out a test set.
- Among near-ties, prefer the simplest model.
