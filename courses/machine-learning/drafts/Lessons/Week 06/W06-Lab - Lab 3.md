# Week 6: Lab 3

**DSCI 408/508 Machine Learning** · Linear models and evaluation

In this lab, you will build a logistic regression model to predict heart disease and then go beyond accuracy, using a confusion matrix, a classification report, an ROC curve, and a deliberately chosen threshold.

## The data

You will work with a large synthetic dataset from the Kaggle competition "Predicting Heart Disease," which was generated from a smaller real-world dataset of patients. It is stored as `dsci_408/data/heart_disease.csv` and has about 630,000 rows. Each row is a patient, described by measurements such as age, blood pressure, cholesterol, and maximum heart rate, and by diagnostic indicators. The label, `Heart Disease`, records whether the patient has heart disease.

## What you will do

The lab notebook is organized into the parts below, in order.

1. **Prepare the data.** Load and shuffle the data, check for missing values, and display the label distribution. Convert the three-level `Thallium` feature into a binary feature, as described in the notebook, and convert the label to 0 and 1.
2. **Build and cross-validate a model.** Create a pipeline with `StandardScaler` and `LogisticRegression`. Use `cross_val_predict()` to get out-of-sample class predictions and probability estimates.
3. **Evaluate at the default threshold.** Display the confusion matrix and the classification report, and report the CV accuracy and AUC.
4. **Draw the ROC curve.** Plot it with `RocCurveDisplay`.
5. **Choose a threshold.** A screening program considers a missed case of heart disease to be five times as costly as a false alarm. Use the expected-cost method to choose a threshold, mark it on the ROC curve, and display the confusion matrix and classification report at that threshold.
6. **Reflection.** In a text cell, compare the two confusion matrices. Explain which threshold you would recommend for a screening program, and why.

## Instructions

1. Open the lab notebook from the link your instructor provides, and choose **File > Save a copy in Drive**.
2. Rename your copy to replace "Username" with your username, and add your name to the first cell.
3. Complete each part. Use only the imports provided in the notebook.

> **Instructor note**: Proposed revision of the old Lab 3 (same heart disease data and preprocessing). Part 5 now fixes a cost ratio (5:1) so that students apply one specific threshold method; Part 6 is new. The old "Additional Analysis" version could become an optional extension. The Colab link and Notebook Renderer step are still to be added.

## Submission

1. Choose **Runtime > Restart session and run all**, and check that every cell runs without errors.
2. Share your notebook so that anyone with the link can view it, and copy the link.
3. Render the notebook with the Notebook Renderer and submit the resulting HTML file to Canvas.
