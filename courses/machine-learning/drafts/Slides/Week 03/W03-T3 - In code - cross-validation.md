---
marp: true
title: "Week 3: In code: cross-validation"
paginate: true
---

# In code: cross-validation
### Week 3 · Lesson 3
DSCI 408/508 Machine Learning

---

## cross_val_score()

```python
scores = cross_val_score(LogisticRegression(), X, y, cv=5)
print(scores.round(3), scores.mean())
```

- `n_jobs=-1` uses every processor core.
- `scoring='roc_auc_ovr'` and others change the metric.

---

## Tuning with CV instead of a test set

```python
for d in range(2, 17):
    tree = DecisionTreeClassifier(max_depth=d, random_state=1)
    cv_scores.append(cross_val_score(tree, Xc, yc, cv=10).mean())
```

```text
Best depth: 4, CV accuracy: 0.8204
```

---

## cross_val_predict()

```python
cv_pred = cross_val_predict(model, X, y, cv=5)
cv_prob = cross_val_predict(model, X, y, cv=5,
                            method='predict_proba')
```

Out-of-sample predictions for every observation.
