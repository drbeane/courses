---
marp: true
title: "Week 7: Feature scaling"
paginate: true
---

# Feature scaling
### Week 7 · Lesson 2
DSCI 408/508 Machine Learning

---

## Who cares about scale?

| Not affected | Strongly affected |
|---|---|
| Decision trees | KNN and other distance-based models |
| Ordinary linear regression | Regularized models |
|  | Models trained by iterative solvers |

---

## Two ways to scale

**Normalization** (min-max):
$$z = \frac{x - x_{min}}{x_{max} - x_{min}}$$

**Standardization** (z-score):
$$z = \frac{x - \bar{x}}{s}$$

---

## Which to use?

- Standardization is the usual default.
- Normalization is more sensitive to outliers.
- Normalization suits bounded data, such as pixels.
- The big difference is scaling vs. not scaling.

---

## Fit on training data only

- The scaler learns min/max or mean/sd.
- Learn them from training data, then apply unchanged everywhere else.
- Otherwise: **data leakage** and optimistic scores.
