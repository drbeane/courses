# Week 15: In code: building a CNN in PyTorch

**DSCI 408/508 Machine Learning** · Neural networks

This lesson trains a dense network and a convolutional network on the MNIST handwritten digits, and compares how well they do. Training the CNN is much faster on a GPU. In Colab, choose **Runtime > Change runtime type** and select a GPU before running it.

## Setup and data

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import torch
import torch.nn as nn
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report
from dsci_408.scripts.nnet import NNet
```

The `fetch_openml()` function downloads MNIST. Each row of its data is one image, flattened into 784 pixel values. We shuffle the rows and scale the pixels to the range 0 to 1.

```python
mnist = fetch_openml('mnist_784', parser='auto')
X_flat = mnist.data.sample(frac=1, random_state=1).values / 255
y = mnist.target.sample(frac=1, random_state=1).values.astype(int)
print(X_flat.shape, y.shape)
```

```text
(70000, 784) (70000,)
```

A convolutional layer needs each image as a grid, with a channel dimension first. PyTorch expects the shape (images, channels, height, width).

```python
X = X_flat.reshape(70000, 1, 28, 28)
plt.imshow(X[0, 0], cmap='binary'); plt.title(y[0]); plt.axis('off'); plt.show()
```

We hold back 10% of the images as a test set.

```python
X_train, X_test, Xf_train, Xf_test, y_train, y_test = train_test_split(
    X, X_flat, y, test_size=0.1, random_state=42)
```

## A dense network for comparison

```python
torch.manual_seed(1)
ann = NNet(nn.Sequential(
    nn.Linear(784, 256), nn.ReLU(),
    nn.Linear(256, 128), nn.ReLU(),
    nn.Linear(128, 10)
))
ann.train_model(Xf_train, y_train, epochs=20, batch_size=512, lr=0.0001,
                val_split=0.2, updates=5, seed=1)
ann.training_curves()
```

## The CNN

PyTorch provides a class for each new kind of layer.

- `nn.Conv2d(in_channels, filters, size, stride, padding)` is a convolutional layer. For grayscale images, `in_channels` is 1. Setting `padding='same'` keeps the height and width unchanged.
- `nn.MaxPool2d(2)` is a max pooling layer with a $2 \times 2$ window.
- `nn.Flatten()` reshapes the feature maps into a list.

```python
torch.manual_seed(1)
cnn_model = nn.Sequential(
    nn.Conv2d(1, 32, 3, 1, padding='same'), nn.ReLU(),
    nn.Conv2d(32, 64, 3, 1, padding='same'), nn.ReLU(),
    nn.MaxPool2d(2),
    nn.Flatten(),
    nn.Linear(14 * 14 * 64, 128), nn.ReLU(),
    nn.Linear(128, 10)
)
```

The size of the first dense layer follows from the shapes. The two convolutional layers keep each map at $28 \times 28$, the pooling layer halves it to $14 \times 14$, and there are 64 feature maps, so flattening gives $14 \times 14 \times 64 = 12{,}544$ values.

```python
cnn = NNet(cnn_model)
cnn.train_model(X_train, y_train, epochs=20, batch_size=512, lr=0.0005,
                val_split=0.2, updates=5, seed=1)
cnn.training_curves()
```

## Evaluating on the test set

```python
test_pred = cnn.predict(X_test)
print('CNN test accuracy:', np.mean(test_pred == y_test))
print('ANN test accuracy:', np.mean(ann.predict(Xf_test) == y_test))
print(classification_report(y_test, test_pred))
pd.DataFrame(confusion_matrix(y_test, test_pred))
```

The CNN typically makes noticeably fewer errors than the dense network. The confusion matrix shows which digits it still mixes up, such as 4 and 9, or 3 and 5.

## Looking at the mistakes

The images the model gets wrong are often genuinely hard to read. The code below shows 40 of them, with the true label in blue and the prediction in red.

```python
wrong = np.flatnonzero(test_pred != y_test)
sel = np.random.default_rng(1).choice(wrong, size=min(40, len(wrong)), replace=False)

plt.figure(figsize=[12, 8])
for i, j in enumerate(sel):
    plt.subplot(5, 8, i + 1)
    plt.imshow(X_test[j, 0], cmap='binary')
    plt.text(-1, 10, str(y_test[j]), fontsize=16, color='b')
    plt.text(-1, 18, str(test_pred[j]), fontsize=16, color='r')
    plt.axis('off')
plt.show()
```

## Key terms

- **nn.Conv2d**: The PyTorch class for a two-dimensional convolutional layer.
- **nn.MaxPool2d**: The PyTorch class for a two-dimensional max pooling layer.
- **nn.Flatten**: The PyTorch class for a layer that reshapes its input into a single list of values per observation.
- **GPU**: A graphics processing unit, a processor that performs many calculations in parallel and greatly speeds up neural network training.
