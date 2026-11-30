---
marp: true
title: "Week 4: Models, loss functions, and training"
paginate: true
---

# Models, loss functions, and training
### Week 4 · Lesson 1
DSCI 408/508 Machine Learning

---

## Parameters and hyperparameters

$$\hat{y} = b_0 + b_1 x$$

- **Parameters** ($b_0$, $b_1$) are learned from data.
- **Hyperparameters** (a tree's maximum depth) are chosen before training.

---

## The hypothesis space

- The family of models an algorithm considers.
- Simple linear regression: every straight line.
- Training = searching that space for the best model on the training data.

---

## Loss functions

- An **objective function** scores how well a model fits data.
- A **loss function** is one where lower is better.
- Residual: $e_i = y_i - \hat{y}_i$

$$\text{SSE} = \sum e_i^2 \qquad \text{MSE} = \frac{1}{n}\sum e_i^2$$

Squaring makes errors positive and punishes large ones heavily.

---

## How the search happens

| Algorithm | How it minimizes the loss |
|---|---|
| Linear regression | A formula gives the exact answer |
| Logistic regression, neural networks | Gradient descent: step downhill repeatedly |
| Decision trees | Greedy: best split one step at a time |

Training loss is the means, not the goal. The goal is performance on new data.
