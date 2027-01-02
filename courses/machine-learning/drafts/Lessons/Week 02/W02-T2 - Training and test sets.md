# Week 2: Training and test sets

**DSCI 408/508 Machine Learning** · Foundations

A model is useful only if it makes good predictions for observations it has never seen. This lesson explains why a model's score on its own training data is not enough, and how holding back a test set gives a more honest estimate.

## Training performance can mislead

Suppose we train a decision tree on all 30,000 credit card customers and then score it on those same customers. A deep tree might reach 95% accuracy. That sounds impressive, but it answers the wrong question. We already know whether these customers defaulted. What we want to know is how well the model will do for the next customer who applies.

A flexible model can memorize details of its training data, including details that are only coincidence. For example, a tree might learn that customers with a credit limit of exactly \$137,000 and age 41 always paid, simply because the one such customer in the data paid. Rules like this raise the training score but do not hold for new customers. When a model learns the noise in its training data rather than the general pattern, we say it is **overfitting**.

The ability of a model to perform well on new data is called **generalization**. Because training scores reward memorization, they usually give an overly optimistic picture of how a model will generalize.

## Holding back a test set

The simplest fix is to split the labeled data into two parts before training.

- The **training set** is used to fit the model.
- The **test set** is held back and used only to score the model.

Because the model never sees the test set during training, its score on the test set estimates how it would do on new observations. A common split puts 80% of the observations in the training set and 20% in the test set.

![A bar divided into a training set holding 80 percent of the observations and a test set holding 20 percent.](/images/ml-train-test.png)

A few details make the split more reliable.

- **Shuffle first.** If the data is sorted in some way, such as by date or by label, an unshuffled split could put all of one kind of observation in the test set.
- **Stratify for classification.** A **stratified** split keeps the proportion of each class the same in both sets. With 22% defaults overall, both the training and test sets will have about 22% defaults.
- **Fix the random seed.** Setting a random state makes the split repeatable, so others can reproduce your results.

## Comparing training and test scores

Looking at the training and test scores together tells us more than either one alone. The table below shows two decision trees trained on the credit card data. The first is limited to a maximum depth of 3, and the second is allowed a maximum depth of 20.

| Model | Training accuracy | Test accuracy |
|---|---|---|
| Decision tree, depth 3 | 0.823 | 0.818 |
| Decision tree, depth 20 | 0.949 | 0.767 |

The deep tree looks far better on the training data, but it is worse on the test set, where it falls below the 78% baseline. The large gap between its two scores is a sign of overfitting. The shallow tree's scores are close together, which suggests that its training score is a fair guide to its performance on new data. It beats the baseline by about four percentage points, which is a modest gain and is itself useful to know.

## Using the test set to choose settings

Many learning algorithms have settings that must be chosen before training, such as the maximum depth of a decision tree. These settings are called **hyperparameters**. A natural approach is to train one model for each candidate value, score each on the test set, and keep the best.

This approach will usually find a reasonable value, but it has a subtle flaw. Once the test set has been used to choose among models, it is no longer completely unseen. The winning model was picked partly because it happened to do well on those particular test observations, so its test score is now somewhat optimistic. With many candidates or a small test set, the effect can be noticeable.

For this week, we will accept that flaw so that we can see the whole workflow once. Next week, we will measure how large the effect is and look at two ways to avoid it. The first is to hold back a third part of the data, called a validation set, and the second is cross-validation.

## The final model

After choosing a model, we usually retrain it on all of the labeled data, combining the training and test sets. More data generally produces a better model. The score we report for this final model is the one estimated earlier on held-back data. Its score on the full dataset, which it has now seen, says little about how it will do on new observations.

## Key terms

- **Training set**: The portion of the labeled data used to fit a model.
- **Test set**: A portion of the labeled data held back from training and used only to estimate how a model will perform on new observations.
- **Overfitting**: Learning patterns that are specific to the training data, including noise, so that a model scores well on its training data but worse on new data.
- **Generalization**: A model's ability to make accurate predictions for observations that were not in its training data.
- **Stratified split**: A split of the data that keeps the proportion of each class the same in every part.
- **Hyperparameter**: A setting that controls a learning algorithm and is chosen before training, such as the maximum depth of a decision tree.
