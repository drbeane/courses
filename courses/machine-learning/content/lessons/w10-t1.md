# Week 10: Hyperparameters and tuning

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

Almost every learning algorithm has settings that must be chosen before training. This lesson gathers what we have seen about hyperparameters so far and sets out a general approach to choosing them, called hyperparameter tuning.

## Parameters and hyperparameters

It is worth restating the distinction from Week 4, since tuning depends on it.

- **Parameters** are learned from the training data. Examples are the coefficients of a linear model and the split points of a decision tree.
- **Hyperparameters** are chosen before training and control how the learning happens. Examples are the maximum depth of a tree, the number of neighbors in a K-nearest neighbors model, and the strength of the penalty in a regularized model.

Each choice of hyperparameter values defines a different hypothesis space. A tree limited to depth 3 can only be one of the trees of depth 3 or less. Training then picks the best model within that space. **Hyperparameter tuning** is the outer search, over the hypothesis spaces themselves, for the settings that give the best performance on new data.

Preprocessing choices can be treated as hyperparameters too. Whether to impute with the mean or the median, or whether to scale with standardization or normalization, can be tuned the same way.

## The tuning recipe

The goal of tuning is the best out-of-sample performance, so each candidate must be scored on data it was not trained on. The general recipe has four steps, listed below in order.

1. **Choose the hyperparameters to tune and a set of candidate values for each.** For example, depths from 2 to 16 and minimum leaf sizes of 2, 4, 8, 16, and 32.
2. **Score each candidate with cross-validation** on the training data.
3. **Choose the candidate with the best CV score.**
4. **Refit the chosen model on all of the training data.** If a test set was set aside, score the refit model on it once.

Picking the candidate values takes some judgment. The list below gives some practical guidelines.

- **Use a log scale for hyperparameters that span orders of magnitude**, such as penalty strengths or learning rates, for example $0.001, 0.01, 0.1, 1, 10, 100$.
- **Start wide, then narrow.** A coarse search over a wide range shows where the good values are. A second, finer search around the best region can then refine them.
- **Check the edges.** If the best value is at the edge of the range you tried, the true best value may lie beyond it, so extend the range.

## The cost of tuning

Tuning is expensive, because each candidate requires training $K$ models for $K$-fold cross-validation. The cost grows quickly with the number of hyperparameters. With 8 candidate values for each of 2 hyperparameters, there are $8^2 = 64$ combinations, and 10-fold cross-validation trains 640 models. Adding a third hyperparameter with 8 values raises that to $8^3 \times 10 = 5{,}120$ models. This rapid growth is a version of the **combinatorial explosion** that appears throughout computer science.

There are several ways to keep tuning affordable, listed below.

- Tune only the hyperparameters that matter most for the algorithm.
- Use fewer folds, such as 5 instead of 10, while exploring.
- Use **randomized search**, which tries a random sample of combinations rather than all of them.
- Use a smarter search, such as the Optuna library in Week 13, which focuses on promising regions.
- Use all of the computer's processor cores with `n_jobs=-1`.

## Overfitting the validation data

Tuning chooses the candidate with the best CV score. When we compare many candidates, some will score well partly by luck, so the best CV score tends to be a little higher than the chosen model's true performance. The more candidates we compare, the larger this effect can be. This is the same issue we saw in Week 2 with a reused test set.

There are two common responses, described below.

- **Hold out a test set** before tuning, and score the final model on it once. That score is unaffected by the selection.
- **Prefer simpler models among near-ties.** If several candidates score about the same, the simplest is often the safest choice, since its score is less likely to reflect luck.

## Key terms

- **Hyperparameter tuning**: Searching for the hyperparameter values that give a model the best performance on new data, usually by comparing cross-validation scores.
- **Combinatorial explosion**: The rapid growth in the number of combinations to try as more hyperparameters, or more values of each, are added to a search.
- **Log scale**: A set of candidate values spaced by multiplication rather than addition, such as 0.01, 0.1, 1, and 10, used for hyperparameters that span several orders of magnitude.
