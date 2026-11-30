# Week 4: Multiple linear regression

**DSCI 408/508 Machine Learning** · Linear models and evaluation

Most labels depend on more than one thing. Multiple linear regression extends the straight-line model to any number of features. This lesson describes the model, how to read its coefficients, and why scaling the features helps.

## The model

With $p$ features $x^{(1)}, x^{(2)}, \ldots, x^{(p)}$, a multiple linear regression model has the form

$$\hat{y} = \hat{\beta}_0 + \hat{\beta}_1 x^{(1)} + \hat{\beta}_2 x^{(2)} + \cdots + \hat{\beta}_p x^{(p)}$$

There is one **coefficient** $\hat{\beta}_j$ for each feature, plus the intercept $\hat{\beta}_0$. Training works exactly as before. The algorithm chooses the coefficients that minimize the sum of squared errors, and there is still a formula for the answer. With two features, the model is a flat plane rather than a line. With more, it is a "hyperplane" that we cannot draw, but the idea is the same.

## Reading the coefficients

Each coefficient describes the effect of its feature while the other features are held fixed. For example, suppose we predict a child's adult height from the father's height, the mother's height, and the child's sex. If the coefficient on the father's height is 0.4, then among children of the same sex with mothers of the same height, each extra inch of the father's height adds about 0.4 inches to the prediction.

This "holding the others fixed" interpretation is powerful, but it calls for some care. When two features are strongly related to each other, such as a house's square footage and its number of rooms, the model can split their combined effect between them in unstable ways, and the individual coefficients may be hard to interpret.

## Categorical features with two levels

A linear model needs numbers as inputs. A feature with two categories, such as sex recorded as "F" or "M," can be turned into a single number by coding one category as 0 and the other as 1. Its coefficient is then the predicted difference between the two groups, with the other features held fixed. Features with more than two categories need a different approach, called one-hot encoding, which Week 7 covers.

## Scaling and feature importance

The size of a coefficient depends on the units of its feature. If a feature is measured in inches, its coefficient will be 12 times as large as if the same feature were measured in feet. This makes raw coefficients a poor guide to which features matter most.

A common fix is to **standardize** each feature before training, by subtracting its mean and dividing by its standard deviation. Every standardized feature then has a mean of 0 and a standard deviation of 1. The coefficients now describe the change in the prediction for a one-standard-deviation increase in each feature, so they are on a common scale. The absolute values of standardized coefficients give a simple, rough measure of **feature importance**.

Scaling does not change the predictions of an ordinary linear regression model or its $r^2$. It only changes how the coefficients are expressed. For some other algorithms, including regularized models in Week 13 and distance-based models in Week 12, scaling does change the predictions, and it is often essential.

## Transforming features and labels

A linear model can only represent straight-line relationships, but we can often make a curved relationship straight by transforming the data first. For example, the price of a diamond grows much faster than linearly with its weight in carats, but the logarithm of price is close to a straight-line function of the logarithm of carats. Fitting a linear model to the logged values, and then exponentiating its predictions, often works much better than fitting the raw values. Lab 2 uses this approach.

## Strengths and limits

Linear regression has lasted for over a century because it is fast, has no hyperparameters, and produces a model that is easy to read. Its main limitation is the one its name suggests. Unless we transform the features, it can capture only linear relationships and cannot discover interactions between features by itself. More flexible models, such as trees and neural networks, can capture these patterns, but usually at the cost of being harder to interpret.

## Key terms

- **Multiple linear regression**: A regression model that predicts the label as an intercept plus a weighted sum of several features.
- **Coefficient**: In a linear model, the weight multiplying a feature. It gives the predicted change in the label for a one-unit increase in that feature, with the other features held fixed.
- **Standardization**: Rescaling a feature by subtracting its mean and dividing by its standard deviation, so that it has a mean of 0 and a standard deviation of 1.
- **Feature importance**: A measure of how much each feature contributes to a model's predictions. For a linear model with standardized features, the absolute value of each coefficient gives a rough measure.
