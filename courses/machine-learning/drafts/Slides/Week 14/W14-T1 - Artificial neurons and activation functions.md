---
marp: true
title: "Week 14: Artificial neurons and activation functions"
paginate: true
---

# Artificial neurons and activation functions
### Week 14 · Lesson 1
DSCI 408/508 Machine Learning

---

## Inspired by the brain, loosely

- Biological neurons combine incoming signals and "fire."
- Artificial networks borrow the picture: many simple units passing signals along.
- The resemblance is mostly a metaphor.

---

## The artificial neuron

$$z = w_1 x_1 + \cdots + w_m x_m + b \qquad a = g(z)$$

- **Weights** and **bias** are learned.
- $g$ is the **activation function**.
- With $g = $ sigmoid, one neuron *is* logistic regression.

---

## Activation functions

<img src="/images/ml-activations.png" alt="Sigmoid and ReLU curves" style="max-width:100%;max-height:330px;object-fit:contain;align-self:center">

- Nonlinear is essential: stacked linear layers collapse to one linear function.
- **ReLU** $= \max(0, z)$ for hidden layers; sigmoid or softmax for outputs.
