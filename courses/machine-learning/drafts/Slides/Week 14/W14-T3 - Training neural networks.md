---
marp: true
title: "Week 14: Training neural networks"
paginate: true
---

# Training neural networks
### Week 14 · Lesson 3
DSCI 408/508 Machine Learning

---

## Gradient descent

$$w \leftarrow w - \eta \cdot \frac{\partial \, \text{Loss}}{\partial w}$$

- Step downhill on the loss, repeatedly.
- **Backpropagation** computes every gradient; PyTorch does it for you.
- Loss: MSE for regression, cross-entropy for classification.

---

## The learning rate

- Too small: painfully slow.
- Too large: overshoots, bounces, or diverges.
- **Adam** adapts step sizes, but the base rate still matters.

---

## Batches and epochs

- **Batch**: a small random subset used for one update.
- **Epoch**: one full pass through the training data.
- 10,000 observations, batch size 500 → 20 steps per epoch.

---

## Training curves

| What you see | What it means |
|---|---|
| Both losses falling | Still learning |
| Training falls, validation rises | Overfitting |
| Both stay high | Too small, or bad learning rate |

Remedies: early stopping, smaller network, weight decay, dropout, more data.
