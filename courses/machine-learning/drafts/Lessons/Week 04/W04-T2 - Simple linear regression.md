# Week 4: Simple linear regression

**DSCI 408/508 Machine Learning** · Linear models and evaluation

Simple linear regression predicts a number from a single feature by fitting a straight line. It is the oldest learning algorithm in this course, and many later methods build on its ideas.

## The model

In a simple linear regression task, we have one feature $x$ and a continuous label $y$. We assume the model has the form

$$\hat{y} = \hat{\beta}_0 + \hat{\beta}_1 x$$

where $\hat{\beta}_0$ is the intercept and $\hat{\beta}_1$ is the slope. The hats indicate that these are the best values found from the training data, as opposed to any line we might try.

The slope has a direct interpretation. It is the predicted change in $y$ for each increase of one unit in $x$. For example, if a model predicting a child's adult height from their parents' average height has a slope of 0.7, then each extra inch of parental height adds about 0.7 inches to the prediction.

## Least squares

The training algorithm chooses the line that minimizes the sum of squared errors,

$$\text{SSE} = \sum_{i=1}^{n} \left(y_i - b_0 - b_1 x_i\right)^2$$

over all possible intercepts $b_0$ and slopes $b_1$. The resulting line is called the **least squares line**. In the figure below, the dotted segments are the residuals, and the least squares line makes the total of their squares as small as possible.

![Twelve points with a fitted line through them. Dotted vertical segments connect each point to the line, showing its residual.](/images/ml-residuals.png)

Because SSE is a quadratic expression in $b_0$ and $b_1$, it has a single lowest point, and calculus gives a formula for it. The slope and intercept are

$$\hat{\beta}_1 = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}, \qquad \hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x}$$

where $\bar{x}$ and $\bar{y}$ are the means of the feature and the label. You will not need to compute these by hand, but the second formula shows a useful fact: the least squares line always passes through the point $(\bar{x}, \bar{y})$.

## Measuring fit with $r^2$

SSE is what training minimizes, but its size depends on the units of the label and the number of observations, so it is hard to interpret on its own. The **coefficient of determination**, written $r^2$, puts the fit on a common scale. It compares the model's SSE with the **total sum of squares**, which measures how far the labels are from their mean:

$$\text{SST} = \sum (y_i - \bar{y})^2, \qquad r^2 = 1 - \frac{\text{SSE}}{\text{SST}}$$

SST is the SSE of the simplest possible model, a flat line that always predicts $\bar{y}$. So $r^2$ measures how much better the regression line does than that baseline.

- On the training data, $r^2$ falls between 0 and 1. A value near 1 means the line explains most of the variation in the label, and a value near 0 means it explains very little.
- $r^2$ can be read as the proportion of the variance in the label that the model accounts for. An $r^2$ of 0.25 means the model accounts for about a quarter of the variation.
- On new data, such as a validation fold, $r^2$ can be negative. That happens when the model predicts worse than simply guessing the mean.

Since SST is fixed for a given dataset, minimizing SSE is the same as maximizing training $r^2$. In scikit-learn, the `score()` method of a regression model returns $r^2$, and `cross_val_score()` reports it by default.

## Example: heights of parents and children

In the 1880s, Francis Galton collected the heights of adult children and their parents. If we predict a child's height from the average height of the two parents, the least squares line has a positive slope, as expected: taller parents tend to have taller children. But the slope is less than 1, so very tall parents tend to have children who are tall but not quite as tall, and very short parents tend to have children who are short but not quite as short. Galton called this "regression toward mediocrity," which is where the word "regression" comes from.

The model's $r^2$ is modest, because a child's height also depends heavily on sex and on many factors not in the data. Next lesson, we will add more features to improve it.

## Key terms

- **Simple linear regression**: A regression model that predicts the label from a single feature using a straight line, $\hat{y} = \hat{\beta}_0 + \hat{\beta}_1 x$.
- **Least squares line**: The line that minimizes the sum of squared residuals for a dataset.
- **Slope**: In a linear model, the predicted change in the label for each one-unit increase in a feature.
- **Coefficient of determination**: A score, written $r^2$, equal to $1 - \text{SSE}/\text{SST}$, that measures the proportion of the variation in the label accounted for by a regression model.
- **Total sum of squares (SST)**: The sum of squared differences between each label and the mean label. It is the SSE of a model that always predicts the mean.
