# Week 13: Lab 7

**DSCI 408/508 Machine Learning** · More models and regularization

In this lab, you will predict house prices with regularized linear models and a gradient boosted model, tuning the boosted model with Optuna.

## The data

You will work with the Ames Housing dataset, stored as `dsci_408/data/ames_housing.csv`. It describes 2,930 houses sold in Ames, Iowa, with 79 features covering size, quality, age, location, and many details of construction. The label is `SalePrice`. The `Order` and `PID` columns are identifiers and should not be used as features. Many columns have missing values.

## What you will do

The lab notebook is organized into the parts below, in order.

1. **Prepare the data.** Load and shuffle the data, and display the columns with missing values. Plot histograms of `SalePrice` and of its natural logarithm. Use the logarithm of the price as your label throughout.
2. **Build the preprocessor.** Create a column transformer that imputes and scales the numerical features, and imputes and one-hot encodes the categorical features.
3. **Ridge and lasso.** Tune a `Ridge` model and a `Lasso` model over a log scale of `alpha` with grid search, and plot CV $r^2$ against `alpha` for each.
4. **Inspect the lasso model.** Report how many coefficients lasso set to zero, and display the ten features with the largest coefficients in absolute value.
5. **Gradient boosting with Optuna.** Write an Optuna objective function that tunes a `LGBMRegressor` over at least four hyperparameters, including `learning_rate` on a log scale. Run a study of at least 50 trials, and display its optimization history.
6. **Compare the models.** Make a table of the CV $r^2$ of the ridge, lasso, and boosted models.
7. **Reflection.** In a text cell, compare the lasso and boosted models. Which would you choose if accuracy mattered most? Which if you had to explain the model to a homeowner?

## Instructions

1. Open the lab notebook from the link your instructor provides, and choose **File > Save a copy in Drive**.
2. Rename your copy to replace "Username" with your username, and add your name to the first cell.
3. Complete each part. Use only the imports provided in the notebook.

> **Instructor note**: Proposed revision of the old Lab 7 (same Ames data, ridge and lasso). Adds an Optuna-tuned LightGBM model (Part 5) so that Week 13's Optuna lesson is practiced, plus a model comparison. The abandoned Lab 7 draft was not used. The Colab link and Notebook Renderer step are still to be added.

## Submission

1. Choose **Runtime > Restart session and run all**, and check that every cell runs without errors.
2. Share your notebook so that anyone with the link can view it, and copy the link.
3. Render the notebook with the Notebook Renderer and submit the resulting HTML file to Canvas.
