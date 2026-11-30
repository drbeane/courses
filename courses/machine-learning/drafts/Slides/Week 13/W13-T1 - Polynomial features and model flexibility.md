---
marp: true
title: "Week 13: Polynomial features and model flexibility"
paginate: true
---

# Polynomial features and model flexibility
### Week 13 · Lesson 1
DSCI 408/508 Machine Learning

---

## Curves from a linear model

$$\hat{y} = \beta_0 + \beta_1 x + \beta_2 x^2 + \beta_3 x^3$$

- Still fit by least squares; a cubic curve in $x$.
- **Interaction terms**, such as $x_1 x_2$, let one feature's effect depend on another.
- 10 features at degree 2 → 65 features; degree 3 → 285.

---

## Degree as flexibility

<img src="/images/ml-under-over-fit.png" alt="Degree 1, 5, and 15 fits" style="max-width:100%;max-height:380px;object-fit:contain;align-self:center">

---

## Large coefficients are a symptom

- Unregularized degree-11 model: coefficients like +388 and −389.
- They cancel at the training points and swing wildly between them.
- Idea: penalize large coefficients. That is **regularization**.
