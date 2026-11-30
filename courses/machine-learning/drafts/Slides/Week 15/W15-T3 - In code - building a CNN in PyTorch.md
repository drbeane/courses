---
marp: true
title: "Week 15: In code: building a CNN in PyTorch"
paginate: true
---

# In code: building a CNN in PyTorch
### Week 15 · Lesson 3
DSCI 408/508 Machine Learning

---

## Shapes

```python
X_flat = mnist.data.sample(frac=1, random_state=1).values / 255  # (70000, 784)
X = X_flat.reshape(70000, 1, 28, 28)      # (images, channels, h, w)
```

---

## The CNN

```python
cnn_model = nn.Sequential(
    nn.Conv2d(1, 32, 3, 1, padding='same'), nn.ReLU(),
    nn.Conv2d(32, 64, 3, 1, padding='same'), nn.ReLU(),
    nn.MaxPool2d(2),
    nn.Flatten(),
    nn.Linear(14 * 14 * 64, 128), nn.ReLU(),
    nn.Linear(128, 10)
)
```

$28 \to 28 \to 14$; $14 \times 14 \times 64 = 12{,}544$ inputs to the dense layer.

---

## Evaluate on the test set

- Compare CNN and dense-network test accuracy.
- Confusion matrix: which digits are still mixed up?
- Look at the mistakes. Many are hard for people too.

Use a GPU: **Runtime > Change runtime type**.
