---
marp: true
title: "Week 2: In code: a first model with scikit-learn"
paginate: true
---

# In code: a first model with scikit-learn
### Week 2 · Lesson 3
DSCI 408/508 Machine Learning

---

## The scikit-learn pattern

```python
model = DecisionTreeClassifier(max_depth=3, random_state=1)
model.fit(X, y)              # train
model.predict(X_new)         # class predictions
model.predict_proba(X_new)   # class probabilities
model.score(X, y)            # accuracy
```

Every model in scikit-learn works this way.

---

## Split the data

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=1
)
```

---

## Compare two trees

```text
Depth  3  train: 0.8231  test: 0.8183
Depth 20  train: 0.9493  test: 0.7668
```

The deep tree overfits, and its test accuracy is below the 0.779 baseline.

---

## Choose a depth

```python
for d in range(2, 17):
    tree = DecisionTreeClassifier(max_depth=d, random_state=1)
    tree.fit(X_train, y_train)
    scores.append(tree.score(X_test, y_test))
```

Best depth: 5, test accuracy 0.8198, which is somewhat optimistic, since the test set chose it.

---

## Final model

```python
final_model = DecisionTreeClassifier(max_depth=5, random_state=1)
final_model.fit(X, y)
final_model.predict_proba(X_new)
```
