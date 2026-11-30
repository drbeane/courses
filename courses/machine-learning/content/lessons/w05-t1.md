# Week 5: From scores to probabilities

**DSCI 408/508 Machine Learning** · Linear models and evaluation

Logistic regression is a classification method that estimates the probability that an observation belongs to a class. Despite its name, it is used for classification, not regression. This lesson builds the model step by step from a small example.

## An example

Suppose students in a certain field must pass a professional exam, and we want to understand how preparation affects their chances. For six students, we record two features and the result.

| Hours studying alone, $x^{(1)}$ | Hours in a prep seminar, $x^{(2)}$ | Result, $y$ |
|---|---|---|
| 50 | 0 | Fail (0) |
| 55 | 8 | Fail (0) |
| 70 | 18 | Pass (1) |
| 95 | 6 | Fail (0) |
| 100 | 0 | Pass (1) |
| 120 | 12 | Pass (1) |

We would like a model that takes a student's hours and returns $\hat{p}$, an estimate of the probability that the student passes:

$$p = P\left[Y = 1 \mid X^{(1)} = x^{(1)}, X^{(2)} = x^{(2)}\right]$$

## Why not a linear model?

A first idea is to use a linear model, $\hat{p} = b_0 + b_1 x^{(1)} + b_2 x^{(2)}$. The trouble is that a linear expression can take any value. For a student who studied 300 hours, it might return 1.8, and for one who studied 5 hours, it might return −0.4. Neither is a valid probability. We need a way to squeeze any number into the interval from 0 to 1.

## The sigmoid function

The **sigmoid function**, also called the **logistic function**, does exactly this:

$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

![The sigmoid curve rises in an S shape from near 0 on the left, through 0.5 at z equals 0, to near 1 on the right.](/images/ml-sigmoid.png)

Its key properties are listed below.

- Its output is always strictly between 0 and 1.
- It equals 0.5 when $z = 0$.
- Large positive values of $z$ give outputs near 1, and large negative values give outputs near 0.
- It is increasing, so a larger $z$ always means a larger probability.

## The logistic regression model

A **logistic regression** model combines a linear expression with the sigmoid. First, it computes a linear score $z$ from the features. Then it passes $z$ through the sigmoid to get a probability. For our two features,

$$z = b_0 + b_1 x^{(1)} + b_2 x^{(2)}, \qquad \hat{p} = \sigma(z) = \frac{1}{1 + e^{-z}}$$

The score $z$ is sometimes called the **log-odds**, because it equals $\ln\left(\hat{p}/(1-\hat{p})\right)$. Each coefficient therefore describes how a feature shifts the log-odds of the positive class. A positive coefficient means the feature raises the probability, and a negative one means it lowers it.

As an example, suppose a model has $b_0 = -2.4$, $b_1 = 0.016$, and $b_2 = 0.1$. For a student with 120 hours alone and 12 hours in a seminar,

$$z = -2.4 + 0.016(120) + 0.1(12) = 0.72, \qquad \hat{p} = \frac{1}{1 + e^{-0.72}} \approx 0.67$$

so the model estimates a 67% chance that this student passes.

## Decision boundaries

To turn a probability into a class prediction, we usually predict class 1 when $\hat{p} \geq 0.5$ and class 0 otherwise. Since $\sigma(z) = 0.5$ exactly when $z = 0$, the boundary between the two predicted classes is the set of points where

$$b_0 + b_1 x^{(1)} + b_2 x^{(2)} = 0$$

This is the equation of a straight line. So logistic regression always has a linear decision boundary: a line with two features, a plane with three, and a hyperplane with more. This is why it is called a **linear classifier**.

A linear boundary works well when the classes can be separated, more or less, by a straight line. When they cannot, as with the curved "moons" below, logistic regression does the best a straight line can and misclassifies the observations near the curves. Later weeks introduce models that can draw curved boundaries.

![Two interlocking crescent-shaped classes, with a straight logistic regression boundary that cuts through the tips of both crescents.](/images/ml-logistic-boundary.png)

## Key terms

- **Logistic regression**: A classification model that computes a linear score from the features and passes it through the sigmoid function to estimate the probability of the positive class.
- **Sigmoid function**: The function $\sigma(z) = 1/(1 + e^{-z})$, which maps any real number to a value between 0 and 1. It is also called the logistic function.
- **Log-odds**: The logarithm of the odds, $\ln(p/(1-p))$. In logistic regression, the linear score $z$ is the model's estimate of the log-odds.
- **Linear classifier**: A classification model whose decision boundary is a line, plane, or hyperplane.
