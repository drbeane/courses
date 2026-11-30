# Week 14: Neural network architecture

**DSCI 408/508 Machine Learning** · Neural networks

A neural network arranges artificial neurons into layers, with the outputs of each layer feeding the next. This lesson describes that arrangement, how the output layer depends on the task, and how the size of a network affects its flexibility.

## Layers

An **artificial neural network**, or **ANN**, organizes its neurons into a sequence of layers. Data flows through the layers in order, from inputs to outputs.

- The **input layer** holds the feature values of an observation. It performs no calculation and has one node per feature.
- One or more **hidden layers** come next. Each neuron in a hidden layer takes every output of the previous layer as its input, computes a weighted sum plus a bias, and applies an activation function, usually ReLU. They are called "hidden" because their values are never observed directly in the data.
- The **output layer** produces the network's prediction. Its form depends on the task, as described below.

In the networks this week, every neuron in one layer is connected to every neuron in the next. Such layers are called **fully connected** or **dense** layers. Each connection has its own weight, so a dense layer from 8 inputs to 8 neurons has $8 \times 8 = 64$ weights plus 8 biases. A network of this kind is sometimes called a **multilayer perceptron**.

```mermaid
flowchart LR
  x1((x1)) --> h1((h)) & h2((h)) & h3((h))
  x2((x2)) --> h1 & h2 & h3
  h1 --> o1((h)) & o2((h)) & o3((h))
  h2 --> o1 & o2 & o3
  h3 --> o1 & o2 & o3
  o1 --> y((output))
  o2 --> y
  o3 --> y
```

The diagram shows a small network with two inputs, two hidden layers of three neurons each, and one output.

## What hidden layers do

Each hidden layer transforms its inputs into a new set of features. The first hidden layer combines the raw features. The next combines those combinations, and so on. In effect, the network learns its own features, rather than relying on us to create them by hand, as we did with polynomial features in Week 13.

This is the key idea behind **deep learning**, which refers to networks with many hidden layers. Deeper layers can build increasingly abstract features from the simpler ones below them. In image networks, for example, early layers tend to detect edges, while later layers respond to shapes and objects. Week 15 returns to this idea.

## The output layer

The output layer is chosen to match the kind of prediction needed.

- **Regression**: one neuron with no activation, so that it can output any number.
- **Binary classification**: either one neuron with a sigmoid activation, whose output is the probability of the positive class, or two neurons with softmax.
- **Multiclass classification with $M$ classes**: $M$ neurons, one per class, followed by softmax, so that the outputs are probabilities that add up to 1.

In practice, libraries such as PyTorch often leave the softmax out of the network itself and apply it inside the loss function, which is more numerically stable. The final layer's raw outputs, before softmax, are called **logits**.

## Size and flexibility

The **architecture** of a network is its arrangement of layers: how many hidden layers there are, how many neurons each has, and which activation functions they use. The architecture works like a set of hyperparameters that controls the network's flexibility.

- A network with one hidden neuron can draw only very simple boundaries.
- Adding neurons and layers increases flexibility rapidly. A network with two hidden layers of 8 neurons can already draw the curved boundary between the interlocking moons that defeated logistic regression.
- Very large networks can represent almost any pattern, including the noise in their training data, so they can overfit.

![Classification maps for two networks trained on the same interlocking crescents. A network with one hidden neuron draws a nearly straight boundary; a network with two hidden layers of 8 neurons follows the curves.](/images/ml-nn-regions.png)

Choosing an architecture is partly an art. Common practice is to start with a modest network, check whether it underfits or overfits, and adjust. The next lesson describes how networks are trained and the tools used to control overfitting.

## Key terms

- **Artificial neural network (ANN)**: A model made of artificial neurons arranged in layers, with the outputs of each layer serving as inputs to the next.
- **Hidden layer**: A layer of neurons between the input layer and the output layer of a neural network.
- **Dense layer**: A layer in which every neuron receives every output of the previous layer. It is also called a fully connected layer.
- **Deep learning**: Machine learning with neural networks that have many hidden layers, which learn increasingly abstract features of the data.
- **Logits**: The raw outputs of a network's final layer, before softmax or sigmoid turns them into probabilities.
- **Architecture**: The structure of a neural network, including its number of layers, the number of neurons in each, and their activation functions.
