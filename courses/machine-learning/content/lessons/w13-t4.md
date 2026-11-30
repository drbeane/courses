# Week 13: In code: regularization and Optuna

**DSCI 408/508 Machine Learning** · More models and regularization

This lesson fits ridge and lasso models to polynomial features, tunes regularized logistic regression, and then uses Optuna to tune models for the Titanic data.

## Setup

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures, StandardScaler, OneHotEncoder
from sklearn.linear_model import LinearRegression, Ridge, Lasso, LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import cross_val_score, GridSearchCV
```

## Polynomial features

The `PolynomialFeatures` transformer creates the powers of each feature. Setting `include_bias=False` leaves out a column of ones, since the model has its own intercept.

```python
print(PolynomialFeatures(3, include_bias=False).fit_transform([[1], [3], [7]]))
```

```text
[[  1.   1.   1.]
 [  3.   9.  27.]
 [  7.  49. 343.]]
```

We generate 50 noisy points from a seventh-degree curve.

```python
np.random.seed(1)
x = np.random.uniform(-4, 4, 50)
X = x.reshape(-1, 1)
y = 0.3 + 0.05 * x + 0.001 * x ** 7 + np.random.normal(0, 2, 50)
```

A pipeline creates degree-11 polynomial features, scales them, and fits a model. We compare no penalty with ridge and lasso.

```python
def poly_model(reg):
    return Pipeline([('poly', PolynomialFeatures(11, include_bias=False)),
                     ('sc', StandardScaler()),
                     ('reg', reg)])

for name, reg in [('None', LinearRegression()), ('Ridge', Ridge(alpha=1)), ('Lasso', Lasso(alpha=0.1, max_iter=100_000))]:
    model = poly_model(reg).fit(X, y)
    cv = cross_val_score(model, X, y, cv=10).mean()
    print(f'{name:6s} CV r2 = {cv:.3f}   largest |coef| = {np.abs(model[-1].coef_).max():.1f}')
```

The unregularized model has enormous coefficients and the worst CV score.

## Tuning alpha

Grid search over a log scale chooses $\alpha$. Note the step name in the grid key.

```python
alphas = {'reg__alpha': [1e-3, 1e-2, 1e-1, 1, 10, 100]}

ridge = GridSearchCV(poly_model(Ridge()), alphas, cv=10).fit(X, y)
lasso = GridSearchCV(poly_model(Lasso(max_iter=100_000)), alphas, cv=10).fit(X, y)
print('Ridge:', ridge.best_params_, round(ridge.best_score_, 3))
print('Lasso:', lasso.best_params_, round(lasso.best_score_, 3))

pd.DataFrame({'ridge': ridge.best_estimator_[-1].coef_.round(3),
              'lasso': lasso.best_estimator_[-1].coef_.round(3)},
             index=[f'x^{i}' for i in range(1, 12)])
```

The lasso column has many exact zeros. Lasso has selected a few powers and dropped the rest.

## Regularized logistic regression

For logistic regression, we tune the penalty type and `C`. The `liblinear` solver supports both L1 and L2 penalties.

```python
from sklearn.datasets import make_classification
X2, y2 = make_classification(100, n_features=30, n_informative=10, class_sep=0.5, random_state=1)

logreg = Pipeline([('sc', StandardScaler()), ('lr', LogisticRegression(solver='liblinear'))])
grid = {'lr__C': [1e-2, 1e-1, 1, 10, 100], 'lr__penalty': ['l1', 'l2']}
search = GridSearchCV(logreg, grid, cv=10).fit(X2, y2)
print(search.best_params_, round(search.best_score_, 3))
print('Nonzero coefficients:', np.sum(search.best_estimator_[-1].coef_ != 0), 'of 30')
```

## Optuna

Optuna is not always preinstalled in Colab, so we install it first.

```python
%%capture
!pip install optuna
```

```python
import optuna
optuna.logging.set_verbosity(optuna.logging.WARNING)
```

A first study minimizes a simple function of two variables, to show the mechanics.

```python
def objective(trial):
    x = trial.suggest_float('x', -10, 10)
    y = trial.suggest_float('y', -10, 10)
    return 2 * x**2 + 7 * y**2 + 6 * x * y + 10 * x

study = optuna.create_study(direction='minimize')
study.optimize(objective, n_trials=200)
print(study.best_value, study.best_params)
```

The true minimum is at $x = -7$, $y = 3$, where the function equals $-35$. The study should come close.

## Tuning a model with Optuna

For the Titanic data, we tune an XGBoost classifier. The objective function asks for three hyperparameters, builds a pipeline, and returns its CV accuracy.

```python
from xgboost import XGBClassifier

titanic = pd.read_csv('dsci_408/data/titanic.csv').sample(frac=1, random_state=1)
num_features = ['age', 'sibsp', 'parch', 'fare']
cat_features = ['sex', 'pclass']
Xt = titanic[num_features + cat_features]
yt = titanic.survived

pre = ColumnTransformer([
    ('num', SimpleImputer(strategy='mean'), num_features),
    ('cat', OneHotEncoder(handle_unknown='ignore'), cat_features)
])

def xgb_objective(trial):
    params = {
        'max_depth': trial.suggest_int('max_depth', 2, 10),
        'learning_rate': trial.suggest_float('learning_rate', 0.01, 1, log=True),
        'n_estimators': trial.suggest_int('n_estimators', 20, 400),
    }
    model = Pipeline([('pre', pre), ('clf', XGBClassifier(**params, random_state=1))])
    return cross_val_score(model, Xt, yt, cv=10, n_jobs=-1).mean()

xgb_study = optuna.create_study(direction='maximize')
xgb_study.optimize(xgb_objective, n_trials=50)
print(xgb_study.best_value, xgb_study.best_params)
```

The best parameters can be unpacked straight into a final model.

```python
final = Pipeline([('pre', pre), ('clf', XGBClassifier(**xgb_study.best_params, random_state=1))])
final.fit(Xt, yt)
```

## Plotting a study

Optuna's plots are interactive and are drawn with the Plotly library.

```python
import optuna.visualization as vis
vis.plot_optimization_history(xgb_study)
```

```python
vis.plot_slice(xgb_study)
```

## Key terms

- **PolynomialFeatures**: The scikit-learn transformer that creates powers of features, and products of them, up to a chosen degree.
- **Ridge**: The scikit-learn class for ridge regression. Its `alpha` argument sets the strength of the L2 penalty.
- **Lasso**: The scikit-learn class for lasso regression. Its `alpha` argument sets the strength of the L1 penalty.
- **suggest_float()**: An Optuna trial method that chooses a value for a continuous hyperparameter from a given range, optionally on a log scale.
