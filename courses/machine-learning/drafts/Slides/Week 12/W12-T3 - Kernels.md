---
marp: true
title: "Week 12: Kernels"
paginate: true
---

# Kernels
### Week 12 · Lesson 3
DSCI 408/508 Machine Learning

---

## Curves from new features

- Two concentric rings: no line separates them.
- Add $x_1^2 + x_2^2$: now a flat plane does.
- Back in the original space, the plane is a circle.

---

## The kernel trick

- An SVM only needs similarities between pairs of observations.
- A **kernel** computes them as if in a bigger feature space, without building it.

<img src="/images/ml-svm-kernels.png" alt="Linear, polynomial, and RBF kernel boundaries" style="max-width:100%;max-height:300px;object-fit:contain;align-self:center">

---

## Polynomial and RBF kernels

| Kernel | Hyperparameters | Boundary |
|---|---|---|
| Polynomial | degree, $C$ | Curves of that degree |
| RBF | $\gamma$, $C$ | Almost any smooth shape |

$$k(x, z) = e^{-\gamma \|x - z\|^2}$$

Large $\gamma$: each point's influence is local → wiggly, can overfit.

---

## When to use an SVM

- Good: small and medium data, many features, smooth boundaries.
- Less good: very large data, need for probabilities or interpretation.
- Large tabular data: boosted trees are often better.
