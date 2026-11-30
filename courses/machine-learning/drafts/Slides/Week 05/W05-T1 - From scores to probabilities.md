---
marp: true
title: "Week 5: From scores to probabilities"
paginate: true
---

# From scores to probabilities
### Week 5 · Lesson 1
DSCI 408/508 Machine Learning

---

## The exam example

| Hours alone | Hours in seminar | Result |
|---|---|---|
| 50 | 0 | Fail |
| 55 | 8 | Fail |
| 70 | 18 | Pass |
| 95 | 6 | Fail |
| 100 | 0 | Pass |
| 120 | 12 | Pass |

Goal: estimate $P(\text{pass})$. A linear model can output 1.8 or −0.4.

---

## The sigmoid

<img src="/images/ml-sigmoid.png" alt="The S-shaped sigmoid curve" style="max-width:100%;max-height:330px;object-fit:contain;align-self:center">

$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

---

## Logistic regression

$$z = b_0 + b_1 x^{(1)} + b_2 x^{(2)} \qquad \hat{p} = \sigma(z)$$

With $b = (-2.4, 0.016, 0.1)$ and 120 and 12 hours:

$$z = 0.72 \quad \Rightarrow \quad \hat{p} \approx 0.67$$

$z$ is the **log-odds**.

---

## A straight boundary

<img src="/images/ml-logistic-boundary.png" alt="A straight boundary cutting through two crescents" style="max-width:100%;max-height:360px;object-fit:contain;align-self:center">

$\hat{p} = 0.5$ exactly where $z = 0$: a line. Logistic regression is a **linear classifier**.
