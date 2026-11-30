---
marp: true
title: "Week 11: Gradient boosted trees"
paginate: true
---

# Gradient boosted trees
### Week 11 · Lesson 3
DSCI 408/508 Machine Learning

---

## Fixing mistakes in sequence

1. Start with $\bar{y}$.
2. Compute residuals.
3. Fit a small tree to the residuals.
4. Add $\alpha$ × its predictions.
5. Repeat.

$$\hat{y} = \bar{y} + \alpha T_1(x) + \alpha T_2(x) + \cdots + \alpha T_N(x)$$

---

## Step by step

<img src="/images/ml-boosting-steps.png" alt="A boosted model after 1, 5, and 50 trees" style="max-width:100%;max-height:380px;object-fit:contain;align-self:center">

---

## Small trees, small steps

- Shallow trees (depth 2–6): weak learners, high bias.
- Small learning rate → more trees, usually better generalization.
- Too many trees can overfit: use **early stopping**.

---

## XGBoost and LightGBM

| Hyperparameter | Controls |
|---|---|
| `n_estimators` | Number of trees |
| `learning_rate` | Step size |
| `max_depth` / `num_leaves` | Tree size |
| Subsampling | Rows or columns per tree |
| Regularization | Penalties on tree outputs |

Both handle pandas `category` columns directly.
