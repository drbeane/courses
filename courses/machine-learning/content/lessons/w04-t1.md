# Week 4: Models, loss functions, and training

**DSCI 408/508 Machine Learning** · Linear models and evaluation

Before looking at specific learning algorithms, it helps to have a general picture of what "learning" means. This lesson introduces model parameters, the hypothesis space, and loss functions, which together describe what a training algorithm actually does.

## Parameters

Most models have internal numbers that are set during training. These are called **parameters**. For example, a linear regression model with one feature has the form

$$\hat{y} = b_0 + b_1 x$$

where $x$ is the feature, $\hat{y}$ (read "y-hat") is the predicted label, and $b_0$ and $b_1$ are parameters. The intercept $b_0$ sets the height of the line, and the slope $b_1$ sets its steepness. Each choice of $b_0$ and $b_1$ gives a different model.

Parameters are different from hyperparameters. Parameters are learned from the data during training. Hyperparameters are chosen by us before training, and they control how the learning happens. A decision tree's split points are parameters, while its maximum depth is a hyperparameter.

## The hypothesis space

Choosing a learning algorithm amounts to choosing a family of models to consider. This family is called the **hypothesis space**. For simple linear regression, the hypothesis space is every straight line, one for each possible pair $(b_0, b_1)$. For a decision tree with a maximum depth of 3, it is every tree of that depth or less.

Training is a search through the hypothesis space for the model that does best on the training data. To carry out that search, we need a precise way to say what "best" means.

## Objective and loss functions

An **objective function** takes a model and a dataset and returns a number that scores how well the model fits the data. If the objective function is defined so that lower scores are better, it is called a **loss function**. Training is then the process of finding the model with the smallest loss on the training data.

For regression, the most common loss is based on errors. For each training observation $i$, the model's **residual**, or error, is the difference between the observed label and the prediction:

$$e_i = y_i - \hat{y}_i$$

A good model has small residuals. Because some residuals are positive and some are negative, we square them before adding them up, which gives the **sum of squared errors**:

$$\text{SSE} = \sum_{i=1}^{n} e_i^2 = \sum_{i=1}^{n} (y_i - \hat{y}_i)^2$$

Dividing by the number of observations $n$ gives the **mean squared error**, $\text{MSE} = \text{SSE}/n$. Minimizing SSE and minimizing MSE lead to the same model, since one is a constant multiple of the other. MSE is more convenient for comparing datasets of different sizes.

Squaring has two effects worth noticing. It makes every error count as positive, and it penalizes large errors much more heavily than small ones. A residual of 4 adds 16 to the loss, while two residuals of 2 add only 8.

## How training finds the best model

Different algorithms search the hypothesis space in different ways.

- For linear regression with squared error, calculus gives a formula for the parameters that minimize the loss exactly. The computer can calculate them directly.
- For logistic regression and neural networks, there is no such formula. Instead, the algorithm starts with some parameter values and repeatedly adjusts them in the direction that reduces the loss. This approach is called **gradient descent**, and we will meet it again in Week 14.
- For decision trees, finding the very best tree is impractical, so the algorithm builds a tree one split at a time, choosing each split to reduce the loss as much as possible at that step. Week 9 explains how.

In every case, the recipe is the same: choose a hypothesis space, choose a loss function, and search for the model with the smallest loss.

## Training loss is not the goal

Minimizing training loss is how a model is fit, but it is not our real goal. What we care about is how the model will do on new data. As Week 3 showed, a model that drives its training loss very low may simply be fitting noise. This is why we choose the hypothesis space and its hyperparameters using validation scores rather than training loss.

## Key terms

- **Parameter**: A number inside a model that is learned from data during training, such as the slope of a regression line.
- **Hypothesis space**: The family of models a learning algorithm considers, such as every straight line or every tree up to a given depth.
- **Objective function**: A function that takes a model and a dataset and returns a score of how well the model fits the data.
- **Loss function**: An objective function for which lower scores are better. Training searches for the model with the smallest loss on the training data.
- **Residual**: The difference between an observed label and a model's prediction for it, $y_i - \hat{y}_i$. It is also called the error.
- **Mean squared error (MSE)**: The average of the squared residuals. It is the most common loss function for regression.
