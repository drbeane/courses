# Week 8: In code: building a full pipeline

**DSCI 408/508 Machine Learning** · Preparing data

This lesson builds a complete pipeline for a small dataset with missing values and both numerical and categorical features. It then evaluates the pipeline with cross-validation and applies it to raw new data.

## Setup and data

```python
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score
```

The dataset has 100 observations, two numerical features (`x1` and `x2`), two categorical features (`x3` and `x4`), and a numerical label `y`.

```python
df = pd.read_csv('dsci_408/data/dataset_02.csv').sample(frac=1, random_state=1)
df.isnull().sum().to_frame().T
```

```text
   x1  x2  x3  x4  y
0   7  11   4   7  0
```

Every feature has some missing values.

```python
num_features = ['x1', 'x2']
cat_features = ['x3', 'x4']
X = df[num_features + cat_features]
y = df.y.values
```

Notice that `X` is a DataFrame, not a NumPy array. The column transformer needs the column names to know which columns to send where.

## Build the preprocessor

```python
num_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='mean')),
    ('scaler', StandardScaler())
])

cat_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='constant', fill_value='Missing')),
    ('onehot', OneHotEncoder(sparse_output=False, handle_unknown='ignore'))
])

preprocessor = ColumnTransformer(transformers=[
    ('num', num_transformer, num_features),
    ('cat', cat_transformer, cat_features)
])
```

To see what the model will receive, we can fit and apply the preprocessor on its own.

```python
X_proc = preprocessor.fit_transform(X)
print(X_proc.shape)
print(preprocessor.get_feature_names_out())
```

```text
(100, 9)
['num__x1' 'num__x2' 'cat__x3_A' 'cat__x3_B' 'cat__x3_Missing'
 'cat__x4_Missing' 'cat__x4_blue' 'cat__x4_green' 'cat__x4_red']
```

Two numerical columns and seven dummy variables make nine columns. The `'Missing'` levels give the model a way to use the fact that a value was absent.

## Add the model and evaluate

```python
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('reg', LinearRegression())
])

model.fit(X, y)
print('Training r2:', model.score(X, y))
print('CV r2:      ', cross_val_score(model, X, y, cv=10).mean())
```

```text
Training r2: 0.8181627906362609
CV r2:       0.7608267601871875
```

In each of the 10 folds, `cross_val_score()` refit the imputers, scaler, encoder, and regression on the training folds only. No preprocessing information leaked from the validation fold.

## Inspect the fitted model

We can line up the regression coefficients with the names of the processed columns.

```python
coefs = pd.Series(model[-1].coef_, index=model[0].get_feature_names_out())
coefs.round(2)
```

## Apply the pipeline to new data

New observations can arrive raw, with missing values and unfamiliar categories. The file below has a `'purple'` level for `x4` that never appeared in training, and some missing values.

```python
df_new = pd.read_csv('dsci_408/data/dataset_02_new.csv')
df_new
```

The fitted pipeline imputes, scales, and encodes them with the values it learned from the training data, and then predicts.

```python
print(model.predict(df_new).round(2))
```

```text
[50.87 34.42 22.04  7.14 36.91 38.08 49.83 27.19 19.68 16.7 ]
```

We never had to remember which mean to impute or which columns to encode. The pipeline holds all of that.

## Swapping the model

Because preprocessing and modeling are separate steps, trying another model means changing one line. The example below swaps in a decision tree regressor. A tree does not need scaling, but the scaled columns do it no harm.

```python
from sklearn.tree import DecisionTreeRegressor

tree_model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('reg', DecisionTreeRegressor(max_depth=4, random_state=1))
])
print('Tree CV r2:', cross_val_score(tree_model, X, y, cv=10).mean())
```

## Key terms

- **ColumnTransformer**: The scikit-learn class that applies different transformers to different columns of a DataFrame and combines the results.
- **named_steps**: An attribute of a fitted pipeline that gives access to each step by its name.
