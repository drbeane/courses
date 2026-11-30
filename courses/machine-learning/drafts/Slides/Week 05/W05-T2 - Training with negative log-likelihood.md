---
marp: true
title: "Week 5: Training with negative log-likelihood"
paginate: true
---

# Training with negative log-likelihood
### Week 5 · Lesson 2
DSCI 408/508 Machine Learning

---

## Probability of what happened

$$\hat{\pi}_i = \begin{cases} \hat{p}_i & y_i = 1 \\ 1 - \hat{p}_i & y_i = 0 \end{cases}$$

The probability the model gave to the class that actually occurred.

---

## Likelihood and NLL

$$L = \prod_{i=1}^{n} \hat{\pi}_i \qquad \text{NLL} = -\sum_{i=1}^{n} \ln \hat{\pi}_i$$

- Maximize likelihood = minimize NLL.
- NLL is a loss, and it doesn't round to zero for large datasets.
- Also called **log loss** or **cross-entropy**.

---

## How NLL scores a prediction

| $\hat{\pi}_i$ | $-\ln \hat{\pi}_i$ |
|---|---|
| 0.99 | 0.01 |
| 0.9 | 0.11 |
| 0.5 | 0.69 |
| 0.1 | 2.30 |
| 0.01 | 4.61 |

Confident and wrong is punished hardest.

---

## Finding the best model

- No formula. A **solver** adjusts parameters step by step.
- Convergence warning? Scale features or raise `max_iter`.

$$z = -9.26 + 0.092\, x^{(1)} + 0.215\, x^{(2)}$$

A seminar hour is worth a little over twice an hour alone.
