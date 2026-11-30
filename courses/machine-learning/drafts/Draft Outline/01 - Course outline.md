# DSCI 408/508 Machine Learning: course outline

Drafted 2026-11-30 from the 21 lesson notebooks and 11 completed lab notebooks in `Dropbox/Courses/DSCI 408/ML Notebooks`. This file is for the instructor and is not published.

## Structure

The course runs for 15 weeks, with 55 lessons and 8 labs. Most weeks have two or three lessons on how a method works, followed by one lesson titled "In code: ..." that carries it out in Python. This separates the theory from the code presentations, while keeping them in the same week.

| Week | Topic | Lessons | Lab | Source notebooks |
|---|---|---|---|---|
| 1 | Introduction to machine learning | 4 | | Lesson 01 |
| 2 | The supervised learning workflow | 3 | Lab 1 | Lessons 02, 03 |
| 3 | Validating models | 3 | | Lessons 03, 06 |
| 4 | Linear regression | 4 | Lab 2 | Lesson 04 |
| 5 | Logistic regression | 4 | | Lesson 05 |
| 6 | Evaluating classifiers | 4 | Lab 3 | Lesson 07 |
| 7 | Preparing features | 4 | | Lessons 08, 09 |
| 8 | Pipelines | 3 | Lab 4 | Lesson 10 |
| 9 | Decision trees | 4 | | Lesson 11 |
| 10 | Hyperparameter tuning | 3 | Lab 5 | Lesson 12 |
| 11 | Ensemble models | 4 | | Lessons 13, 17 |
| 12 | Distance and margins | 4 | Lab 6 | Lessons 14, 15 |
| 13 | Regularization and automated tuning | 4 | Lab 7 | Lessons 16, 18 |
| 14 | Neural networks | 4 | | Lesson 19 |
| 15 | Convolutional neural networks | 3 | Lab 8 | Lessons 20, 21 |

## Editorial decisions

- **Order.** The notebook order is kept, with a few changes. Cross-validation moves to Week 3, right after train/test splits, instead of appearing in both Lesson 03 and Lesson 06. Gradient boosting (old Lesson 17) moves next to random forests in Week 11, and Optuna (old Lesson 18) joins regularization in Week 13. K-nearest neighbors and SVMs share Week 12.
- **New material.** Short additions where the notebooks raised an idea without explaining it: bias and variance (11-01), data leakage with examples (08-01), the kernel trick (12-03), gradient descent, batches, epochs, and training curves (14-03), out-of-bag estimates (11-02), early stopping (11-03), transfer learning (15-02), ordinal versus nominal features (07-01), and missing indicators (07-03).
- **Removed.** The Boston Housing data, replaced by California Housing in Lab 2, because its `b` feature is race-based and scikit-learn removed the dataset for that reason. Keras references in the old neural network notebook were updated to PyTorch.
- **Corrections carried in.** Several notebook issues were fixed in the lessons: Lesson 15 was labeled "K-Nearest Neighbors" in its topic list; Lesson 09 applied the min-max scaler where it meant the standard scaler; Lesson 10 used `df2` for `df`; Lesson 16 was titled "Lesson 15"; Lesson 14's resources pointed to random forests.
- **Figures.** The `snippet_XX()` figures from the course package are replaced by 22 new figures generated with scikit-learn and Matplotlib, saved in `content/images/ml-*.png`. To regenerate them, run `python drafts/Figures/make_figures.py content/images` from the course folder.
- **Numbers.** Outputs quoted in the code lessons come from the original notebooks where the code is unchanged. Numbers in 06-01 to 06-04 and 09-03 were recomputed and match. Lesson code that is new or changed has not been run against the `dsci_408` package.

## Labs

Each lab page describes the lab's goal, data, and parts. The notebooks themselves still need to be written or revised, and the pages need Colab links. Each lab page has an instructor note (not published) describing how it differs from the old lab.

| Lab | Week | Data | Change from the old lab |
|---|---|---|---|
| 1 | 2 | Diabetes | Adds a baseline and two reflection questions on test-set reuse |
| 2 | 4 | California housing, Diamonds | Replaces Boston Housing |
| 3 | 6 | Heart disease | Fixes a 5:1 cost ratio for threshold choice; adds a recommendation |
| 4 | 8 | Census income | Adds coefficient inspection and a leakage question |
| 5 | 10 | Forest cover | Uses `GridSearchCV`; adds randomized search |
| 6 | 12 | Forest cover | Adds LightGBM, an optional SVM part for 508 students, and timing |
| 7 | 13 | Ames housing | Adds an Optuna-tuned LightGBM model |
| 8 | 15 | Forest cover, Fashion-MNIST | Adds a dense baseline and a reflection |

## Still to do

- Revise the lesson notebooks to match the new lessons, and add Colab links to the lessons and the Resources page.
- Write the lab notebooks and add their links.
- Confirm which `NNet` module (`nnet` or `nnet_new`) is current.
- Decide whether DSCI 508 students get extra work beyond the optional Lab 6 part.
- Add a syllabus or assessments page if wanted.
