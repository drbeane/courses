# Week 10: Grid search and randomized search

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

Grid search and randomized search are the two standard ways to carry out the tuning recipe. This lesson explains how each one chooses the candidates to try, and when to prefer one over the other.

## Grid search

In **grid search**, we list a set of candidate values for each hyperparameter, and every possible combination is tried. The combinations form a grid. For example, tuning a decision tree over

- `max_depth` in $\{2, 4, 6, 8, 10, 12, 14, 16\}$, and
- `min_samples_leaf` in $\{2, 4, 8, 16, 32\}$

gives a grid of $8 \times 5 = 40$ combinations. Each combination is scored by cross-validation, and the best is chosen.

Grid search is simple, thorough within the grid, and easy to visualize. Its results can be plotted as one line per value of one hyperparameter, or as a heat map, which shows how the hyperparameters interact. Its weakness is cost. The number of combinations is the product of the number of values for each hyperparameter, so it explodes as hyperparameters are added.

## Randomized search

In **randomized search**, we again specify candidate values, or even continuous ranges, for each hyperparameter. But instead of trying every combination, the search draws a fixed number of combinations at random. We choose that number based on how much time we have.

Randomized search is often surprisingly effective. In most problems, only one or two hyperparameters have a large effect on performance. A grid with 8 values per hyperparameter tests only 8 distinct values of the important one, no matter how many combinations it tries. A randomized search with 64 draws tests up to 64 distinct values of every hyperparameter, so it explores the important ones much more finely for the same cost.

![Two panels of 9 points over a plane in which only the horizontal hyperparameter matters. The grid on the left tests only 3 distinct horizontal values; the random points on the right test 9.](/images/ml-grid-vs-random.png)

Randomized search also makes it easy to search continuous ranges, such as any learning rate between 0.001 and 1, rather than a short list of values.

Its weaknesses are that it can miss the single best combination in a small grid, and that its results depend on the random draws. Fixing a random state makes the search reproducible.

## Choosing between them

The guidelines below describe when each method fits best.

- **Use grid search** when there are only one or two hyperparameters with a modest number of values each, or when you want a complete picture of how the hyperparameters interact.
- **Use randomized search** when there are three or more hyperparameters, when some have wide or continuous ranges, or when each model is slow to train.
- **Combine them** by starting with a randomized search over wide ranges to find promising regions, then running a small grid search around the best region.

## After the search

Both methods end the same way. The combination with the best mean CV score is chosen, and the model is **refit** with those hyperparameters on all of the training data. In scikit-learn, `GridSearchCV` and `RandomizedSearchCV` do the refitting automatically and store the result as `best_estimator_`.

It is always worth looking beyond the single best combination. Looking at the top several combinations shows whether the best one stands out or is part of a broad plateau of good choices, and a plot of the scores shows whether the best value sits at the edge of the range, in which case the search should be extended.

## Tuning a pipeline

When the model is a pipeline, hyperparameters of any step can be tuned, including preprocessing steps. They are named with the step name, two underscores, and the hyperparameter name, as in `tree__max_depth`. This lets a single search choose, say, the imputation strategy and the tree depth together, with every combination evaluated without leakage.

## Key terms

- **Grid search**: Hyperparameter tuning that evaluates every combination of a list of candidate values for each hyperparameter.
- **Randomized search**: Hyperparameter tuning that evaluates a fixed number of hyperparameter combinations drawn at random from specified values or ranges.
- **Refit**: Training the chosen model again, with its best hyperparameters, on all of the training data after tuning.
