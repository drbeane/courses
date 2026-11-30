---
marp: true
title: "Week 4: Multiple linear regression"
paginate: true
---

# Multiple linear regression
### Week 4 · Lesson 3
DSCI 408/508 Machine Learning

---

## The model

$$\hat{y} = \hat{\beta}_0 + \hat{\beta}_1 x^{(1)} + \cdots + \hat{\beta}_p x^{(p)}$$

Each coefficient: the effect of its feature **with the other features held fixed**.

Caution: strongly related features make individual coefficients unstable.

---

## Binary categories

- Code "F" as 0 and "M" as 1.
- The coefficient is the predicted difference between the groups.
- More than two categories: one-hot encoding (Week 7).

---

## Scaling and importance

- Raw coefficients depend on units.
- **Standardize**: subtract the mean, divide by the standard deviation.
- Absolute standardized coefficients give a rough **feature importance**.
- Scaling doesn't change a linear regression's predictions, but it matters for other models.

---

## Transforming the data

- Diamond price grows much faster than linearly with carat.
- $\ln(\text{price})$ is nearly linear in $\ln(\text{carat})$.
- Fit the logs, then exponentiate predictions. (Lab 2)

---

## Strengths and limits

- Fast, no hyperparameters, easy to read.
- Only straight-line relationships unless you transform features.
- Doesn't find interactions on its own.
