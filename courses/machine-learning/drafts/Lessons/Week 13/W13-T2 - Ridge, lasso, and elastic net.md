# Week 13: Ridge, lasso, and elastic net

**DSCI 408/508 Machine Learning** · More models and regularization

Regularized linear models add a penalty on the size of the coefficients to the usual loss. This lesson introduces the two standard penalties, L2 and L1, explains how they behave differently, and shows how the same idea applies to logistic regression.

## Ridge regression

**Ridge regression**, also called **L2 regularization**, adds the sum of the squared coefficients to the mean squared error:

$$\text{Loss}_{L2} = \text{MSE} + \alpha \sum_{j=1}^{p} \beta_j^2$$

The **regularization parameter** $\alpha$ sets the weight of the penalty. It is a hyperparameter, chosen by cross-validation.

- With $\alpha = 0$, there is no penalty, and the model is ordinary linear regression.
- As $\alpha$ grows, large coefficients become more expensive, so the fitted coefficients shrink toward zero, and the model becomes less flexible.
- With a very large $\alpha$, every coefficient is close to zero, and the model predicts nearly the mean label for everyone, which underfits.

The penalty does not apply to the intercept $\beta_0$, since shrinking it would simply shift every prediction.

For the degree-11 polynomial example in the previous lesson, the unregularized model's coefficients ranged into the hundreds. A ridge model with a tuned $\alpha$ has coefficients all smaller than about 1.1 in absolute value, and its CV $r^2$ improves from 0.67 to 0.73.

## Lasso regression

**Lasso regression**, also called **L1 regularization**, penalizes the sum of the absolute values of the coefficients instead:

$$\text{Loss}_{L1} = \text{MSE} + \alpha \sum_{j=1}^{p} |\beta_j|$$

This looks like a small change, but it has an important consequence. As $\alpha$ grows, lasso tends to set some coefficients to exactly zero, which removes those features from the model entirely. Ridge only shrinks coefficients toward zero and rarely makes any of them exactly zero.

So lasso performs **feature selection** automatically. For the degree-11 example, a tuned lasso model keeps only a handful of nonzero coefficients, mostly on the odd powers that match the shape of the true curve.

The figure below shows how the coefficients change as $\alpha$ increases. Ridge coefficients shrink smoothly together. Lasso coefficients drop to zero one by one.

![Two panels of coefficient paths as alpha increases. In the ridge panel, all coefficients shrink smoothly toward zero. In the lasso panel, coefficients hit exactly zero one after another.](/images/ml-regularization-paths.png)

## Choosing between them

The guidelines below summarize when each penalty tends to fit best.

- **Ridge** works well when many features each contribute a little. It also handles groups of correlated features gracefully, by spreading their effect across them.
- **Lasso** works well when only a few features really matter, and it produces simpler models that are easier to interpret.
- **Elastic net** combines the two penalties, with a mixing parameter that sets the balance between L1 and L2. It keeps lasso's ability to drop features while behaving more stably with correlated features.

When in doubt, the choice can be tuned like any other hyperparameter.

## Scale before regularizing

The penalty depends on the size of each coefficient, and a coefficient's size depends on its feature's units. Without scaling, a feature measured in millimeters would have a much smaller coefficient, and pay a much smaller penalty, than the same feature measured in meters. Features should therefore be standardized before fitting a regularized model, so that the penalty treats them all alike.

## Regularized logistic regression

The same penalties can be added to logistic regression, with negative log-likelihood in place of MSE:

$$\text{Loss}_{L2} = \text{NLL} + \alpha \sum \beta_j^2, \qquad \text{Loss}_{L1} = \text{NLL} + \alpha \sum |\beta_j|$$

Scikit-learn's `LogisticRegression` has two arguments for this, which work in a way that is easy to get backward.

- **`penalty`** chooses the kind of penalty: `'l2'`, the default, `'l1'`, `'elasticnet'`, or `None`.
- **`C`** sets its strength as the *inverse* of $\alpha$, so $C = 1/\alpha$. Small values of `C` mean strong regularization, and large values mean weak regularization. The default is $C = 1$.

This means that `LogisticRegression` is regularized by default. Earlier lessons set `penalty=None` to fit the plain model.

## Key terms

- **Ridge regression**: Linear regression with an L2 penalty, the sum of squared coefficients, added to the loss. It shrinks coefficients toward zero.
- **Lasso regression**: Linear regression with an L1 penalty, the sum of absolute values of the coefficients, added to the loss. It can set coefficients to exactly zero.
- **Elastic net**: A regularized model whose penalty is a mix of the L1 and L2 penalties.
- **Regularization parameter**: The hyperparameter, written $\alpha$, that sets the weight of the penalty in a regularized model. In scikit-learn's `LogisticRegression`, the parameter `C` is its inverse.
