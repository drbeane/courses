---
marp: true
title: "Week 11: In code: random forests and boosting"
paginate: true
---

# In code: random forests and boosting
### Week 11 · Lesson 4
DSCI 408/508 Machine Learning

---

## Tree vs forest

```text
Tree:   {'max_depth': 6, 'min_samples_leaf': 4} 0.945
Forest: {'max_depth': 8, 'min_samples_leaf': 1} 0.96
```

`rf.estimators_` holds the individual trees.

---

## Boosting from scratch

```python
pred = np.full(len(y2), y2.mean())
for n in range(10):
    tree = DecisionTreeRegressor(max_depth=2).fit(X2, y2 - pred)
    pred = pred + 0.1 * tree.predict(X2)
```

MSE: 60.94 → 52.56 → 45.78 → ...

---

## XGBoost and LightGBM

```python
XGBRegressor(max_depth=2, learning_rate=0.1, n_estimators=200,
             tree_method='hist', enable_categorical=True)
LGBMRegressor(max_depth=2, learning_rate=0.1, n_estimators=200,
              verbosity=-1)
```

Same scikit-learn interface: `fit`, `predict`, `cross_val_score`.
