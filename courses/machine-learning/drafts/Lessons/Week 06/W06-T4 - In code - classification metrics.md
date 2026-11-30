# Week 6: In code: classification metrics

**DSCI 408/508 Machine Learning** · Linear models and evaluation

This lesson calculates the metrics from this week with scikit-learn: confusion matrices, classification reports, ROC curves, AUC, and threshold selection. All of them are calculated from out-of-sample predictions.

## Setup and data

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, cross_val_predict
from sklearn.metrics import confusion_matrix, classification_report, roc_curve, RocCurveDisplay
```

We create an imbalanced binary dataset of 1,000 observations, about 10% of which are positive.

```python
X, y = make_classification(n_samples=1000, n_features=20, n_informative=4,
                           n_clusters_per_class=1, n_classes=10,
                           class_sep=0.8, random_state=2)
y = np.where(y == 1, 1, 0)
print(y.mean())
```

## Out-of-sample predictions

We use `cross_val_predict()` to get both class predictions and probability estimates for every observation.

```python
model = LogisticRegression(penalty=None, max_iter=1000)
cv_pred = cross_val_predict(model, X, y, cv=10)
cv_prob = cross_val_predict(model, X, y, cv=10, method='predict_proba')
print('CV accuracy:', np.mean(cv_pred == y))
```

## Confusion matrix and classification report

```python
pd.DataFrame(confusion_matrix(y, cv_pred))
```

```text
     0   1
0  891   8
1   83  18
```

```python
print(classification_report(y, cv_pred))
```

The report shows high precision but a recall of only 0.18 for class 1.

## Trying several thresholds

The positive-class probabilities are in the second column of `cv_prob`. The loop below applies thresholds from 0 to 1 and reports TPR, FPR, and accuracy for each.

```python
p = cv_prob[:, 1]
for t in np.arange(0, 1.01, 0.1):
    pred = (p >= t).astype(int)
    TP = np.sum((pred == 1) & (y == 1)); FN = np.sum((pred == 0) & (y == 1))
    FP = np.sum((pred == 1) & (y == 0)); TN = np.sum((pred == 0) & (y == 0))
    print(f't={t:.1f}  TPR={TP/(TP+FN):.3f}  FPR={FP/(FP+TN):.3f}  acc={(TP+TN)/len(y):.3f}')
```

As the threshold falls, TPR and FPR both rise. Accuracy is highest near the default threshold, which is one more reminder that the most accurate threshold is not necessarily the most useful one.

## ROC curve and AUC

`RocCurveDisplay.from_predictions()` draws the ROC curve and reports its AUC.

```python
RocCurveDisplay.from_predictions(y, p)
plt.plot([0, 1], [0, 1], linestyle='--', color='gray')
plt.show()
```

To estimate AUC by cross-validation directly, pass `scoring='roc_auc'`.

```python
print(cross_val_score(model, X, y, cv=10, scoring='roc_auc').mean())
```

## Choosing a threshold

The `roc_curve()` function returns arrays of FPR, TPR, and the threshold that produces each point. Each method from the previous lesson is then a line or two of NumPy.

```python
fpr, tpr, thresholds = roc_curve(y, p)

# Youden's J
i = np.argmax(tpr - fpr)
print("Youden's J threshold:", thresholds[i])

# Closest to the top-left corner
i = np.argmin(np.sqrt((1 - tpr) ** 2 + fpr ** 2))
print('Closest-to-corner threshold:', thresholds[i])

# Minimum expected cost, with misses 10 times as costly as false alarms
P = y.mean()
cost = 1 * fpr * (1 - P) + 10 * (1 - tpr) * P
i = np.argmin(cost)
print('Minimum-cost threshold:', thresholds[i])

# The highest threshold with a TPR of at least 0.8
i = np.argmax(tpr >= 0.8)
print('Threshold for TPR >= 0.8:', thresholds[i])
```

Once a threshold is chosen, we apply it to the probabilities from a fitted model in place of `predict()`.

```python
model.fit(X, y)
t = thresholds[i]
new_pred = (model.predict_proba(X[:10])[:, 1] >= t).astype(int)
print(new_pred)
```

## Multiclass metrics

The same tools work for more than two classes. The confusion matrix gets one row and column per class, the classification report lists every class, and `scoring='roc_auc_ovr'` averages one-vs-rest AUCs.

```python
X4, y4 = make_classification(n_samples=1000, n_features=20, n_informative=4,
                             n_clusters_per_class=1, n_classes=4, random_state=1)
pred4 = cross_val_predict(LogisticRegression(max_iter=1000), X4, y4, cv=10)
print(confusion_matrix(y4, pred4))
print(classification_report(y4, pred4))
```

## Key terms

- **confusion_matrix()**: A scikit-learn function that returns the confusion matrix for arrays of true and predicted labels.
- **classification_report()**: A scikit-learn function that prints precision, recall, F1 score, and support for each class.
- **roc_curve()**: A scikit-learn function that returns the false positive rates, true positive rates, and thresholds that make up an ROC curve.
