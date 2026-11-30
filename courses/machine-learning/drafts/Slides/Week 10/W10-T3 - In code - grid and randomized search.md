---
marp: true
title: "Week 10: In code: grid and randomized search"
paginate: true
---

# In code: grid and randomized search
### Week 10 · Lesson 3
DSCI 408/508 Machine Learning

---

## GridSearchCV

```python
dt_grid = {
    'tree__max_depth': [2, 4, 6, 8, 10, 12, 14, 16],
    'tree__min_samples_leaf': [2, 4, 8, 16, 32]
}
grid_search = GridSearchCV(dt_model, dt_grid, cv=10, n_jobs=-1)
grid_search.fit(X, y)
grid_search.best_params_, grid_search.best_score_
```

---

## What the search keeps

| Attribute | Holds |
|---|---|
| `best_params_` | The best combination |
| `best_score_` | Its mean CV score |
| `best_estimator_` | The refit pipeline |
| `cv_results_` | Every combination's results |

---

## RandomizedSearchCV

```python
rand_search = RandomizedSearchCV(dt_model, dt_dist, n_iter=20,
                                 cv=10, n_jobs=-1, random_state=1)
```

20 of 768 combinations: under 3% of the grid.
