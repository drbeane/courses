---
marp: true
title: "Week 4: Simple linear regression"
paginate: true
---

# Simple linear regression
### Week 4 · Lesson 2
DSCI 408/508 Machine Learning

---

## The model

$$\hat{y} = \hat{\beta}_0 + \hat{\beta}_1 x$$

The slope is the predicted change in $y$ for each one-unit increase in $x$.

---

## Least squares

<img src="/images/ml-residuals.png" alt="Points, a fitted line, and dotted residuals" style="max-width:100%;max-height:380px;object-fit:contain;align-self:center">

Choose the line that minimizes the sum of squared residuals. It always passes through $(\bar{x}, \bar{y})$.

---

## Measuring fit with $r^2$

$$\text{SST} = \sum (y_i - \bar{y})^2 \qquad r^2 = 1 - \frac{\text{SSE}}{\text{SST}}$$

- SST is the SSE of always predicting the mean.
- $r^2$: proportion of the label's variation the model accounts for.
- On new data, $r^2$ can be negative.
- `score()` returns $r^2$ for regression models.

---

## Galton's heights

- Predict a child's adult height from parents' average height.
- Slope is positive but less than 1: "regression toward the mean."
- $r^2$ is modest: sex and much else are missing. Next lesson adds features.
