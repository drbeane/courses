# Week 11: In code: random forests and boosting

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

This lesson trains a random forest in scikit-learn, builds a small gradient boosted model from scratch, and then uses XGBoost and LightGBM.

## Setup

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from sklearn.ensemble import RandomForestClassifier
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import cross_val_score, GridSearchCV
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
from dsci_408.scripts.snippets import plot_regions
```

## A random forest

We compare a tuned tree and a tuned forest on 200 noisy observations.

```python
X, y = make_moons(n_samples=200, noise=0.2, random_state=1)

dt_search = GridSearchCV(DecisionTreeClassifier(random_state=1),
                         {'max_depth': range(2, 22, 2), 'min_samples_leaf': [1, 2, 4, 8]},
                         cv=10, n_jobs=-1).fit(X, y)
rf_search = GridSearchCV(RandomForestClassifier(n_estimators=100, random_state=1),
                         {'max_depth': [2, 4, 6, 8, 12, 16], 'min_samples_leaf': [1, 2, 4]},
                         cv=10, n_jobs=-1).fit(X, y)

print('Tree:  ', dt_search.best_params_, round(dt_search.best_score_, 4))
print('Forest:', rf_search.best_params_, round(rf_search.best_score_, 4))
```

```text
Tree:   {'max_depth': 6, 'min_samples_leaf': 4} 0.945
Forest: {'max_depth': 8, 'min_samples_leaf': 1} 0.96
```

The forest scores higher, and its regions are visibly smoother.

```python
plot_regions(rf_search.best_estimator_, X, y, colors=['salmon', 'cornflowerblue'])
```

The individual trees are stored in the forest's `estimators_` attribute. Comparing their probability estimates for one point shows the vote at work.

```python
rf = rf_search.best_estimator_
point = [[0, 0.4]]
votes = np.array([t.predict_proba(point)[0, 1] for t in rf.estimators_])
print('Trees voting for class 1:', np.mean(votes > 0.5))
print('Forest probability:      ', rf.predict_proba(point)[0, 1])
```

Individual trees often say 0 or 1 with full confidence, while the forest gives a more measured probability.

## Boosting from scratch

The Auto MPG dataset records the fuel efficiency, number of cylinders, weight, and region of origin for 398 car models. We predict `mpg` from weight, cylinders, and region.

```python
auto = pd.read_csv('dsci_408/data/auto_mpg.csv').sample(frac=1, random_state=1)
pre = ColumnTransformer([('num', 'passthrough', ['wt']),
                         ('cat', OneHotEncoder(sparse_output=False), ['cyl', 'region'])])
X2 = pre.fit_transform(auto)
y2 = auto.mpg.values
```

The loop below carries out the boosting procedure from the previous lesson with 10 trees of depth 2 and a learning rate of 0.1.

```python
ALPHA, N_TREES = 0.1, 10
pred = np.full(len(y2), y2.mean())
print(f'Start: MSE = {np.mean((y2 - pred) ** 2):.2f}')

for n in range(N_TREES):
    residuals = y2 - pred
    tree = DecisionTreeRegressor(max_depth=2).fit(X2, residuals)
    pred = pred + ALPHA * tree.predict(X2)
    print(f'After tree {n + 1:2d}: MSE = {np.mean((y2 - pred) ** 2):.2f}')
```

```text
Start: MSE = 60.94
After tree  1: MSE = 52.56
After tree  2: MSE = 45.78
...
```

Each tree removes part of the remaining error. With a learning rate of 0.1, it takes many trees to approach a good fit.

## XGBoost

`XGBRegressor` with the same settings reproduces our loop closely. Setting `reg_lambda=0` turns off XGBoost's extra regularization, so it matches the plain procedure.

```python
xgb = XGBRegressor(max_depth=2, learning_rate=0.1, n_estimators=10, reg_lambda=0)
print('CV r2 (10 trees): ', cross_val_score(xgb, X2, y2, cv=10).mean())

xgb = XGBRegressor(max_depth=2, learning_rate=0.1, n_estimators=200)
print('CV r2 (200 trees):', cross_val_score(xgb, X2, y2, cv=10).mean())
```

With only 10 trees and a learning rate of 0.1, the model has corrected only part of the error, so it is still underfitting. Compare its score with the 200-tree model. In practice, the number of trees should be tuned along with the learning rate.

XGBoost can also use categorical features directly when they are stored with pandas' `category` type.

```python
X_df = auto[['cyl', 'wt', 'region']].copy()
X_df['cyl'] = X_df['cyl'].astype('category')
X_df['region'] = X_df['region'].astype('category')

xgb_cat = XGBRegressor(max_depth=2, learning_rate=0.1, n_estimators=200,
                       tree_method='hist', enable_categorical=True)
print(cross_val_score(xgb_cat, X_df, y2, cv=10).mean())
```

## LightGBM

`LGBMRegressor` has a nearly identical interface. It detects `category` columns automatically.

```python
lgb = LGBMRegressor(max_depth=2, learning_rate=0.1, n_estimators=200, verbosity=-1)
print(cross_val_score(lgb, X_df, y2, cv=10).mean())

lgb.fit(X_df, y2)
pd.Series(lgb.feature_importances_, index=X_df.columns)
```

LightGBM's `feature_importances_` counts the number of splits that use each feature, which is a different measure from scikit-learn's impurity-based importance.

## Key terms

- **RandomForestClassifier**: The scikit-learn class for random forests. Its `n_estimators` argument sets the number of trees, and `estimators_` holds the fitted trees.
- **XGBRegressor**: XGBoost's scikit-learn-compatible class for gradient boosted regression. `XGBClassifier` is its classification counterpart.
- **LGBMRegressor**: LightGBM's scikit-learn-compatible class for gradient boosted regression. `LGBMClassifier` is its classification counterpart.
