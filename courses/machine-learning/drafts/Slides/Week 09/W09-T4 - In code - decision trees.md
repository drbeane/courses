---
marp: true
title: "Week 9: In code: decision trees"
paginate: true
---

# In code: decision trees
### Week 9 · Lesson 4
DSCI 408/508 Machine Learning

---

## Fit and look

```python
tree = DecisionTreeClassifier(max_depth=3, random_state=1).fit(X1, y1)
plot_tree(tree, feature_names=['x1', 'x2'], filled=True, rounded=True)
print(export_text(tree, feature_names=['x1', 'x2']))
```

---

## Titanic: preprocessing for a tree

```python
tree_pre = ColumnTransformer(transformers=[
    ('num', SimpleImputer(strategy='mean'), num_features),
    ('cat', OneHotEncoder(handle_unknown='ignore'), cat_features)
])
```

Impute and encode, but no scaling.

---

## Reading the final tree

- Root split: sex.
- Next: passenger class and age.
- `feature_importances_` confirms it.
