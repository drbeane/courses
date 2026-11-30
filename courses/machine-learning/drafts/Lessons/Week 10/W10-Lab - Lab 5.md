# Week 10: Lab 5

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

In this lab, you will tune logistic regression and decision tree models for a multiclass problem with grid search, and compare the tuned models using the evaluation tools from earlier weeks.

## The data

You will work with the Forest Cover dataset, stored as `dsci_408/data/forest_cover.csv`. Each of its 15,120 rows describes a 30-meter by 30-meter patch of land in the Roosevelt National Forest in northern Colorado. The features include elevation, slope, distances to water and roads, the amount of shade at different times of day, and two categorical features, `Wilderness_Area` and `Soil_Type`. The label, `Cover_Type`, is one of seven types of forest cover, such as spruce/fir or lodgepole pine.

## What you will do

The lab notebook is organized into the parts below, in order.

1. **Prepare the data.** Load and shuffle the data, check for missing values, display the label distribution, and create lists of numerical and categorical features.
2. **Logistic regression.** Build a pipeline that scales the numerical features and one-hot encodes the categorical ones. Use `GridSearchCV` to tune the regularization strength `C` over a log scale. Report the best `C` and CV accuracy.
3. **Decision tree.** Build a tree pipeline with suitable preprocessing. Use `GridSearchCV` to tune `max_depth` and `min_samples_leaf`, and plot the results with one line per value of `min_samples_leaf`. If the best value is at the edge of your grid, extend the grid and search again.
4. **Randomized search.** Tune the tree again with `RandomizedSearchCV` over three hyperparameters, using wider ranges and 30 iterations. Compare its best score and running time with the grid search.
5. **Evaluate the best model.** For whichever model scored best, use `cross_val_predict()` to display a confusion matrix and a classification report. Identify the two cover types the model confuses most often.
6. **Reflection.** In a text cell, explain why the best CV score from a search is likely to be slightly optimistic, and what you could do to get an unbiased estimate.

## Instructions

1. Open the lab notebook from the link your instructor provides, and choose **File > Save a copy in Drive**.
2. Rename your copy to replace "Username" with your username, and add your name to the first cell.
3. Complete each part. Use only the imports provided in the notebook.

> **Instructor note**: Proposed revision of the old Lab 5 (same forest cover data, logistic regression and decision trees). Parts 2 and 3 now use `GridSearchCV` in place of manual loops, and Part 4 adds a randomized search comparison. Regularization (the `C` parameter) is not formally covered until Week 13; either give students a short explanation in the notebook, or drop the tuning of `C` and fit logistic regression with its defaults. The Colab link and Notebook Renderer step are still to be added.

## Submission

1. Choose **Runtime > Restart session and run all**, and check that every cell runs without errors.
2. Share your notebook so that anyone with the link can view it, and copy the link.
3. Render the notebook with the Notebook Renderer and submit the resulting HTML file to Canvas.
