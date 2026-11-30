---
marp: true
title: "Week 8: In code: building a full pipeline"
paginate: true
---

# In code: building a full pipeline
### Week 8 · Lesson 3
DSCI 408/508 Machine Learning

---

## What the model sees

```text
(100, 9)
['num__x1' 'num__x2' 'cat__x3_A' 'cat__x3_B' 'cat__x3_Missing'
 'cat__x4_Missing' 'cat__x4_blue' 'cat__x4_green' 'cat__x4_red']
```

---

## Evaluate without leakage

```python
model = Pipeline([('preprocessor', preprocessor),
                  ('reg', LinearRegression())])
cross_val_score(model, X, y, cv=10).mean()   # 0.761
```

---

## Raw new data in, predictions out

```python
df_new = pd.read_csv('dsci_408/data/dataset_02_new.csv')
model.predict(df_new)
```

Missing values and the unseen level `'purple'` are handled by the fitted pipeline.
