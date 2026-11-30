---
marp: true
title: "Week 13: In code: regularization and Optuna"
paginate: true
---

# In code: regularization and Optuna
### Week 13 · Lesson 4
DSCI 408/508 Machine Learning

---

## Polynomial pipeline

```python
Pipeline([('poly', PolynomialFeatures(11, include_bias=False)),
          ('sc', StandardScaler()),
          ('reg', Ridge())])
```

Tune `reg__alpha` over `[1e-3, 1e-2, 1e-1, 1, 10, 100]`.

---

## Optuna mechanics

```python
study = optuna.create_study(direction='minimize')
study.optimize(objective, n_trials=200)
study.best_value, study.best_params
```

True minimum of $2x^2 + 7y^2 + 6xy + 10x$: $-35$ at $(-7, 3)$.

---

## Tuning XGBoost with Optuna

```python
xgb_study = optuna.create_study(direction='maximize')
xgb_study.optimize(xgb_objective, n_trials=50)
XGBClassifier(**xgb_study.best_params, random_state=1)
```

`vis.plot_optimization_history(xgb_study)`
