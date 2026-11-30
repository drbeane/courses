# Week 8: Lab 4

**DSCI 408/508 Machine Learning** · Preparing data

In this lab, you will build a full preprocessing and modeling pipeline for a real dataset with missing values and many categorical features, and evaluate it with the metrics from Week 6.

## The data

You will work with data from the 1994 U.S. Census, stored as `dsci_408/data/census.csv`. Each of its 32,561 rows describes one adult, with numerical features such as age and hours worked per week, and categorical features such as education, occupation, and marital status. The label, `income`, records whether the person earned more than \$50,000 a year. Treat `'>50K'` as the positive class.

Three of the categorical features contain missing values.

## What you will do

The lab notebook is organized into the parts below, in order.

1. **Explore the data.** Load and shuffle the data, count the missing values in each column, and display the label distribution.
2. **Identify the features.** Create lists of the numerical and categorical feature names, and display the number of levels in each categorical feature.
3. **Build the preprocessor.** Create a column transformer that imputes and scales the numerical features, and imputes missing categories as `'Missing'` and one-hot encodes the categorical features.
4. **Build and evaluate the model.** Add a logistic regression model to make a full pipeline. Report its 10-fold CV accuracy and AUC.
5. **Look at the errors.** Use `cross_val_predict()` to display a confusion matrix and a classification report. Report the recall for the positive class.
6. **Inspect the model.** Fit the pipeline to all of the data. Pair the coefficients with the names from `get_feature_names_out()`, and display the ten largest positive and ten largest negative coefficients.
7. **Reflection.** In a text cell, explain why the preprocessor must be inside the pipeline when running cross-validation, rather than being fit to the whole dataset first.

## Instructions

1. Open the lab notebook from the link your instructor provides, and choose **File > Save a copy in Drive**.
2. Rename your copy to replace "Username" with your username, and add your name to the first cell.
3. Complete each part. Use only the imports provided in the notebook.

> **Instructor note**: Proposed revision of the old Lab 4 (same census data). Parts 6 and 7 are new: reading coefficients through `get_feature_names_out()`, and a short question on leakage. The census data includes race and sex; consider a discussion prompt on whether those features belong in an income model. The Colab link and Notebook Renderer step are still to be added.

## Submission

1. Choose **Runtime > Restart session and run all**, and check that every cell runs without errors.
2. Share your notebook so that anyone with the link can view it, and copy the link.
3. Render the notebook with the Notebook Renderer and submit the resulting HTML file to Canvas.
