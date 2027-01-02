---
marp: true
title: "Week 3: In code: validation sets and cross-validation"
paginate: true
---

# In code: validation sets and cross-validation
### Week 3 · Lesson 4
DSCI 408/508 Machine Learning

---

## A three-way split

```python
X_rest, X_test, y_rest, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=1)
X_train, X_val, y_train, y_val = train_test_split(
    X_rest, y_rest, test_size=0.25, stratify=y_rest, random_state=1)
```

Two calls to `train_test_split()` give 60% for training, 20% for validation, and 20% for testing.

---

## Choosing a depth with the validation set

```python
for d in range(2, 17):
    tree = DecisionTreeClassifier(max_depth=d, random_state=1)
    tree.fit(X_train, y_train)
    val_scores.append(tree.score(X_val, y_val))
```

```text
Best depth: 3, validation accuracy: 0.8193
Test accuracy: 0.8178
```

---

## cross_val_score()

```python
model = DecisionTreeClassifier(max_depth=3, random_state=1)
scores = cross_val_score(model, X_rest, y_rest, cv=5)
print(scores.round(4), scores.mean().round(4))
```

- `n_jobs=-1` uses every processor core.
- `scoring='roc_auc'` and others change the metric.

---

## Choosing a depth with cross-validation

```python
for d in range(2, 17):
    tree = DecisionTreeClassifier(max_depth=d, random_state=1)
    cv_scores.append(cross_val_score(tree, X_rest, y_rest, cv=10).mean())
```

```text
Best depth: 3, CV accuracy: 0.8212
Test accuracy: 0.8183
```

---

## Three ways to choose a depth

| Depth chosen with | Depth | Score used to choose | Score to report |
|---|---|---|---|
| The test set (last week) | 5 | 0.8198 | 0.8198, which is optimistic |
| A validation set | 3 | 0.8193 | 0.8178, from the test set |
| 10-fold cross-validation | 3 | 0.8212 | 0.8183, from the test set |

---

## cross_val_predict()

```python
cv_pred = cross_val_predict(model, X_rest, y_rest, cv=5)
cv_prob = cross_val_predict(model, X_rest, y_rest, cv=5,
                            method='predict_proba')
```

The function returns an out-of-sample prediction for every observation.
