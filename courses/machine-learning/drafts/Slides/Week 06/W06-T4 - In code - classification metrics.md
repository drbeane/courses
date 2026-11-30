---
marp: true
title: "Week 6: In code: classification metrics"
paginate: true
---

# In code: classification metrics
### Week 6 · Lesson 4
DSCI 408/508 Machine Learning

---

## Out-of-sample everything

```python
cv_pred = cross_val_predict(model, X, y, cv=10)
cv_prob = cross_val_predict(model, X, y, cv=10, method='predict_proba')
confusion_matrix(y, cv_pred)
print(classification_report(y, cv_pred))
```

---

## ROC and AUC

```python
RocCurveDisplay.from_predictions(y, cv_prob[:, 1])
cross_val_score(model, X, y, cv=10, scoring='roc_auc').mean()
```

---

## Choosing and applying a threshold

```python
fpr, tpr, thresholds = roc_curve(y, cv_prob[:, 1])
i = np.argmax(tpr - fpr)              # Youden's J
t = thresholds[i]
pred = (model.predict_proba(X_new)[:, 1] >= t).astype(int)
```
