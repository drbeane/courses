# Week 9: Tree hyperparameters and overfitting

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

Left unchecked, a decision tree keeps splitting until every leaf is pure, which almost always overfits. This lesson describes the hyperparameters that limit a tree's growth and how they trade flexibility against overfitting.

## Why unlimited trees overfit

If a tree is allowed to grow without limits, it keeps splitting until each leaf contains observations of a single class, often just one observation. Such a tree reaches 100% training accuracy, but many of its splits separate individual noisy points rather than capturing real patterns. Its leaves are based on so few observations that their predictions are unreliable for new data.

Controlling tree growth in advance is sometimes called **pre-pruning**. The alternative, growing a large tree and then cutting back branches that do not help, is called **post-pruning**. Scikit-learn supports both, but this course focuses on the simpler pre-pruning hyperparameters.

## The main hyperparameters

The hyperparameters below are the ones most often tuned for scikit-learn's `DecisionTreeClassifier` and `DecisionTreeRegressor`. For each one, the direction that makes the tree simpler is noted.

- **`max_depth`** sets the maximum number of questions from the root to any leaf. Smaller values give simpler trees. It is usually the most important single setting.
- **`min_samples_leaf`** sets the minimum number of training observations allowed in a leaf. A split that would create a smaller leaf is not made. Larger values give simpler trees, and they also make each leaf's prediction more reliable, because it is based on more observations.
- **`min_samples_split`** sets the minimum number of observations a node must have before it can be split. Larger values give simpler trees.
- **`max_leaf_nodes`** caps the total number of leaves. Smaller values give simpler trees.
- **`max_features`** sets how many features are considered at each split, chosen at random. It adds randomness, which matters more in random forests than in single trees.
- **`random_state`** fixes the randomness used to break ties between equally good splits, so that results are reproducible.

These settings overlap. A tree with `max_depth=5` and `min_samples_leaf=10` stops growing a branch when either limit is reached.

## Tuning a tree

Because these hyperparameters control flexibility, they should be chosen by validation scores, not training scores. The training score always favors the deepest tree. The table below shows 10-fold CV accuracy for trees of several depths, each with `min_samples_leaf=10`, on a synthetic two-class dataset of 500 observations.

| `max_depth` | 2 | 3 | 4 | 5 | 6 | 8 | 12 | 16 |
|---|---|---|---|---|---|---|---|---|
| CV accuracy | 0.904 | 0.904 | 0.904 | 0.920 | 0.910 | 0.910 | 0.910 | 0.910 |

The CV accuracy peaks at a depth of 5 and then levels off slightly lower. It levels off rather than falling steeply because `min_samples_leaf=10` already stops the deeper trees from making tiny leaves. Without that limit, deep trees overfit more. Notice also how small the differences are. With 500 observations, a difference of 0.01 is only 5 observations, so the scores of nearby depths are hard to tell apart. A sensible choice is the simplest tree whose score is close to the best.

Tuning one hyperparameter at a time with a loop works, but tuning two or three together calls for the tools in Week 10.

## Trees and preprocessing

Trees need less preprocessing than most models, as described below.

- **Scaling is unnecessary.** Each split compares one feature with a threshold, so changing a feature's units only changes the threshold.
- **One-hot encoding is still needed in scikit-learn.** Scikit-learn's trees require numerical inputs, so categorical features must be encoded. A redundant dummy variable does no harm, so there is no need to drop one.
- **Missing values** must still be imputed for most scikit-learn models, although some tree implementations, including scikit-learn's recent versions and the boosting libraries in Week 11, can handle them directly.

## Interpreting a trained tree

A shallow tree can be shown as a diagram or printed as text rules, which makes it one of the most interpretable models in machine learning. For example, a depth-3 tree for the Titanic passenger data shows clearly that sex was the most important factor in survival, followed by passenger class and age. A deep tree loses this advantage. With hundreds of leaves, it is no easier to read than any other complex model.

## Key terms

- **Pre-pruning**: Limiting a decision tree's growth during training, using hyperparameters such as maximum depth or minimum leaf size.
- **Post-pruning**: Growing a large decision tree and then removing branches that do not improve its performance on validation data.
- **max_depth**: A decision tree hyperparameter that sets the maximum number of questions on any path from the root to a leaf.
- **min_samples_leaf**: A decision tree hyperparameter that sets the minimum number of training observations allowed in a leaf.
