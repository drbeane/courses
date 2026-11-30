# Week 6: Precision, recall, and F1

**DSCI 408/508 Machine Learning** · Linear models and evaluation

Of all the rates calculated from a confusion matrix, precision and recall are the two most often reported. This lesson explains what each one measures, why they pull against each other, and how the F1 score combines them.

## Precision and recall

**Precision** and **recall** are both about the positive class, but they look at it from opposite directions.

$$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}} \qquad \text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}$$

- **Precision** answers the question "When the model says positive, how often is it right?" It estimates the probability that a positive prediction is correct.
- **Recall** answers the question "Of all the real positives, how many does the model find?" It estimates the probability that a positive observation will be caught.

A spam filter makes the difference concrete. High precision means that messages sent to the spam folder really are spam, so you rarely lose a real email. High recall means that most spam gets caught, so little reaches your inbox. Which matters more depends on the application.

- **Recall matters most** when missing a positive is costly, as in screening for a disease, detecting fraud, or finding defective parts. A follow-up check can sort out false alarms, but a missed case may never be caught.
- **Precision matters most** when false alarms are costly, as in deciding which emails to hide, which transactions to block outright, or which people to flag for an investigation.

## The trade-off

Precision and recall usually pull against each other. A classifier that flags more observations as positive will catch more real positives, which raises recall, but it will also raise more false alarms, which tends to lower precision. A classifier that flags fewer observations does the reverse.

The extremes show this clearly. A model that predicts positive for every observation has perfect recall, because it misses nothing, but its precision equals the proportion of positives in the data. A model that predicts positive only for the one case it is surest about might have perfect precision, but very low recall.

Because of this trade-off, reporting only one of the two can be misleading. A model with 99% recall is not impressive if its precision is 2%.

## The F1 score

The **F1 score** combines precision and recall into a single number. It is their **harmonic mean**:

$$F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$

The harmonic mean is closer to the smaller of the two values than an ordinary average would be. A model with precision 0.9 and recall 0.1 has an ordinary average of 0.5, but an F1 score of only 0.18. This makes F1 high only when both precision and recall are reasonably high, which is usually what we want.

F1 treats precision and recall as equally important. When one matters more, a different summary, or a direct look at both, is more appropriate.

## Classification reports

For each class, scikit-learn's `classification_report()` function lists precision, recall, F1, and the **support**, which is the number of observations actually in that class. For the imbalanced example from the previous lesson, it shows the following.

```text
              precision    recall  f1-score   support
           0       0.91      0.99      0.95       899
           1       0.69      0.18      0.28       101
    accuracy                           0.91      1000
```

The report makes the problem plain. The model is excellent at recognizing class 0, but it catches only 18% of class 1.

The report also includes two averages across classes. The **macro average** treats every class equally, while the **weighted average** weights each class by its support. With imbalanced classes, the macro average gives a better sense of how the model does on the rare class.

## Changing the threshold

The low recall above does not mean the model is useless. A classifier like logistic regression estimates a probability for each observation, and by default it predicts positive when that probability is at least 0.5. This cutoff is called the **classification threshold**. Lowering it, say to 0.2, makes the model predict positive more often, which raises recall at the cost of precision. The next lesson shows how to see all possible thresholds at once and how to choose among them.

## Key terms

- **Precision**: The proportion of a model's positive predictions that are correct, $\text{TP}/(\text{TP}+\text{FP})$. It is also called the positive predictive value.
- **Recall**: The proportion of actual positives that a model correctly predicts as positive, $\text{TP}/(\text{TP}+\text{FN})$. It is also called sensitivity or the true positive rate.
- **F1 score**: The harmonic mean of precision and recall, which is high only when both are high.
- **Support**: In a classification report, the number of observations that actually belong to a class.
- **Classification threshold**: The probability above which a classifier predicts the positive class. The default is usually 0.5.
