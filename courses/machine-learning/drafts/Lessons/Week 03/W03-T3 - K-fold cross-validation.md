# Week 3: K-fold cross-validation

**DSCI 408/508 Machine Learning** · Foundations

The previous lesson ended with two weaknesses of a single validation set: it takes data away from training, and the choice it leads to depends on the luck of one split. Cross-validation reduces both. It estimates how well a model will perform on new data by training and scoring it several times, each time holding back a different part of the data. This lesson explains how it works and how it fits into the workflow.

## How K-fold cross-validation works

In **K-fold cross-validation**, the labeled data is split into $K$ parts of roughly equal size, called **folds**. We then train $K$ versions of the model, all with the same hyperparameters.

1. Each version is trained on $K - 1$ of the folds.
2. It is then scored on the one fold it did not see. That fold acts as a validation set.
3. Each fold serves as the validation set exactly once.

The **cross-validation score**, or **CV score**, is the average of the $K$ validation scores. The figure below shows 5-fold cross-validation, in which each of five models holds out a different fifth of the data.

![Five rows, one per model. Each row is divided into five folds, and a different fold is highlighted as the validation set in each row.](/images/ml-kfold.png)

Common choices for $K$ are 5 and 10. When $K$ equals the number of observations, so that each model holds out a single observation, the method is called **leave-one-out cross-validation**. It uses the data very efficiently, but it requires training one model per observation, which is slow for large datasets.

## Why it helps

Cross-validation improves on a single validation set in three ways.

- **Every observation is used for validation.** The CV score averages over the whole dataset, so it depends much less on the luck of one particular split.
- **More data is used for training.** With $K = 5$, each model is trained on 80% of the data that is not in the test set, and no separate validation set has to be carved out of it.
- **We also see the spread of scores.** If the $K$ scores vary a great deal, our estimate is uncertain, and small differences between models should not be taken too seriously.

The cost is computation. K-fold cross-validation trains $K$ models instead of one.

## Stratified folds

For classification, scikit-learn uses **stratified** folds by default. Each fold gets roughly the same proportion of each class as the full dataset. This matters most when one class is rare. Without stratification, a fold could end up with very few examples of the rare class, and its score would be unreliable.

## Where cross-validation fits in the workflow

Cross-validation is used mainly to compare models and to choose hyperparameters. In other words, it takes over the job of the validation set. It does not take over the job of the test set. A common workflow is described below.

1. Split off a test set, if the dataset is large enough to spare one, and set it aside.
2. Use cross-validation on the remaining data to compare learning algorithms and hyperparameter values.
3. Choose the model with the best CV score.
4. If you kept a test set, score the chosen model on it once. This gives an unbiased final estimate, because the test set played no part in any choice.
5. Retrain the chosen model on all of the labeled data for use on new observations.

With smaller datasets, it is common to skip the separate test set and report the best CV score as the estimate of performance. That estimate is somewhat optimistic because of the selection bias described in the previous lesson: the winning model was chosen partly because it did well on these folds. The effect is usually small when only a few models are compared, and it is smaller than with a single validation set, because a CV score is an average over all of the data and so is less noisy.

> **Instructor note**: The old lessons alternated between "CV on all data" and train/test split. This lesson recommends a held-out test set when data allows. The Week 3 code lesson now follows that convention. Code lessons from Week 4 on still use CV on all labeled data for brevity. Adjust if you prefer one convention throughout.

## Out-of-sample predictions

Cross-validation can also produce a prediction for every observation from a model that did not see it during training. Each observation is predicted by the version of the model for which its fold was the validation set. These **out-of-sample predictions** are useful for more detailed analysis than a single score allows. In Week 6, we will use them to build confusion matrices and ROC curves.

## Key terms

- **K-fold cross-validation**: A method of estimating out-of-sample performance in which the data is split into $K$ folds and $K$ models are trained, each validated on a different fold.
- **Fold**: One of the $K$ roughly equal parts into which data is split for cross-validation.
- **Cross-validation score**: The average of the validation scores from the $K$ models in K-fold cross-validation. It is also called the CV score.
- **Leave-one-out cross-validation**: Cross-validation in which each fold contains a single observation, so one model is trained per observation.
- **Out-of-sample prediction**: A prediction for an observation made by a model that did not see that observation during training.
