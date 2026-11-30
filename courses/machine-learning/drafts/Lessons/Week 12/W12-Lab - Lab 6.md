# Week 12: Lab 6

**DSCI 408/508 Machine Learning** · More models and regularization

In this lab, you will tune several kinds of model for the same multiclass problem and compare them fairly, drawing on everything from Weeks 9 through 12.

## The data

You will return to the Forest Cover dataset from Lab 5, stored as `dsci_408/data/forest_cover.csv`. The label, `Cover_Type`, is one of seven types of forest cover, and the features describe the terrain of each 30-meter by 30-meter patch.

## What you will do

The lab notebook is organized into the parts below, in order.

1. **Prepare the data.** Load and shuffle the data, and create lists of numerical and categorical features. Build one preprocessor that scales and encodes, for the distance-based models, and one that only encodes, for the tree-based models.
2. **K-nearest neighbors.** Use grid search to tune `n_neighbors`. Then fit the best $K$ without scaling, and report how much the CV accuracy changes.
3. **Random forest.** Use grid or randomized search to tune `max_depth` and `min_samples_leaf`, with at least 100 trees.
4. **Gradient boosting.** Tune a `LGBMClassifier` over `n_estimators`, `learning_rate`, and `num_leaves` with randomized search.
5. **Support vector machine (optional, for DSCI 508 students).** Tune an RBF-kernel SVM over `C` and `gamma` on a random sample of 3,000 observations, since SVMs are slow on the full dataset.
6. **Compare the models.** Make a table of each model's best CV accuracy and the time its search took. For the best model, display a confusion matrix and the feature importances.
7. **Reflection.** In a text cell, say which model you would recommend and why, considering accuracy, training time, and how easily the model could be explained to a forest manager.

## Instructions

1. Open the lab notebook from the link your instructor provides, and choose **File > Save a copy in Drive**.
2. Rename your copy to replace "Username" with your username, and add your name to the first cell.
3. Complete each part. Use only the imports provided in the notebook.

> **Instructor note**: Proposed revision of the old Lab 6 (same forest cover data; KNN, decision tree, and random forest with grid search). Adds LightGBM (Part 4), an optional SVM part that could serve as the graduate-level (508) extension, a timing comparison, and a recommendation question. The Colab link and Notebook Renderer step are still to be added.

## Submission

1. Choose **Runtime > Restart session and run all**, and check that every cell runs without errors.
2. Share your notebook so that anyone with the link can view it, and copy the link.
3. Render the notebook with the Notebook Renderer and submit the resulting HTML file to Canvas.
