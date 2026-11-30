# Week 1: Regression and classification

**DSCI 408/508 Machine Learning** · Foundations

Supervised learning tasks fall into two groups, depending on what kind of label is being predicted. This lesson defines regression and classification and shows how models for each one can differ.

## Two kinds of label

A supervised learning task is called a **regression** task if its label is a continuous number, and a **classification** task if its label is one of a fixed set of categories, called **classes**.

Examples of regression tasks include the following.

- Predicting a person's credit score.
- Predicting the sale price of a home.
- Predicting a patient's blood pressure.
- Predicting the fuel efficiency of a car from its weight and engine size.

Examples of classification tasks include the following.

- Predicting whether a loan is high risk or low risk.
- Predicting the species of a flower from measurements of its petals.
- Recognizing handwritten digits, where the classes are 0 through 9.
- Deciding whether an email is spam.

When a classification task has exactly two classes, it is called **binary classification**. When it has three or more, it is called **multiclass classification**.

The type of label is not always obvious from the data. Labels are sometimes stored as numbers even when they represent categories. A dataset might record a flower's species as 0, 1, or 2, but those numbers are only codes, so predicting species is still classification. A useful test is to ask whether an answer can be "close." A predicted price of \$301,000 for a house that sold for \$300,000 is nearly right, but predicting species 1 for a flower of species 2 is simply wrong.

## Models as prediction functions

A trained supervised model can be thought of as a function. It takes the feature values for an observation as input and returns a predicted label.

- A regression model returns a number. With one feature, we can draw it as a curve over the feature's axis.
- A classification model returns a class. With two features, we can draw it as a map that colors each point in the plane by the class the model would predict there. The places where the predicted class changes form the model's **decision boundary**.

Different learning algorithms produce differently shaped models, even from the same data. Some produce straight lines and flat boundaries, while others produce curves and irregular regions. In the figure below, three classification models trained on the same two-class dataset draw very different boundaries.

![The same two-class dataset classified by three models. Logistic regression draws a straight boundary, a decision tree draws boxy regions, and a nearest-neighbors model draws a smooth curved boundary.](/images/ml-three-models.png)

Which shape is best depends on the data. A model that is too rigid will miss real patterns, while a model that is too flexible will chase noise in the particular examples it was trained on. Choosing and tuning models to strike that balance is a theme of the whole course.

## Probabilities as well as classes

Many classification models can do more than name a class. They can also estimate the probability of each class. A model screening loan applications might estimate a 0.82 probability of repayment and a 0.18 probability of default for one applicant. These probability estimates are often more useful than the bare prediction, because they show how confident the model is and let us choose how cautious to be. Week 6 returns to this idea.

## Key terms

- **Regression**: A supervised learning task in which the label is a continuous number, such as a price or a temperature.
- **Classification**: A supervised learning task in which the label is one of a fixed set of categories, such as "spam" or "not spam."
- **Class**: One of the possible values of the label in a classification task.
- **Binary classification**: A classification task with exactly two classes.
- **Multiclass classification**: A classification task with three or more classes.
- **Decision boundary**: The set of points where a classification model's predicted class changes from one class to another.
