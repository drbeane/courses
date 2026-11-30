# Week 5: Training with negative log-likelihood

**DSCI 408/508 Machine Learning** · Linear models and evaluation

To train a logistic regression model, we need a loss function that scores how well a set of probability estimates matches the observed classes. This lesson introduces likelihood and negative log-likelihood, the loss used for logistic regression and many other classifiers.

## The probability of the observed class

For each training observation $i$, the model produces $\hat{p}_i$, its estimate of the probability that $y_i = 1$. What we really want to know is how much probability the model gave to the class that actually occurred. Call this $\hat{\pi}_i$:

$$\hat{\pi}_i = \begin{cases} \hat{p}_i & \text{if } y_i = 1 \\ 1 - \hat{p}_i & \text{if } y_i = 0 \end{cases}$$

If a student passed and the model said $\hat{p} = 0.9$, then $\hat{\pi} = 0.9$, which is good. If a student failed and the model said $\hat{p} = 0.9$, then $\hat{\pi} = 0.1$, which is bad. A good model gives high $\hat{\pi}_i$ values across the training set.

## Likelihood

The **likelihood** of a model is the product of these probabilities across all $n$ training observations:

$$L = \hat{\pi}_1 \cdot \hat{\pi}_2 \cdots \hat{\pi}_n = \prod_{i=1}^{n} \hat{\pi}_i$$

If we treat the observations as independent, $L$ is the probability, according to the model, that the labels would come out exactly as they did. A model with a higher likelihood finds the observed data less surprising, so we prefer models with high likelihood. Choosing the parameters that make $L$ as large as possible is called **maximum likelihood estimation**.

## Negative log-likelihood

In practice, we work with a transformed version of likelihood, for two reasons.

- **It is a loss.** We would like a quantity to minimize, consistent with other loss functions.
- **Products of many probabilities become tiny.** With thousands of observations, $L$ can be so small that a computer rounds it to zero, which makes every model look the same.

Taking the logarithm turns the product into a sum, and putting a minus sign in front turns maximization into minimization. The result is the **negative log-likelihood**:

$$\text{NLL} = -\ln L = -\sum_{i=1}^{n} \ln \hat{\pi}_i$$

Because the logarithm is an increasing function, the model with the highest likelihood is also the model with the lowest NLL. NLL is also widely called **log loss** or **cross-entropy loss**, especially in neural networks.

## How NLL scores predictions

Each observation adds $-\ln \hat{\pi}_i$ to the loss. The table below shows how that contribution grows as the probability given to the correct class shrinks.

| Probability given to the observed class, $\hat{\pi}_i$ | Contribution, $-\ln \hat{\pi}_i$ |
|---|---|
| 0.99 | 0.01 |
| 0.9 | 0.11 |
| 0.5 | 0.69 |
| 0.1 | 2.30 |
| 0.01 | 4.61 |

A confident correct prediction costs almost nothing, an unsure prediction costs a moderate amount, and a confident wrong prediction is penalized severely. NLL rewards a model not just for getting classes right, but for being honest about its uncertainty.

## Comparing two models

Consider two candidate models for the exam data, which differ in their coefficients. To compare them, we calculate $\hat{p}_i$ and $\hat{\pi}_i$ for all six students under each model, multiply the $\hat{\pi}_i$ values to get the likelihood, and sum their negative logarithms to get NLL. The model with the lower NLL fits the observed results better, even if both models happen to classify the same number of students correctly. NLL is more informative than accuracy for training, because it registers small improvements in confidence that do not change any class predictions.

## Finding the best model

Unlike linear regression, logistic regression has no formula for the parameters that minimize NLL. Instead, scikit-learn uses an iterative **solver** that starts from some parameter values and adjusts them step by step until the loss stops improving. Occasionally, a solver hits its limit on the number of steps before it finishes and issues a convergence warning. Scaling the features or raising the limit with the `max_iter` argument usually fixes this.

For the exam data, the solver finds the model below, and its decision boundary is the line where $z = 0$:

$$z = -9.26 + 0.092\, x^{(1)} + 0.215\, x^{(2)}$$

One hour in the seminar raises the log-odds of passing a little more than twice as much as one hour studying alone.

## Key terms

- **Likelihood**: The product, over the training observations, of the probabilities a model assigns to the observed labels. Higher likelihood means a better fit.
- **Maximum likelihood estimation**: Choosing a model's parameters to make the likelihood of the observed data as large as possible.
- **Negative log-likelihood (NLL)**: The negative of the logarithm of the likelihood, $-\sum \ln \hat{\pi}_i$. It is the loss function minimized when training logistic regression.
- **Log loss**: Another name for negative log-likelihood, often averaged over the observations. It is also called cross-entropy loss.
- **Solver**: The iterative optimization procedure a model uses to find the parameters that minimize its loss when no formula is available.
