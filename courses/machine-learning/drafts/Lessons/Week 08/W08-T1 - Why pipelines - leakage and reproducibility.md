# Week 8: Why pipelines? Leakage and reproducibility

**DSCI 408/508 Machine Learning** · Preparing data

In real projects, a model is rarely just a model. Before any algorithm sees the data, we impute missing values, encode categories, and scale features, and we must apply exactly the same steps every time we train, validate, or make a prediction. This lesson explains why doing this by hand is risky and how pipelines solve the problem.

## The bookkeeping problem

Consider what it takes to prepare a dataset with both numerical and categorical features by hand.

1. Split the features into numerical and categorical columns.
2. Fit an imputer and a scaler to the numerical columns, and transform them.
3. Fit an imputer and an encoder to the categorical columns, and transform them.
4. Recombine the processed columns and train the model.
5. Keep all four fitted transformers, so that new data can be processed the same way later.

That is manageable once. But cross-validation repeats training on every fold, and hyperparameter tuning repeats cross-validation for every candidate setting. Each repetition must refit the preprocessing on that fold's training data. Doing this by hand invites mistakes, and some of those mistakes are invisible, because they quietly make results look better than they are.

## Data leakage

**Data leakage** occurs when information that would not be available when making a real prediction influences how a model is trained. Leakage makes validation and test scores too optimistic, so a model looks better during development than it will be in use.

A common, subtle form of leakage comes from preprocessing before splitting the data. Suppose we standardize all of the features first, using the mean and standard deviation of the entire dataset, and then run cross-validation. In each fold, the validation observations helped set the scaling of the training data. The model has, in a small way, seen its validation data.

The effect of leaking a mean and a standard deviation is usually small. Other leaks are much worse, as the examples below show.

- **Selecting features using all of the data.** Choosing the 20 features most correlated with the label, and then cross-validating a model on them, can produce excellent CV scores even on pure noise, because the feature selection already looked at the validation labels.
- **Features that encode the answer.** A feature recorded after the outcome, such as "account closed date" when predicting whether a customer will leave, makes prediction trivially easy in development and impossible in use.
- **Duplicates across splits.** If the same patient appears in both training and validation data, the model can memorize them.

The first kind of leak, from preprocessing, is the one pipelines prevent automatically. The others require thinking carefully about where each feature comes from.

## Pipelines

A **pipeline** chains several steps into one object. The last step is usually a model, and the earlier steps are transformers. Fitting the pipeline fits each step in order, passing the transformed data along to the next step. Predicting with it applies each fitted transformer in order and then the model.

The key benefit is that a pipeline behaves like a single model. When we pass a pipeline to `cross_val_score()`, every step, including every preprocessing step, is refit on the training folds only and then applied to the validation fold. Leakage from preprocessing becomes impossible, and the code becomes much shorter.

Pipelines bring other benefits too.

- **Reproducibility.** The whole recipe for turning raw data into predictions lives in one object, so nothing has to be remembered or repeated by hand.
- **Simpler deployment.** A fitted pipeline can be applied to raw new data, with missing values and string categories, and it produces predictions directly.
- **Tuning preprocessing.** Because preprocessing choices are part of the pipeline, they can be tuned along with the model's hyperparameters, as Week 10 shows.

## Column transformers

A plain pipeline applies every step to every column. But numerical and categorical features need different treatment. A **column transformer** applies different transformers to different sets of columns, in parallel, and then combines their outputs side by side.

A typical setup nests these pieces together, as the diagram below shows. One small pipeline processes numerical columns, another processes categorical columns, a column transformer runs both, and an outer pipeline joins the column transformer to the model.

```mermaid
flowchart LR
  D[Raw data] --> CT
  subgraph CT[Column transformer]
    N[Numerical columns: impute, then scale]
    C[Categorical columns: impute, then one-hot encode]
  end
  CT --> M[Model]
```

The next lesson builds this structure in scikit-learn.

## Key terms

- **Pipeline**: A sequence of transformers followed by a model, combined into one object that is fit and applied as a unit, so that preprocessing is always learned from training data only.
- **Column transformer**: An object that applies different transformers to different sets of columns and combines the results.
- **Feature selection**: Choosing a subset of the available features to use in a model. Done with all of the data before validation, it is a common source of data leakage.
