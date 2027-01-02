# Week 3: Validation sets

**DSCI 408/508 Machine Learning** · Foundations

Last week, we chose a tree's depth by comparing test scores, and we noted that this makes the winning test score somewhat optimistic. This lesson explains why that happens and introduces the standard remedy, which is to hold back a third part of the data called a validation set.

## Why the best score is too high

A score measured on held-back data is an estimate, and every estimate has some error. Suppose a model's true accuracy on new data is 80%. If we score it on 100 test observations, we will not see exactly 80 correct predictions every time. Depending on which 100 observations landed in the test set, we might see 76, or 83. The score is the true accuracy plus or minus some luck.

For a single model chosen in advance, this luck is as likely to help as to hurt, so the test score is a fair estimate. The situation changes when we compare many models and keep the one with the highest score. Consider the following thought experiment.

- We have 15 candidate models, and every one of them has a true accuracy of exactly 80%.
- We score each one on its own random set of 100 observations.
- We report the highest of the 15 scores.

Every model is equally good, so the honest answer is 80%. But the highest of 15 noisy scores will nearly always be above 80%. A simulation of this experiment gives an average reported score of about 87%, and the reported score is 85% or higher in nearly nine out of every ten repetitions.

Nothing went wrong with any single score. The problem is the act of choosing. When we pick the model with the highest score, we tend to pick a model that was both good and lucky, and the luck will not carry over to new data. This effect is sometimes called **selection bias**, or the optimism of the best score.

In practice the effect is usually smaller than in the thought experiment, because the candidates are scored on the same test set and their scores tend to rise and fall together. It is larger when the test set is small, when there are many candidates, and when the candidates are close in quality. In Lab 1, you will measure it directly.

## Three sets with three jobs

The remedy is to separate the two jobs that the test set was doing. We used it to choose a model, and we also used it to estimate how well that model will perform. If we give each job its own data, the estimate is no longer affected by the choice.

We therefore split the labeled data into three parts, each with one job.

- The **training set** is used to fit each candidate model.
- The **validation set** is used to compare the candidates and choose among them.
- The **test set** is used once, at the end, to estimate the performance of the model that was chosen.

![A bar divided into a training set holding 60 percent of the observations, a validation set holding 20 percent, and a test set holding 20 percent.](/images/ml-train-val-test.png)

A split of 60%, 20%, and 20% is common, although the proportions vary. With very large datasets, the validation and test sets can be much smaller fractions, because even 1% of a million observations is enough to give a precise score.

The chosen model's validation score is still optimistic, for the reason described above. That no longer matters, because we do not report it. The test set played no part in the choice, so the chosen model had no opportunity to benefit from luck on the test observations. Its test score is a fair estimate.

## The workflow

The steps below describe the full procedure, in order.

1. Shuffle the labeled data and split it into training, validation, and test sets. For classification, stratify the splits.
2. Fit each candidate model to the training set.
3. Score each candidate on the validation set, and choose the one with the best validation score.
4. Score the chosen model on the test set. This is the performance estimate that we report.
5. Retrain the chosen model on all of the labeled data before using it on new observations.

The choice among candidates in Step 3 is called **model selection**. The candidates might be different values of a hyperparameter, different learning algorithms, or different sets of features. The same procedure applies to all of them.

## An example

We can repeat last week's search for a tree depth on the credit card data with three sets. The 30,000 customers are split into 18,000 for training, 6,000 for validation, and 6,000 for testing. The table below shows the scores for a few of the candidate depths.

| Maximum depth | Training accuracy | Validation accuracy |
|---|---|---|
| 2 | 0.821 | 0.819 |
| 3 | 0.824 | 0.819 |
| 5 | 0.827 | 0.817 |
| 8 | 0.841 | 0.812 |
| 12 | 0.879 | 0.793 |
| 16 | 0.923 | 0.773 |

The training accuracy rises with every increase in depth, while the validation accuracy peaks early and then falls. A depth of 3 has the highest validation accuracy, at 0.8193, so it is the model we choose. Only now do we score it on the test set, where its accuracy is 0.8178.

The two numbers are close here because the validation set is large and the shallow trees are nearly tied. With only a few hundred observations, the validation score of a chosen model can be several percentage points above its test score.

## Protecting the test set

The test score is a fair estimate only as long as the test set stays out of every decision. The guidelines below help keep it that way.

- **Split first.** Set the test set aside before exploring models, and do not look at it while you work.
- **Score once.** Use the test set on the single model that you have chosen.
- **Do not go back.** If the test score is disappointing and you respond by changing the model and testing again, the test set has started to influence your choices. It is then acting as a second validation set, and its score will become optimistic in the same way.

In a course, it is easy to treat the test set casually, because nothing depends on the result. In professional work, the reported score often determines whether a model is put to use, so an optimistic estimate can be costly.

## What the validation set costs

A validation set solves one problem and leaves two others.

- **Less data for training.** Every observation set aside for validation or testing is one that the model cannot learn from. With a small dataset, a model trained on 60% of the data might be noticeably worse than one trained on 80%.
- **A noisy choice.** The validation score depends on which observations landed in the validation set. With a small validation set, the best candidate can change from one random split to another.

Both problems are most serious with small datasets. The next lesson introduces K-fold cross-validation, which reduces them by letting every observation take a turn in the validation set.

## Key terms

- **Validation set**: A portion of the labeled data held back from training and used to compare candidate models and choose among them.
- **Model selection**: Choosing among candidate models, such as different hyperparameter values or different learning algorithms, by comparing their scores on data held back from training.
- **Selection bias**: The tendency of the best score among several candidates to overstate that candidate's true performance, because the winner was chosen partly for being lucky on the data used to compare them.
- **Three-way split**: A division of the labeled data into a training set, a validation set, and a test set, so that fitting, choosing, and final scoring each use different observations.
