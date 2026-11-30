# Week 10: In code: grid and randomized search

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

This lesson tunes a decision tree pipeline with scikit-learn's `GridSearchCV` and `RandomizedSearchCV`, and shows how to read and plot the results.

## Setup and data

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, GridSearchCV, RandomizedSearchCV
```

The dataset is a modified version of the data from the Kaggle competition "Tabular Playground Series, March 2021." It has a binary `target`, categorical features named `cat0` through `cat9`, and continuous features named `cont0` and up.

```python
df = pd.read_csv('dsci_408/data/tps_mar_21_v1.csv').sample(frac=1, random_state=1)
cat_features = [c for c in df.columns if c.startswith('cat')]
num_features = [c for c in df.columns if c.startswith('cont')]
X = df[num_features + cat_features]
y = df.target
```

## A baseline

A logistic regression gives a reference score to beat.

```python
lr_pre = ColumnTransformer([
    ('num', StandardScaler(), num_features),
    ('cat', OneHotEncoder(handle_unknown='ignore', drop='first'), cat_features)
])
lr_model = Pipeline([('pre', lr_pre), ('lr', LogisticRegression(max_iter=1000))])
print(cross_val_score(lr_model, X, y, cv=10, n_jobs=-1).mean())
```

## Grid search

First, we build an untrained tree pipeline. We do not set the hyperparameters we intend to tune.

```python
dt_pre = ColumnTransformer([
    ('num', 'passthrough', num_features),
    ('cat', OneHotEncoder(handle_unknown='ignore'), cat_features)
])
dt_model = Pipeline([('pre', dt_pre), ('tree', DecisionTreeClassifier(random_state=1))])
```

The grid is a dictionary. Each key names a hyperparameter, using the step name and two underscores, and each value is a list of candidates.

```python
dt_grid = {
    'tree__max_depth': [2, 4, 6, 8, 10, 12, 14, 16],
    'tree__min_samples_leaf': [2, 4, 8, 16, 32]
}

grid_search = GridSearchCV(dt_model, dt_grid, cv=10, n_jobs=-1)
grid_search.fit(X, y)

print('Best parameters:', grid_search.best_params_)
print('Best CV score:  ', grid_search.best_score_)
```

Calling `fit()` ran 400 fits, 40 combinations times 10 folds. Afterward, the search object holds the results.

- `best_params_` is the best combination.
- `best_score_` is its mean CV score.
- `best_estimator_` is the pipeline refit on all of the data with the best combination, ready to use.
- `cv_results_` is a dictionary with the details for every combination.

## Reading the results

Converting `cv_results_` to a DataFrame makes it easy to sort and plot.

```python
results = pd.DataFrame(grid_search.cv_results_['params'])
results['cv_score'] = grid_search.cv_results_['mean_test_score']
results.sort_values('cv_score', ascending=False).head(10)
```

A plot with one line per value of `min_samples_leaf` shows how the two hyperparameters interact.

```python
for leaf in dt_grid['tree__min_samples_leaf']:
    sub = results[results.tree__min_samples_leaf == leaf]
    plt.plot(sub.tree__max_depth, sub.cv_score, marker='o', label=leaf)
plt.xlabel('max_depth'); plt.ylabel('CV accuracy')
plt.legend(title='min_samples_leaf'); plt.grid(); plt.show()
```

Look for whether the best depth is at the edge of the grid. If it were 16, the largest value tried, we should try larger depths.

## Randomized search

To tune three hyperparameters over wider ranges, a full grid would be large. Randomized search samples 20 combinations instead.

```python
dt_dist = {
    'tree__max_depth': [2, 4, 6, 8, 10, 12, 16, 20, 24, 32, 40, 64],
    'tree__min_samples_leaf': [2, 4, 8, 16, 32, 64, 128, 256],
    'tree__max_leaf_nodes': [16, 32, 64, 128, 256, 512, 1024, 2048]
}

rand_search = RandomizedSearchCV(dt_model, dt_dist, n_iter=20, cv=10,
                                 n_jobs=-1, random_state=1)
rand_search.fit(X, y)
print('Best parameters:', rand_search.best_params_)
print('Best CV score:  ', rand_search.best_score_)
```

The full grid has $12 \times 8 \times 8 = 768$ combinations, so this search tried under 3% of them. Its best score is usually close to what a full search would find.

Instead of lists, randomized search also accepts distributions, such as `scipy.stats.randint(2, 65)` for any integer from 2 to 64.

## Using the tuned model

The refit pipeline is ready for new data.

```python
best_model = grid_search.best_estimator_
print(best_model.predict(X.iloc[:5]))
```

## Key terms

- **GridSearchCV**: The scikit-learn class that carries out grid search with cross-validation and refits the best model on all of the data.
- **RandomizedSearchCV**: The scikit-learn class that carries out randomized search with cross-validation, trying `n_iter` random combinations.
- **best_estimator_**: The attribute of a fitted search object that holds the model refit with the best hyperparameters.
- **cv_results_**: The attribute of a fitted search object that records the hyperparameters and scores of every combination tried.
