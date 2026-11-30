---
marp: true
title: "Week 14: In code: neural networks in PyTorch"
paginate: true
---

# In code: neural networks in PyTorch
### Week 14 · Lesson 4
DSCI 408/508 Machine Learning

---

## Building a network

```python
torch.manual_seed(1)
model_1 = nn.Sequential(
    nn.Linear(2, 8), nn.ReLU(),
    nn.Linear(8, 8), nn.ReLU(),
    nn.Linear(8, 2)
)
```

Each layer's input size matches the previous layer's output size.

---

## Training with NNet

```python
nnet_1 = NNet(model_1)
nnet_1.train_model(X1, y1, epochs=3000, batch_size=512, lr=0.0001,
                   val_split=0.2, updates=500, seed=1)
nnet_1.training_curves()
```

Calling `train_model()` again continues training.

---

## Predictions

```python
nnet_1.predict_proba([[0, 0], [0, 0.5], [0, 1.5]])
nnet_1.predict([[0, 0], [0, 0.5], [0, 1.5]])
```

For $M$ classes: $M$ output neurons, and each row of probabilities sums to 1.
