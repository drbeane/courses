---
marp: true
title: "Week 5: Multiclass logistic regression"
paginate: true
---

# Multiclass logistic regression
### Week 5 · Lesson 3
DSCI 408/508 Machine Learning

---

## Softmax

$$\text{softmax}_m(z_0, \ldots, z_{M-1}) = \frac{e^{z_m}}{\sum_j e^{z_j}}$$

Scores 2.0, 1.0, 0.1 → probabilities 0.66, 0.24, 0.10.

With two classes, softmax reduces to the sigmoid.

---

## Multinomial logistic regression

- One linear score per class, each with its own coefficients.
- Softmax turns the scores into probabilities.
- Train by minimizing NLL, exactly as before.
- Boundaries between classes are still straight.

---

## Iris

- 150 flowers, 3 species, 4 measurements.
- 3 intercepts and 12 coefficients.
- About 97% CV accuracy. Setosa is easy; versicolor and virginica overlap.

---

## One-vs-rest

- Train one binary model per class: "this class vs everything else."
- Predict the most confident class.
- Works with any binary classifier. Results are usually similar.
