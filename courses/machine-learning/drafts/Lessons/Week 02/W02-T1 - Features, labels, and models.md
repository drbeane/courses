# Week 2: Features, labels, and models

**DSCI 408/508 Machine Learning** · Foundations

This lesson describes the parts of a supervised learning problem and the steps involved in solving one. The rest of the course fills in each step in more detail.

## The parts of a supervised learning problem

The goal of a supervised learning task is to produce a **model** that predicts the value of a label $y$ from the values of some features $x^{(1)}, x^{(2)}, \ldots, x^{(p)}$. The model is trained on a **labeled dataset**, which contains several observations. Each observation has a value for every feature and a correct value for the label.

As a concrete example, consider a dataset of 30,000 credit card customers. For each customer, we know their credit limit, age, recent bill amounts, recent payments, and whether they had a history of late payments. We also know whether they went on to **default**, meaning they failed to make a required payment. If we want to predict default for new customers, then default is the label and the other columns are features. Because the label has two values, this is a binary classification task.

It helps to separate three ideas that are easy to blur together.

- A **learning algorithm** is a general procedure, such as "fit a decision tree" or "fit a logistic regression." It does not depend on any particular dataset.
- **Training**, also called **fitting**, is running a learning algorithm on a particular labeled dataset.
- A **model** is what training produces. It is a specific prediction function, with specific numbers filled in, that we can apply to new observations.

## Feature and label arrays

Learning algorithms in scikit-learn expect the data in two pieces.

- The **feature array**, usually named `X`, is a two-dimensional array with one row per observation and one column per feature.
- The **label array**, usually named `y`, is a one-dimensional array with one label per observation.

The rows of `X` and `y` must line up, so that row $i$ of `X` holds the features for the observation whose label is `y[i]`. For the credit card data, `X` has shape `(30000, 23)` and `y` has shape `(30000,)`.

## The workflow

Supervised learning projects vary a great deal, but most follow the outline below. The steps are listed in the order they are usually carried out, though in practice we often loop back to earlier steps.

1. **Explore the data.** Check its size, look for missing values, and look at how the labels are distributed. For the credit card data, about 78% of customers paid and about 22% defaulted, so a model that predicts "paid" for everyone would already be 78% accurate. Knowing this baseline keeps us from being impressed by a model that does no better.
2. **Prepare the data.** Choose the features, encode categories as numbers, fill in missing values, and put the features on similar scales where needed. Weeks 7 and 8 cover these steps.
3. **Set data aside for evaluation.** Hold back some labeled data that the model will not train on, so that we can check how it does on observations it has never seen. The next lesson explains why this matters.
4. **Train candidate models.** Fit one or more learning algorithms, often with several settings each.
5. **Evaluate and compare.** Score the candidates on the held-back data and choose the best.
6. **Train the final model and apply it.** Refit the chosen model and use it to make predictions for new observations.

## Predictions and probabilities

Once a model is trained, it can be applied to any observation that has the same features. For a classification model, there are usually two kinds of output.

- A **class prediction**, such as "default" or "paid."
- A set of **class probability estimates**, such as 0.23 for default and 0.77 for paid.

The class prediction is usually the class with the highest estimated probability. In Week 6, we will see that choosing a different cutoff can sometimes produce more useful predictions.

## Scoring a model

To compare models, we need a number that summarizes how well each one does. For classification, the simplest such number is **accuracy**, the proportion of observations for which the model predicts the correct class. For regression, a common choice is $r^2$, which Week 4 introduces. Accuracy is easy to understand, but it can be misleading when one class is much more common than another, as the 78% baseline above shows. Week 6 covers better alternatives for that situation.

## Key terms

- **Labeled dataset**: A dataset in which every observation includes the correct value of the label, used to train and evaluate supervised models.
- **Training**: Running a learning algorithm on a labeled dataset to produce a model. It is also called fitting.
- **Feature array**: A two-dimensional array, usually named `X`, with one row per observation and one column per feature.
- **Label array**: A one-dimensional array, usually named `y`, holding one label for each row of the feature array.
- **Accuracy**: The proportion of observations for which a classification model predicts the correct class.
- **Baseline**: A simple reference score, such as the accuracy of always predicting the most common class, that a useful model should beat.
