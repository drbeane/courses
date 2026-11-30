# Week 14: In code: neural networks in PyTorch

**DSCI 408/508 Machine Learning** · Neural networks

This lesson builds and trains neural networks with PyTorch, using the `NNet` helper class from the course package to handle the training loop.

## PyTorch

**PyTorch** is a framework for building and training neural networks, developed by researchers at Meta. It is widely used in both research and industry, because it combines strong performance with a style of programming that feels natural in Python. It is already installed in Colab.

```python
import numpy as np
import matplotlib.pyplot as plt
import torch
import torch.nn as nn
from sklearn.datasets import make_moons, make_blobs
from dsci_408.scripts.nnet import NNet
from dsci_408.scripts.snippets import plot_regions
```

The `torch.nn` module, imported as `nn`, provides the building blocks of networks.

## Building a network

The simplest way to define a network in PyTorch is `nn.Sequential`, which lists layers in order.

- `nn.Linear(m, n)` is a dense layer that takes $m$ inputs and has $n$ neurons. It holds an $n \times m$ array of weights and $n$ biases.
- `nn.ReLU()` applies the ReLU activation to every value passing through.

The network below has 2 inputs, two hidden layers of 8 neurons, and an output layer of 2 neurons, one per class.

```python
torch.manual_seed(1)

model_1 = nn.Sequential(
    nn.Linear(2, 8),
    nn.ReLU(),
    nn.Linear(8, 8),
    nn.ReLU(),
    nn.Linear(8, 2)
)
print(model_1)
```

There is no separate input layer. The input size is the first argument of the first `nn.Linear` layer, and each layer's input size must match the previous layer's output size. The final layer outputs logits. The softmax is applied inside the loss function during training, and by `NNet` when it reports probabilities. Setting the seed makes the random initial weights reproducible.

We can look at the weights with `named_parameters()`.

```python
for name, p in model_1.named_parameters():
    print(name, tuple(p.shape))
```

## The NNet wrapper

Training a PyTorch model normally takes a loop of a dozen or so lines: split off validation data, divide it into batches, calculate the loss, run backpropagation, update the weights, and record the results. The course's `NNet` class wraps all of this, and gives the network scikit-learn-style `predict()` and `predict_proba()` methods.

```python
nnet_1 = NNet(model_1)
```

The underlying PyTorch model is available as `nnet_1.model`.

## Training

The `train_model()` method trains the network. Its main arguments are listed below.

- `X` and `y`: the features and labels.
- `epochs`: the number of passes through the training data.
- `batch_size`: the number of observations in each batch.
- `lr`: the learning rate.
- `val_split`: the fraction of the data held back for validation.
- `updates`: how often, in epochs, to print progress.
- `seed`: a random seed for reproducibility.

```python
X1, y1 = make_moons(500, noise=0.25, random_state=1)
nnet_1.train_model(X1, y1, epochs=3000, batch_size=512, lr=0.0001,
                   val_split=0.2, updates=500, seed=1)
nnet_1.training_curves()
```

The training curves show the loss and accuracy on the training and validation data after each epoch. Calling `train_model()` again continues from where training stopped, which is useful when the curves show that the network is still improving.

```python
nnet_1.train_model(X1, y1, epochs=12_000, batch_size=512, lr=0.0001,
                   val_split=0.2, updates=2000, seed=1)
nnet_1.training_curves()
plot_regions(nnet_1, X1, y1, num_ticks=200)
```

## Predictions

```python
X_new = [[0, 0], [0, 0.5], [0, 1.5]]
print(nnet_1.predict_proba(X_new).round(3))
print(nnet_1.predict(X_new))
```

Each row of `predict_proba()` holds the probabilities of the two classes, and `predict()` returns the more likely class.

## A larger network

A much larger network has far more flexibility. Watch the training curves for signs of overfitting: a widening gap between training and validation loss.

```python
torch.manual_seed(1)
model_2 = nn.Sequential(
    nn.Linear(2, 128), nn.ReLU(),
    nn.Linear(128, 256), nn.ReLU(),
    nn.Linear(256, 2)
)
nnet_2 = NNet(model_2)
nnet_2.train_model(X1, y1, epochs=15_000, batch_size=512, lr=0.0001,
                   val_split=0.2, updates=3000, seed=1)
nnet_2.training_curves()
plot_regions(nnet_2, X1, y1, num_ticks=200)
```

## Multiclass classification

For $M$ classes, the output layer has $M$ neurons. The dataset below has four classes.

```python
X2, y2 = make_blobs(1200, n_features=2, centers=8, cluster_std=2, random_state=1)
y2 = y2 % 4

torch.manual_seed(1)
model_3 = nn.Sequential(
    nn.Linear(2, 128), nn.ReLU(),
    nn.Linear(128, 64), nn.ReLU(),
    nn.Linear(64, 4)
)
nnet_3 = NNet(model_3)
nnet_3.train_model(X2, y2, epochs=2000, batch_size=512, lr=0.0001,
                   val_split=0.2, updates=500, seed=1)
nnet_3.training_curves()
print(nnet_3.predict_proba([[-10, 10], [0, 5]]).round(3))
```

Each row of probabilities now has four entries, which add up to 1.

> **Instructor note**: The old Lesson 19 imported `NNet` from `dsci_408.scripts.nnet` and Lesson 21 from `dsci_408.scripts.nnet_new`. This lesson and Week 15 use `nnet`; confirm which module is current and whether `plot_regions()` needs `keras=False` for `NNet` models.

## Key terms

- **PyTorch**: A Python framework for building and training neural networks.
- **nn.Sequential**: A PyTorch class that builds a network from a list of layers applied in order.
- **nn.Linear**: A PyTorch dense layer. `nn.Linear(m, n)` takes $m$ inputs and has $n$ neurons.
