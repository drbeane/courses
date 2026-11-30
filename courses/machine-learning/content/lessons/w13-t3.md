# Week 13: Automated tuning with Optuna

**DSCI 408/508 Machine Learning** · More models and regularization

Grid and randomized search choose every candidate in advance, without learning from the results along the way. Optuna is a library that chooses each new candidate based on how earlier candidates performed. This lesson explains the idea and the vocabulary Optuna uses.

## Searching smarter

Grid search spends as much effort on obviously poor regions of the hyperparameter space as on promising ones. Randomized search does too. If the first 20 candidates show that learning rates above 0.5 always do badly, neither method takes that into account.

**Optuna** is an open-source framework for automated hyperparameter optimization. It uses the results of past trials to guide its search. When choosing values for a new trial, it uses statistical models to estimate which values are most likely to give good results, based on everything it has seen so far. Its default method is called the **Tree-structured Parzen Estimator**, or **TPE**. Broadly speaking, TPE compares the hyperparameter values that gave good scores with those that gave poor scores, and it favors new values that look more like the good ones.

The result is that Optuna usually finds good hyperparameters with fewer trials than grid or randomized search, especially when there are many hyperparameters, as with gradient boosted trees.

## Optuna's vocabulary

Optuna is a general optimization tool, not only a machine learning one, so its vocabulary is general.

- An **objective function** is a Python function that Optuna calls to score one set of values. For tuning, it builds a model with the suggested hyperparameters and returns its CV score.
- A **trial** is one call to the objective function, with one set of hyperparameter values.
- A **study** is a whole search, made up of many trials.
- The **direction** says whether the study should maximize the objective, as with accuracy, or minimize it, as with error.

## Writing an objective function

An objective function receives a `trial` object and does three things.

1. **Asks the trial for hyperparameter values**, using methods such as `trial.suggest_int()`, `trial.suggest_float()`, and `trial.suggest_categorical()`. Each call names the hyperparameter and gives its range or choices.
2. **Builds and scores a model** with those values, usually with `cross_val_score()`.
3. **Returns the score.**

The search space is defined by these calls, not by a separate dictionary. This makes it easy to express ranges that a grid cannot, such as a continuous range, a log scale, or a hyperparameter that only matters when another one takes a certain value.

A few options of the `suggest` methods are especially useful.

- **`log=True`** samples on a log scale, which suits hyperparameters such as learning rates and regularization strengths.
- **`step`** restricts a range to multiples of a step size.
- Suggesting a **categorical** choice of model type or penalty, and then suggesting further values only for the chosen option, creates a conditional search space.

## Reading the results

After a study runs, its `best_value` and `best_params` attributes give the best score and the hyperparameters that produced it. Optuna also provides plots for understanding the search, listed below.

- The **optimization history** shows each trial's score and the best score so far. A good study improves quickly and then levels off.
- **Slice plots** show the score against each hyperparameter, which reveals the ranges that work well.
- **Parameter importance** estimates which hyperparameters mattered most to the score.

## Cautions

Optuna is powerful, but the cautions from Week 10 still apply. Every trial is scored on the same cross-validation folds, so the best score is slightly optimistic, and more trials make this effect larger. A held-out test set remains the most reliable final check. And because Optuna's search is adaptive and partly random, two runs can find different best values. When several very different settings score about the same, that is useful information: the model is not sensitive to those hyperparameters within that range.

## Key terms

- **Optuna**: An open-source Python framework for hyperparameter optimization that chooses each new trial based on the results of earlier ones.
- **Trial**: In Optuna, one evaluation of the objective function with one set of hyperparameter values.
- **Study**: In Optuna, a complete search made up of many trials, aimed at maximizing or minimizing the objective function.
- **Tree-structured Parzen Estimator (TPE)**: Optuna's default search method, which favors new hyperparameter values that resemble those of the best-scoring trials so far.
