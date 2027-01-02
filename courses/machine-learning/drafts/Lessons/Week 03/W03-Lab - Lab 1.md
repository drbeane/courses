# Week 3: Lab 1

**DSCI 408/508 Machine Learning** · Foundations

This lab is an experiment. You will not be trying to build the best possible model. Instead, you will measure how far you can trust the score that you report for a model, first when a test set is used to choose a hyperparameter and then when a validation set is used.

## The data

You will work with the **Predicting Heart Disease** dataset from Kaggle, stored in the course package as `dsci_408/data/heart_disease.csv`. Each observation is a patient, and the goal is to predict the presence or absence of heart disease from 13 medical measurements and diagnostic indicators.

The dataset has 630,000 patients, which is far more than a model needs. That is what makes the experiment possible. You will pretend that a study has collected data on only 500 patients, and you will use 50,000 of the other patients to stand in for the patients a model would meet in the future. A real project never has those future patients, so it can never check its reported score in this way.

## What you will do

The lab notebook is organized into the parts below, in order.

1. **The data.** Load the dataset, set aside the future patients, and draw one study of 500 patients. Record the baseline accuracy.
2. **One study, with a training set and a test set.** Split the study, compare a shallow tree with a deep one, and choose a tree depth by test accuracy, as in Week 2. Then compare the reported test accuracy with the chosen model's accuracy on the future patients.
3. **Repeating the study.** Write a function that carries out Part 2 for any study, run it on 200 studies, and plot the gap between the reported score and the future score.
4. **Adding a validation set.** Write a second function that chooses the depth with a validation set and scores the chosen model once on the test set. Run it on the same 200 studies and compare the gaps for the validation scores and the test scores.
5. **Interpretation.** Answer five short questions about what you found, in text cells.

The only scikit-learn tools you need are `train_test_split()`, `DecisionTreeClassifier`, and the `fit()` and `score()` methods from Week 2.

## Instructions

1. Open the lab notebook from the link your instructor provides, and choose **File > Save a copy in Drive**.
2. Rename your copy to replace "Username" with your username, and add your name to the first cell.
3. Complete each part. Use only the imports provided in the notebook.

> **Instructor note**: New lab, written 2027-01-02, replacing the old Lab 1 (Pima diabetes: logistic regression and a tree tuned on the test set). It moved from Week 2 to Week 3 because Part 4 needs the validation-set lesson. The student and complete notebooks are outside this repo, in `AI-Hub/brain/projects/curriculum/drafts/dsci-408-508/`. With the complete notebook's seeds, the best test score is about 3.1 points too high on average (too high in about 80% of studies), the validation score is about 2.7 points too high, and the test score of a model chosen by validation is within 0.1 point. The notebook runs in about 15 seconds. The Colab link is still to be added. The old Lab 3 also used the heart disease data.

## Submission

1. Choose **Runtime > Restart session and run all**, and check that every cell runs without errors.
2. Share your notebook so that anyone with the link can view it, and copy the link.
3. Render the notebook with the Notebook Renderer and submit the resulting HTML file to Canvas.
