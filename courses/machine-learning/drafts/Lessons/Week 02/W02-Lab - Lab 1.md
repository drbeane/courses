# Week 2: Lab 1

**DSCI 408/508 Machine Learning** · Foundations

In this lab, you will carry out the full supervised learning workflow from Week 2 on a new dataset. You will train and compare two classifiers, tune a decision tree, and think critically about what your test score does and does not tell you.

## The data

You will work with the **Pima Indians Diabetes** dataset, stored in the course package as `dsci_408/data/diabetes.csv`. Each observation is a female patient of Pima heritage who is at least 21 years old. The goal is to predict whether a patient has diabetes, recorded in the `class` column, from eight diagnostic measurements such as glucose level, body mass index, and age.

The file begins with nine comment lines and has no header row, so loading it takes a little more care than the datasets in the lessons.

## What you will do

The lab notebook is organized into the parts below, in order.

1. **Load and explore the data.** Load the file with `comment='#'` and the column names given in the notebook, shuffle it, check for missing values, and display the label distribution. Record the baseline accuracy of always predicting the most common class.
2. **Split the data.** Use `train_test_split()` to make a stratified 80/20 split.
3. **Logistic regression.** Train a `LogisticRegression` model and report its training and test accuracy.
4. **Tune a decision tree.** Train a `DecisionTreeClassifier` for each `max_depth` from 1 to 20, plot test accuracy against depth, and identify the best depth.
5. **Final model.** Retrain the best tree on all labeled data and report its accuracy on that data.
6. **Reflection.** Answer two short questions in a text cell:
   - Why is the accuracy in Part 5 not a good estimate of how the final model will do on new patients?
   - Why is the best test accuracy from Part 4 likely to be slightly optimistic, even though the test set was held back from training?

## Instructions

1. Open the lab notebook from the link your instructor provides, and choose **File > Save a copy in Drive**.
2. Rename your copy to replace "Username" with your username, and add your name to the first cell.
3. Complete each part. Use only the imports provided in the notebook.

> **Instructor note**: Proposed revision of the old Lab 1 (same dataset and Parts 1-5). New: the baseline accuracy in Part 1 and the reflection questions in Part 6, which set up Week 3's cross-validation. The Colab link and Notebook Renderer step are still to be added.

## Submission

1. Choose **Runtime > Restart session and run all**, and check that every cell runs without errors.
2. Share your notebook so that anyone with the link can view it, and copy the link.
3. Render the notebook with the Notebook Renderer and submit the resulting HTML file to Canvas.
