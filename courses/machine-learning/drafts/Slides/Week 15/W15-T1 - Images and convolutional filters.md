---
marp: true
title: "Week 15: Images and convolutional filters"
paginate: true
---

# Images and convolutional filters
### Week 15 · Lesson 1
DSCI 408/508 Machine Learning

---

## Images as arrays

- Grayscale: a grid of brightness values. MNIST: $28 \times 28$.
- Color: three **channels** (red, green, blue). $3 \times 224 \times 224$ = 150,000 values.

---

## Why not a dense network?

- Flattening throws away which pixels are neighbors.
- A 1,000-neuron dense layer on a color image: about 150 million weights.
- An edge means the same thing anywhere; dense layers must relearn it everywhere.

---

## Filters

$$\begin{bmatrix} -1 & 1 & 0 \\ -1 & 1 & 0 \\ -1 & 1 & 0 \end{bmatrix}$$

Multiply by a patch, add up → large where dark meets bright on the right: a vertical edge.

---

## Convolution and feature maps

<img src="/images/ml-conv-filters.png" alt="A digit and two edge feature maps" style="max-width:100%;max-height:360px;object-fit:contain;align-self:center">

In a CNN, the filters are **learned**. 32 filters of $3 \times 3$ = 288 weights, at any image size: **weight sharing**.
