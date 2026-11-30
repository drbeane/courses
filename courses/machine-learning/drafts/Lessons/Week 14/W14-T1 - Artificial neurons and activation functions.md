# Week 14: Artificial neurons and activation functions

**DSCI 408/508 Machine Learning** · Neural networks

Neural networks are built from simple units called artificial neurons. This lesson describes what an artificial neuron computes, the activation functions that give it its power, and how a single neuron relates to logistic regression.

## Biological inspiration

**Neurons** are the nerve cells that make up the brain and nervous system. A neuron receives signals from other neurons through its branching dendrites. If the combined incoming signal is strong enough, the neuron "fires," sending its own signal along its axon to the neurons it connects to. Thoughts, memories, and sensations are represented by patterns of neurons firing together.

**Artificial neural networks** are a class of machine learning models loosely inspired by this structure. The resemblance is mostly a metaphor. Artificial neurons are simple mathematical functions, and modern networks are designed for computational convenience rather than biological realism. Still, the basic picture of many simple units, each combining its inputs and passing a signal along, carries over.

## The artificial neuron

An **artificial neuron** takes some number of inputs $x_1, x_2, \ldots, x_m$ and produces one output in two steps.

1. It computes a weighted sum of its inputs and adds a constant, called the **bias**:
$$z = w_1 x_1 + w_2 x_2 + \cdots + w_m x_m + b$$
2. It applies a single-variable function $g$, called the **activation function**, to the result:
$$a = g(z)$$

The **weights** $w_1, \ldots, w_m$ and the bias $b$ are the neuron's parameters, learned during training. The weighted sum measures how strongly the inputs, taken together, point in a particular direction. The activation function then decides how the neuron responds. Loosely, it decides whether the neuron fires and how strong its signal should be.

## A familiar special case

If the activation function is the sigmoid, $g(z) = 1/(1 + e^{-z})$, then a single neuron computes exactly the logistic regression model from Week 5. The weights play the role of the coefficients, and the bias plays the role of the intercept. So logistic regression can be thought of as the simplest possible neural network, with one neuron.

A neural network gains its power by connecting many neurons, so that the outputs of some become the inputs of others. The next lesson describes how they are arranged.

## Activation functions

Activation functions are almost always **nonlinear**. This is essential. If every neuron in a network used a linear activation, the whole network, no matter how large, would reduce to a single linear function of its inputs, and it could draw only straight boundaries. Nonlinear activations are what allow a network to represent curves and complex patterns.

Two activation functions are especially important.

$$\sigma(z) = \frac{1}{1 + e^{-z}} \qquad \text{ReLU}(z) = \max(0, z)$$

![Two graphs. The sigmoid rises in an S shape from 0 to 1. ReLU is flat at zero for negative inputs and rises in a straight line for positive inputs.](/images/ml-activations.png)

- The **sigmoid** squeezes any input into the interval from 0 to 1. It was the standard choice in early neural networks, and it is still used for the output of a binary classifier, where the output is read as a probability.
- The **ReLU**, short for rectified linear unit, outputs 0 for negative inputs and passes positive inputs through unchanged. It is the most common choice for the hidden neurons inside modern networks.

ReLU is popular for practical reasons. It is very fast to compute, and it helps deep networks train well. For large positive or negative inputs, the sigmoid's curve becomes almost flat, so its output barely responds to changes in its input, which slows learning in deep networks. ReLU stays responsive for every positive input.

Other activation functions exist, such as the hyperbolic tangent and several variants of ReLU, but the sigmoid and ReLU, together with the softmax function from Week 5 for multiclass outputs, cover nearly everything in this course.

## Key terms

- **Artificial neuron**: A function that computes a weighted sum of its inputs, adds a bias, and applies an activation function to produce one output.
- **Weight**: A parameter that multiplies one input to an artificial neuron. Weights are learned during training.
- **Bias**: A constant added to an artificial neuron's weighted sum, which plays the role of an intercept. It is learned during training.
- **Activation function**: The nonlinear function an artificial neuron applies to its weighted sum, such as the sigmoid or ReLU.
- **ReLU**: The rectified linear unit, $\max(0, z)$, the most common activation function for hidden neurons.
