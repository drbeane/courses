# Week 3: In code: validation sets and cross-validation

**DSCI 408/508 Machine Learning** · Foundations

This lesson repeats last week's search for a tree depth on the credit card data, first with a validation set and then with K-fold cross-validation. The cross-validation is carried out by hand, and then with scikit-learn's `cross_val_score()` and `cross_val_predict()` functions.

## Setup

```python
import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split, cross_val_score, cross_val_predict
```

We load and shuffle the credit card data and separate the features from the label, as we did last week.

```python
credit = pd.read_csv('dsci_408/data/credit_card_default.csv').sample(frac=1, random_state=1)
X = credit.iloc[:, :-1].values
y = credit.default.values
```

## A three-way split

scikit-learn has no function that splits data into three parts, so we call `train_test_split()` twice. The first call sets aside 20% of the data as the test set. The second call splits the remaining 80% into a training set and a validation set. Setting `test_size=0.25` in the second call takes a quarter of that 80%, which is 20% of the full dataset.

```python
X_rest, X_test, y_rest, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=1
)
X_train, X_val, y_train, y_val = train_test_split(
    X_rest, y_rest, test_size=0.25, stratify=y_rest, random_state=1
)
print(X_train.shape, X_val.shape, X_test.shape)
```

```text
(18000, 23) (6000, 23) (6000, 23)
```

We keep `X_rest` and `y_rest`, which hold the training and validation sets together, because we will need them later in the lesson.

## Choosing a depth with the validation set

The loop below is the same as last week's, with one change. Each tree is scored on the validation set, and the test set is not used.

```python
depths = range(2, 17)
val_scores = []
for d in depths:
    tree = DecisionTreeClassifier(max_depth=d, random_state=1)
    tree.fit(X_train, y_train)
    val_scores.append(tree.score(X_val, y_val))

best = int(np.argmax(val_scores))
print(f'Best depth: {depths[best]}, validation accuracy: {val_scores[best]:.4f}')
```

```text
Best depth: 3, validation accuracy: 0.8193
```

Now that the depth has been chosen, we score that one model on the test set.

```python
chosen = DecisionTreeClassifier(max_depth=3, random_state=1)
chosen.fit(X_train, y_train)
print(f'Test accuracy: {chosen.score(X_test, y_test):.4f}')
```

```text
Test accuracy: 0.8178
```

The test accuracy of 0.8178 is the number we would report. It is slightly below the validation accuracy, as we would expect for a model that was chosen for having the best validation score.

## Cross-validation by hand

To see exactly what cross-validation does, we can carry out 5-fold CV with a loop. We apply it to `X_rest` and `y_rest`, so the test set stays out of it. Each pass selects one fold as the validation set, trains a depth-3 tree on the other four folds, and records the validation accuracy.

```python
N = len(y_rest)
folds = 5
fold_size = N // folds
scores = []

for i in range(folds):
    sel = np.zeros(N, dtype=bool)
    sel[fold_size * i : fold_size * (i + 1)] = True

    model = DecisionTreeClassifier(max_depth=3, random_state=1)
    model.fit(X_rest[~sel], y_rest[~sel])
    scores.append(model.score(X_rest[sel], y_rest[sel]))

print(np.round(scores, 4))
print(round(np.mean(scores), 4))
```

```text
[0.824  0.8202 0.8219 0.8196 0.8233]
0.8218
```

The five scores range from 0.8196 to 0.8240, which shows how much a single validation score can move from one split to another even with 4,800 observations in each fold. Their average, 0.8218, is the CV score.

This simple version takes the folds in order and does not stratify them, so it works only because the data is already in random order.

## cross_val_score()

The `cross_val_score()` function does all of this in one line. It takes an untrained model, the features, the labels, and the number of folds, and it returns one score per fold.

```python
model = DecisionTreeClassifier(max_depth=3, random_state=1)
scores = cross_val_score(model, X_rest, y_rest, cv=5)
print(scores.round(4))
print(scores.mean().round(4))
```

```text
[0.824  0.8206 0.8235 0.816  0.8244]
0.8217
```

The scores differ a little from the ones we calculated by hand, because `cross_val_score()` uses stratified folds for a classifier.

A few optional arguments are worth knowing.

- **`n_jobs`** sets how many processor cores to use. Setting `n_jobs=-1` uses all of them, which can make cross-validation much faster.
- **`scoring`** chooses the metric. By default, classifiers are scored by accuracy and regression models by $r^2$. Other metrics are chosen by name, such as `scoring='roc_auc'` for the area under the ROC curve, which Week 6 explains.

```python
auc = cross_val_score(model, X_rest, y_rest, cv=5, scoring='roc_auc', n_jobs=-1)
print(auc.mean().round(4))
```

```text
0.7333
```

## Choosing a hyperparameter with cross-validation

Here is the search for a tree depth once more, this time comparing CV scores. Because cross-validation makes its own validation folds, we give it `X_rest` and `y_rest`, which is all of the data outside the test set.

```python
cv_scores = []
for d in depths:
    tree = DecisionTreeClassifier(max_depth=d, random_state=1)
    cv_scores.append(cross_val_score(tree, X_rest, y_rest, cv=10, n_jobs=-1).mean())

best = int(np.argmax(cv_scores))
print(f'Best depth: {depths[best]}, CV accuracy: {cv_scores[best]:.4f}')
```

```text
Best depth: 3, CV accuracy: 0.8212
```

Depths 2 through 5 score almost the same, and all of them sit well above the deep trees. Cross-validation agrees with the validation set on a depth of 3. With a smaller dataset, the two methods would disagree more often, and the CV result would be the more trustworthy of the two.

The chosen model can now be trained on all of `X_rest` and scored once on the test set.

```python
final = DecisionTreeClassifier(max_depth=3, random_state=1)
final.fit(X_rest, y_rest)
print(f'Test accuracy: {final.score(X_test, y_test):.4f}')
```

```text
Test accuracy: 0.8183
```

The table below collects the depth chosen by each of the three approaches we have used, along with the score that was used to choose it and the score we would report.

| Depth chosen with | Depth | Score used to choose | Score to report |
|---|---|---|---|
| The test set (last week) | 5 | 0.8198 | 0.8198, which is optimistic |
| A validation set | 3 | 0.8193 | 0.8178, from the test set |
| 10-fold cross-validation | 3 | 0.8212 | 0.8183, from the test set |

## cross_val_predict()

The `cross_val_predict()` function returns an out-of-sample prediction for every observation. It splits the data into folds, trains a model for each fold, and predicts that fold with the model that did not see it.

```python
cv_pred = cross_val_predict(model, X_rest, y_rest, cv=5)
print(np.mean(cv_pred == y_rest).round(4))
```

```text
0.8217
```

Setting `method='predict_proba'` returns out-of-sample probability estimates instead.

```python
cv_prob = cross_val_predict(model, X_rest, y_rest, cv=5, method='predict_proba')
print(cv_prob[:5].round(3))
```

These arrays are the raw material for the evaluation tools in Week 6. For example, the code below counts how often customers in each true class were predicted to be in each class.

```python
from sklearn.metrics import confusion_matrix
pd.DataFrame(confusion_matrix(y_rest, cv_pred))
```

## Key terms

- **cross_val_score()**: A scikit-learn function that carries out K-fold cross-validation for a model and returns one validation score per fold.
- **cross_val_predict()**: A scikit-learn function that returns out-of-sample predictions, or probability estimates, for every observation using K-fold cross-validation.
- **n_jobs**: An argument to many scikit-learn functions that sets the number of processor cores to use. A value of -1 uses all available cores.
