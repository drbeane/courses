# Week 11: Ensembles and voting

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

An ensemble combines the predictions of several models into one. Ensembles of trees are among the most accurate methods for tabular data. This lesson explains why combining models helps and describes the simplest kind of ensemble, the voting classifier.

## The wisdom of crowds

Suppose 100 people each guess the number of jelly beans in a jar. Individual guesses are often far off, some too high and some too low. But the average guess is usually much closer to the truth than most individuals, because their independent errors partly cancel out.

**Ensemble models** apply the same idea to machine learning. An ensemble trains several **base models** and combines their predictions. If the base models make different mistakes, the combined prediction can be more accurate and more stable than any one of them.

The key requirement is that the base models are different. An ensemble of 100 identical models makes the same mistakes 100 times. Ensemble methods therefore use various strategies to make their base models diverse, such as using different algorithms, training on different samples of the data, or training each model to fix the errors of the previous ones.

## Bias and variance

Two kinds of error help explain when ensembles help.

- A model has high **bias** if it is too rigid to capture the true pattern, so it is systematically wrong in the same way no matter what training data it gets. A depth-1 tree has high bias.
- A model has high **variance** if it is so flexible that it changes a lot depending on the particular training data it gets. A deep, unpruned tree has high variance: train it on a slightly different sample, and it may look completely different.

Underfitting goes with high bias, and overfitting goes with high variance. Different ensemble methods attack different kinds of error.

- **Averaging** many high-variance models reduces variance, because their idiosyncratic mistakes tend to cancel out. Random forests, in the next lesson, work this way.
- **Boosting** builds a sequence of simple, high-bias models, each correcting the errors of the ones before. This reduces bias. Gradient boosting, later this week, works this way.

## Voting classifiers

A **voting classifier** is the most direct kind of ensemble. It trains several models, often of different types, on the same data, and combines their predictions in one of two ways.

- **Hard voting**: Each model predicts a class, and the ensemble predicts the class that gets the most votes. Ties are broken by a fixed rule.
- **Soft voting**: Each model estimates the probability of each class, the ensemble averages those probabilities, and it predicts the class with the highest average.

Soft voting is usually preferred, because it accounts for how confident each model is. A model that is 51% sure gets almost no say, while a model that is 99% sure gets a strong one. For example, suppose three models estimate the probability of class 1 for an observation as 0.45, 0.48, and 0.95. Hard voting predicts class 0, since two of the three models favor it. Soft voting averages the probabilities to about 0.63 and predicts class 1.

Scikit-learn provides a `VotingClassifier` class, and the equivalent `VotingRegressor` averages numerical predictions. A voting ensemble of, say, a logistic regression, a decision tree, and a K-nearest neighbors model can outperform each of them, especially when they are about equally accurate and make different kinds of mistakes.

## The cost of ensembles

Ensembles are not free. They take longer to train and to make predictions, since every base model must run. They are also harder to interpret. A single shallow tree can be read as a set of rules, but an ensemble of 500 trees cannot. Feature importances can still summarize which features an ensemble relies on, but the clear, step-by-step explanation of a single tree is lost.

## Key terms

- **Ensemble model**: A model that combines the predictions of several base models, often producing more accurate and stable predictions than any one of them.
- **Base model**: One of the individual models that make up an ensemble.
- **Bias**: Error that comes from a model being too rigid to capture the true pattern, so that it is wrong in a consistent way.
- **Variance**: Error that comes from a model being so sensitive to its training data that it would change substantially if trained on a different sample.
- **Hard voting**: Combining classifiers by predicting the class chosen by the most base models.
- **Soft voting**: Combining classifiers by averaging their estimated class probabilities and predicting the class with the highest average.
