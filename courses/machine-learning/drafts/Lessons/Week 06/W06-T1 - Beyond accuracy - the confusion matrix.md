# Week 6: Beyond accuracy: the confusion matrix

**DSCI 408/508 Machine Learning** · Linear models and evaluation

Accuracy is the most familiar way to score a classifier, but it can hide serious problems. This lesson explains when accuracy misleads and introduces the confusion matrix and the classification rates calculated from it.

## When accuracy misleads

Accuracy is easy to understand. Saying that a model is 80% accurate tells anyone that it is right four times out of five. But accuracy can give a misleading picture when the classes are **imbalanced**, meaning that one class is much more common than the other.

Consider a model meant to detect a rare medical condition that affects 0.1% of people. A "model" that ignores its inputs and always predicts "healthy" would be 99.9% accurate, yet it would never detect a single case, which is the only thing it was built to do. Accuracy alone cannot tell us that.

Accuracy also treats every mistake as equally bad. In practice, different mistakes often have very different costs. Missing a case of cancer is usually much worse than ordering one unnecessary follow-up test.

## The confusion matrix

A **confusion matrix** shows how a classifier's predictions line up with the true classes. It has one row for each true class and one column for each predicted class. Each cell counts the observations with that true class and that prediction. The correct predictions fall along the main diagonal, and every other cell counts a particular kind of mistake.

For a binary problem, we call one class **positive**, usually the one we are trying to detect, and the other **negative**. The four cells then have names.

|  | Predicted negative | Predicted positive |
|---|---|---|
| **Actually negative** | True negatives (TN) | False positives (FP) |
| **Actually positive** | False negatives (FN) | True positives (TP) |

- A **true positive** is a positive observation correctly predicted as positive.
- A **false positive** is a negative observation wrongly predicted as positive. It is a false alarm.
- A **true negative** is a negative observation correctly predicted as negative.
- A **false negative** is a positive observation wrongly predicted as negative. It is a miss.

As an example, a logistic regression model evaluated with cross-validation on 1,000 observations, of which 101 are positive, produced the matrix below.

|  | Predicted 0 | Predicted 1 |
|---|---|---|
| **Actually 0** | TN = 891 | FP = 8 |
| **Actually 1** | FN = 83 | TP = 18 |

Its accuracy is $(891 + 18)/1000 = 0.909$, which sounds good. But it found only 18 of the 101 positives. The confusion matrix makes this obvious, while accuracy hides it.

## Classification rates

Several rates summarize the confusion matrix. The four below divide by the number of observations that are actually in a class, so they describe how the model treats each class.

- **True positive rate**, also called **recall** or **sensitivity**: Of the actual positives, what proportion did the model catch? $\text{TPR} = \text{TP}/(\text{TP} + \text{FN})$. In the example, $18/101 \approx 0.18$.
- **False negative rate**, also called the **miss rate**: Of the actual positives, what proportion did the model miss? $\text{FNR} = \text{FN}/(\text{TP} + \text{FN}) = 1 - \text{TPR}$.
- **True negative rate**, also called **specificity**: Of the actual negatives, what proportion did the model correctly clear? $\text{TNR} = \text{TN}/(\text{TN} + \text{FP})$. In the example, $891/899 \approx 0.99$.
- **False positive rate**: Of the actual negatives, what proportion did the model wrongly flag? $\text{FPR} = \text{FP}/(\text{TN} + \text{FP}) = 1 - \text{TNR}$.

Two more rates divide by the number of predictions in a class, so they describe how far to trust a prediction.

- **Positive predictive value**, also called **precision**: Of the positive predictions, what proportion were correct? $\text{PPV} = \text{TP}/(\text{TP} + \text{FP})$. In the example, $18/26 \approx 0.69$.
- **Negative predictive value**: Of the negative predictions, what proportion were correct? $\text{NPV} = \text{TN}/(\text{TN} + \text{FN})$.

## More than two classes

A confusion matrix for $M$ classes has $M$ rows and $M$ columns, and the off-diagonal cells show which classes the model tends to confuse with which. To calculate rates for one class, we treat it as the positive class and lump all the others together as negative. Each class then has its own recall, precision, and so on.

## Using out-of-sample predictions

A confusion matrix built from training predictions inherits the optimism of training scores. It is better to build it from out-of-sample predictions, either on a test set or from `cross_val_predict()`, so that it reflects how the model will treat new observations.

## Key terms

- **Imbalanced classes**: A classification dataset in which some classes are much more common than others.
- **Confusion matrix**: A table that counts a classifier's predictions by true class (rows) and predicted class (columns).
- **True positive**: A positive observation that the model correctly predicts as positive.
- **False positive**: A negative observation that the model wrongly predicts as positive, also called a false alarm.
- **False negative**: A positive observation that the model wrongly predicts as negative, also called a miss.
- **True negative**: A negative observation that the model correctly predicts as negative.
- **Specificity**: The proportion of actual negatives that a model correctly predicts as negative, $\text{TN}/(\text{TN}+\text{FP})$. It is also called the true negative rate.
- **False positive rate**: The proportion of actual negatives that a model wrongly predicts as positive, $\text{FP}/(\text{TN}+\text{FP})$.
