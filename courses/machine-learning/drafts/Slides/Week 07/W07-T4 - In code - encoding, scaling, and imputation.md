---
marp: true
title: "Week 7: In code: encoding, scaling, and imputation"
paginate: true
---

# In code: encoding, scaling, and imputation
### Week 7 · Lesson 4
DSCI 408/508 Machine Learning

---

## The transformer pattern

| Method | Use on |
|---|---|
| `fit(X)` | Training data |
| `transform(X)` | Any data |
| `fit_transform(X)` | Training data only |

---

## OneHotEncoder

```python
encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
X_enc = encoder.fit_transform(salaries[cat_features])
encoder.get_feature_names_out()
```

```text
['rank_AssocProf' 'rank_AsstProf' 'rank_Prof' 'discipline_A'
 'discipline_B' 'sex_Female' 'sex_Male']
```

---

## Scalers and imputers

```python
std = StandardScaler().fit(X_train)
std.mean_, std.scale_

SimpleImputer(strategy='mean').fit_transform(df[['x1', 'x2']])
SimpleImputer(strategy='constant', fill_value='Missing') \
    .fit_transform(df[['x3', 'x4']])
```
