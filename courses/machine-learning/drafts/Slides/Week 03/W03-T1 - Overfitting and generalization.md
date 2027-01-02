---
marp: true
title: "Week 3: Overfitting and generalization"
paginate: true
---

# Overfitting and generalization
### Week 3 · Lesson 1
DSCI 408/508 Machine Learning

---

## Flexibility

<img src="/images/ml-under-over-fit.png" alt="Underfit line, good curve, and overfit wiggly curve" style="max-width:100%;max-height:420px;object-fit:contain;align-self:center">

Too rigid → **underfitting**. Too flexible → **overfitting**.

---

## Signal and noise

- **Signal**: the real, repeatable relationship.
- **Noise**: random variation that won't repeat.
- Good models capture the signal and ignore the noise.

---

## Reading the scores

| Flexibility | Training score | Validation score | Diagnosis |
|---|---|---|---|
| Low | Low | Low | Underfitting |
| Moderate | Fairly high | Highest | Good balance |
| High | Very high | Lower | Overfitting |

Choose by **validation score**, never by training score.

---

## What makes overfitting more likely

- More flexible models
- Less data
- More features, especially irrelevant ones
- More noise in the labels

---

## Two problems with a single test set

- The test set was doing two jobs: choosing the depth and estimating performance. Next lesson: validation sets.
- A score from one split depends on luck, especially with small data. After that: cross-validation.
