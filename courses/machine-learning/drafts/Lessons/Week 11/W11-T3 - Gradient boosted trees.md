# Week 11: Gradient boosted trees

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

Gradient boosted trees build an ensemble one tree at a time, with each new tree trained to correct the mistakes of the trees before it. Implementations such as XGBoost and LightGBM are among the most accurate methods available for tabular data. This lesson explains the idea for regression, where it is easiest to see.

## Fixing mistakes in sequence

A random forest trains its trees independently and in parallel. **Gradient boosting** trains them in sequence. Each new tree does not try to predict the label directly. Instead, it tries to predict the error that remains after all of the earlier trees.

For a regression task, the procedure is as follows.

1. Start with a simple base prediction for every observation, usually the mean label $\bar{y}$.
2. Calculate the residuals, $y_i - \hat{y}_i$, for the current predictions.
3. Train a small decision tree to predict those residuals from the features.
4. Add a fraction $\alpha$ of the tree's predictions to the current predictions. The fraction $\alpha$ is called the **learning rate**.
5. Repeat steps 2 to 4 for a fixed number of trees.

After $N$ trees, the model is

$$\hat{y} = \bar{y} + \alpha T_1(x) + \alpha T_2(x) + \cdots + \alpha T_N(x)$$

where $T_k(x)$ is the $k$-th tree's estimate of the remaining error. Each tree nudges the predictions a little closer to the labels. The figure below shows the model after 1, 5, and 50 shallow trees.

![Three panels showing a boosted model fit to curved data. After 1 tree, the fit is a few flat steps; after 5, it roughly follows the curve; after 50, it tracks the points closely.](/images/ml-boosting-steps.png)

The name "gradient" comes from a more general version of the procedure. For squared error, the residuals are the direction in which the loss decreases fastest, which is called its gradient. Other loss functions, such as negative log-likelihood for classification, use their own gradients in place of the residuals, but the idea is the same.

## Small trees and small steps

Boosting usually uses shallow trees, often of depth 2 to 6. Each tree is a weak, high-bias model on its own, but adding many of them in sequence reduces the bias step by step. This is the opposite of a random forest, which averages strong, high-variance trees.

The learning rate controls how far each tree moves the predictions. A small learning rate, such as 0.05, means each tree corrects only a small part of the remaining error. This needs more trees, but it usually generalizes better, because no single tree can push the model too far toward the noise in the data.

## Overfitting and the number of trees

Unlike a random forest, a boosted model can overfit if it has too many trees. Each new tree fits the remaining residuals more closely, and eventually it is fitting noise. The number of trees and the learning rate are linked. A smaller learning rate needs more trees, and the best number of trees should be chosen with validation data. A common technique, called **early stopping**, watches a validation score during training and stops adding trees once it stops improving.

## XGBoost and LightGBM

Two libraries dominate gradient boosting in practice.

- **XGBoost** popularized gradient boosting for competitions and industry. It adds regularization to the trees and is highly optimized.
- **LightGBM**, from Microsoft, is newer and often trains much faster on large datasets, because it bins feature values and grows trees leaf by leaf.

Both work with scikit-learn tools such as pipelines, `cross_val_score()`, and grid search. Both can also handle categorical features directly, without one-hot encoding, if those columns are stored with pandas' `category` data type. Scikit-learn also includes its own fast implementation, `HistGradientBoostingClassifier`.

Their most important hyperparameters are listed below.

- **`n_estimators`**: the number of trees.
- **`learning_rate`**: the fraction $\alpha$ applied to each tree.
- **`max_depth`**, or **`num_leaves`** in LightGBM: the size of each tree.
- **Subsampling options**: training each tree on a random fraction of the rows or columns, which adds diversity as in a random forest.
- **Regularization options**: penalties that keep the trees' contributions small.

Boosted models usually need more tuning than random forests to reach their best performance, which makes them a natural fit for the automated tuning tools in Week 13.

## Key terms

- **Gradient boosting**: An ensemble method that adds models in sequence, each one trained to predict the remaining error of the models before it.
- **Learning rate**: In gradient boosting, the fraction of each new tree's prediction that is added to the model. Smaller values take smaller steps and need more trees.
- **Early stopping**: Stopping training once a validation score stops improving, used to choose the number of trees in boosting or the number of training epochs in neural networks.
- **XGBoost**: A widely used, optimized library for gradient boosted trees.
- **LightGBM**: A library for gradient boosted trees designed for speed on large datasets.
