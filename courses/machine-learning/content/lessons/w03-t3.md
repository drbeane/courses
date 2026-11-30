# Week 3: In code: cross-validation

**DSCI 408/508 Machine Learning** · Foundations

This lesson carries out K-fold cross-validation in Python, first by hand and then with scikit-learn's `cross_val_score()` and `cross_val_predict()` functions.

## Setup

```python
import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score, cross_val_predict
```

We will use a synthetic dataset with 200 observations, 10 features, and 3 classes. The `make_classification()` function generates data like this for experiments.

```python
N = 200
X, y = make_classification(n_samples=N, n_features=10, n_informative=3,
                           n_classes=3, class_sep=2, random_state=1)
print(X.shape, y.shape)
```

## Cross-validation by hand

To see exactly what cross-validation does, we can carry out 5-fold CV with a loop. Each pass selects one fold as the validation set, trains on the rest, and records the validation accuracy.

```python
folds = 5
fold_size = N // folds
scores = []

for i in range(folds):
    sel = np.zeros(N, dtype=bool)
    sel[fold_size * i : fold_size * (i + 1)] = True

    model = LogisticRegression()
    model.fit(X[~sel], y[~sel])
    scores.append(model.score(X[sel], y[sel]))

print(np.round(scores, 3))
print(np.mean(scores))
```

This simple version takes the folds in order and does not stratify them, so it works only because the data is already in random order.

## cross_val_score()

The `cross_val_score()` function does all of this in one line. It takes an untrained model, the features, the labels, and the number of folds, and it returns one score per fold.

```python
model = LogisticRegression()
scores = cross_val_score(model, X, y, cv=5)
print(scores.round(3))
print(scores.mean())
```

A few optional arguments are worth knowing.

- **`n_jobs`** sets how many processor cores to use. Setting `n_jobs=-1` uses all of them, which can make cross-validation much faster.
- **`scoring`** chooses the metric. By default, classifiers are scored by accuracy and regression models by $r^2$. Other metrics are chosen by name, such as `scoring='roc_auc_ovr'` for multiclass AUC, which Week 6 explains.

```python
auc = cross_val_score(model, X, y, cv=5, scoring='roc_auc_ovr', n_jobs=-1)
print(auc.mean())
```

## Choosing a hyperparameter with cross-validation

Last week, we chose a tree depth by scoring each candidate on the test set. Here is the same search using CV scores on the credit card data instead.

```python
credit = pd.read_csv('dsci_408/data/credit_card_default.csv').sample(frac=1, random_state=1)
Xc = credit.iloc[:, :-1]
yc = credit.default.values

depths = range(2, 17)
cv_scores = []
for d in depths:
    tree = DecisionTreeClassifier(max_depth=d, random_state=1)
    cv_scores.append(cross_val_score(tree, Xc, yc, cv=10, n_jobs=-1).mean())

best = int(np.argmax(cv_scores))
print(f'Best depth: {depths[best]}, CV accuracy: {cv_scores[best]:.4f}')
```

```text
Best depth: 4, CV accuracy: 0.8204
```

Depths 3 and 4 score almost the same, and both sit well above the deep trees. Notice that we never touched a test set. If we had kept one aside, we could now score the depth-4 tree on it once for a final estimate.

## cross_val_predict()

The `cross_val_predict()` function returns an out-of-sample prediction for every observation. It splits the data into folds, trains a model for each fold, and predicts that fold with the model that did not see it.

```python
cv_pred = cross_val_predict(LogisticRegression(), X, y, cv=5)
print(np.mean(cv_pred == y))
```

Setting `method='predict_proba'` returns out-of-sample probability estimates instead.

```python
cv_prob = cross_val_predict(LogisticRegression(), X, y, cv=5, method='predict_proba')
print(cv_prob[:5].round(3))
```

These arrays are the raw material for the evaluation tools in Week 6. For example, the code below counts how often each true class was predicted as each other class.

```python
from sklearn.metrics import confusion_matrix
pd.DataFrame(confusion_matrix(y, cv_pred))
```

## Key terms

- **cross_val_score()**: A scikit-learn function that carries out K-fold cross-validation for a model and returns one validation score per fold.
- **cross_val_predict()**: A scikit-learn function that returns out-of-sample predictions, or probability estimates, for every observation using K-fold cross-validation.
- **n_jobs**: An argument to many scikit-learn functions that sets the number of processor cores to use. A value of -1 uses all available cores.
