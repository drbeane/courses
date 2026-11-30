---
marp: true
title: "Week 8: Pipelines and column transformers"
paginate: true
---

# Pipelines and column transformers
### Week 8 · Lesson 2
DSCI 408/508 Machine Learning

---

## Pipeline: (name, step) pairs

```python
num_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='mean')),
    ('scaler', StandardScaler())
])
```

---

## ColumnTransformer: (name, transformer, columns)

```python
preprocessor = ColumnTransformer(transformers=[
    ('num', num_transformer, num_features),
    ('cat', cat_transformer, cat_features)
])
```

- `'passthrough'` keeps columns unchanged; `'drop'` removes them.
- Unlisted columns are dropped by default.

---

## The full model

```python
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('clf', LogisticRegression(max_iter=1000))
])
```

Behaves like any model: `fit`, `predict`, `score`, `cross_val_score`.

---

## Looking inside

- `model[0]`, `model[-1]`, `model.named_steps['clf']`
- `model[0].get_feature_names_out()` → `num__age`, `cat__sex_female`, ...
- Tuning names: `clf__C`, `preprocessor__num__imputer__strategy`
