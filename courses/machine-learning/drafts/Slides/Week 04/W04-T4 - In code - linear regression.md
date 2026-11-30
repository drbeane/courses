---
marp: true
title: "Week 4: In code: linear regression"
paginate: true
---

# In code: linear regression
### Week 4 · Lesson 4
DSCI 408/508 Machine Learning

---

## Simple linear regression

```python
X1 = galton[['ParentAvg']].values   # 2-D, even with one feature
slr = LinearRegression().fit(X1, y)
print(slr.intercept_, slr.coef_)
```

Attributes ending in `_` are set by training.

---

## Scores by hand

```python
residuals = y - slr.predict(X1)
SSE = np.sum(residuals ** 2)
SST = np.sum((y - y.mean()) ** 2)
print(1 - SSE / SST, slr.score(X1, y))
print(cross_val_score(slr, X1, y, cv=10).mean())
```

---

## Scaling in a pipeline

```python
model = Pipeline(steps=[
    ('scaler', StandardScaler()),
    ('model', LinearRegression())
])
model.fit(X2, y)
model.named_steps['model'].coef_
```

The scaler is refit inside every CV fold automatically.
