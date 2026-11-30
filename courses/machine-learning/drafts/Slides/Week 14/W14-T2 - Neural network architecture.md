---
marp: true
title: "Week 14: Neural network architecture"
paginate: true
---

# Neural network architecture
### Week 14 · Lesson 2
DSCI 408/508 Machine Learning

---

## Layers

- **Input layer**: one node per feature.
- **Hidden layers**: weighted sum, bias, ReLU.
- **Output layer**: the prediction.
- **Dense** layers connect every neuron to every neuron in the next layer: 8 → 8 is 64 weights + 8 biases.

---

## Hidden layers learn features

- Each layer builds new features from the previous layer's.
- **Deep learning**: many hidden layers, increasingly abstract features.
- Images: edges → shapes → objects (Week 15).

---

## The output layer

| Task | Output layer |
|---|---|
| Regression | 1 neuron, no activation |
| Binary classification | 1 sigmoid neuron, or 2 with softmax |
| $M$ classes | $M$ neurons with softmax |

Raw outputs before softmax are **logits**.

---

## Size and flexibility

<img src="/images/ml-nn-regions.png" alt="One hidden neuron versus two layers of 8" style="max-width:100%;max-height:360px;object-fit:contain;align-self:center">

Start modest; check for under- or overfitting; adjust.
