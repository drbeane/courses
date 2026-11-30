# Week 14: Training neural networks

**DSCI 408/508 Machine Learning** · Neural networks

A neural network can have thousands or millions of weights, and there is no formula for the best ones. This lesson describes how networks are trained by gradient descent, the vocabulary of epochs, batches, and learning rates, and how to watch for overfitting during training.

## Loss functions for networks

Training a network follows the same recipe as every other model: choose a loss function, and search for the weights that make it small. The loss functions are familiar.

- For regression, the usual loss is **mean squared error**.
- For classification, the usual loss is **cross-entropy**, which is another name for the negative log-likelihood from Week 5. It is calculated from the probabilities the network gives to the correct classes.

## Gradient descent

The search uses **gradient descent**. Imagine standing on a hilly landscape in fog, trying to reach the lowest valley. You cannot see far, but you can feel which way the ground slopes under your feet. A sensible strategy is to take a step downhill, check the slope again, and repeat.

In gradient descent, the landscape is the loss, and the position is the current set of weights. The **gradient** is the direction in which the loss increases fastest, so each step moves the weights a small amount in the opposite direction:

$$w \leftarrow w - \eta \cdot \frac{\partial \, \text{Loss}}{\partial w}$$

The constant $\eta$ is the **learning rate**, which sets the size of each step.

The gradient of the loss with respect to every weight in the network is calculated efficiently by an algorithm called **backpropagation**, which works backward from the output layer using the chain rule from calculus. Libraries such as PyTorch carry out backpropagation automatically.

## The learning rate

The learning rate is often the most important training setting.

- If it is **too small**, each step barely moves the weights, and training is very slow.
- If it is **too large**, steps can overshoot the valley, and the loss can bounce around or even grow.

Modern training usually uses an improved version of gradient descent, such as the **Adam** optimizer, which adapts the step size for each weight automatically. Even so, the base learning rate still matters and is often tuned.

## Batches and epochs

Calculating the gradient over the entire training set for every step is slow when the dataset is large. Instead, training uses small random subsets called **batches**, also called mini-batches. Each step calculates the gradient on one batch and updates the weights. This is called **stochastic gradient descent**. Each step is a little noisy, but there are many more of them, and the noise can even help training avoid poor solutions.

One full pass through the training data is called an **epoch**. With 10,000 training observations and a batch size of 500, one epoch consists of 20 steps. Networks are usually trained for many epochs.

## Watching for overfitting

Because networks are so flexible, they can overfit if trained too long. The standard practice is to hold back a **validation set** and record both the training loss and the validation loss after each epoch. Plotting both gives **training curves**, which show how training is going.

- If both losses are still falling, the network is still learning, and more epochs may help.
- If the training loss keeps falling but the validation loss levels off and starts to rise, the network has begun to overfit.
- If both losses stay high, the network may be too small, or the learning rate may be poorly chosen.

The tools below are the most common ways to control overfitting in neural networks.

- **Early stopping**: Stop training when the validation loss stops improving.
- **A smaller network**: Fewer neurons or layers means less flexibility.
- **Weight decay**: An L2 penalty on the weights, just like ridge regression.
- **Dropout**: During training, randomly switch off a fraction of the neurons at each step, so that the network cannot rely too heavily on any one of them.
- **More data**: Often the most effective remedy, when it is available.

## Training is random

Training a network involves randomness: the initial weights are random, and so is the order of the batches. Two training runs can give somewhat different networks. Setting a random seed makes results reproducible, which is important when comparing architectures or settings.

## Key terms

- **Gradient descent**: An optimization method that repeatedly moves the parameters a small step in the direction that decreases the loss most quickly.
- **Backpropagation**: The algorithm that calculates the gradient of the loss with respect to every weight in a neural network, working backward from the output.
- **Batch**: A small random subset of the training data used to calculate the gradient for one update step. It is also called a mini-batch.
- **Epoch**: One complete pass through the training data during training.
- **Training curves**: Plots of the training loss and validation loss, or accuracy, after each epoch, used to monitor learning and detect overfitting.
- **Dropout**: A regularization technique that randomly switches off a fraction of a network's neurons at each training step.
