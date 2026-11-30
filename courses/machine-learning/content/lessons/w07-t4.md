# Week 7: In code: encoding, scaling, and imputation

**DSCI 408/508 Machine Learning** · Preparing data

This lesson carries out the three preprocessing steps from this week, using scikit-learn's `OneHotEncoder`, `MinMaxScaler`, `StandardScaler`, and `SimpleImputer`. Every one of them follows the same fit-then-transform pattern.

## Setup

```python
import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, MinMaxScaler, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score
```

## The fit and transform pattern

Every preprocessing tool in scikit-learn, which scikit-learn calls a **transformer**, has three methods.

- `fit(X)` learns what it needs from the training data, such as the levels of each feature or the mean of each column.
- `transform(X)` applies what it learned to any data.
- `fit_transform(X)` does both on the same data, which is a shortcut for the training set.

The rule from this week's lessons becomes a rule about which method to call: use `fit()` or `fit_transform()` on training data only, and `transform()` on everything else.

## One-hot encoding

The faculty salaries dataset records the nine-month salaries of 397 professors in 2008 to 2009, along with their rank, discipline, sex, years since their Ph.D., and years of service.

```python
salaries = pd.read_csv('dsci_408/data/faculty_salaries.csv').sample(frac=1, random_state=1)
num_features = ['yrs_since_phd', 'yrs_service']
cat_features = ['rank', 'discipline', 'sex']
y = salaries.salary.values
```

We fit an encoder on the categorical columns. Setting `sparse_output=False` returns an ordinary array so we can print it.

```python
encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
X_enc = encoder.fit_transform(salaries[cat_features])
print(X_enc.shape)
print(encoder.get_feature_names_out())
```

```text
(397, 7)
['rank_AssocProf' 'rank_AsstProf' 'rank_Prof' 'discipline_A'
 'discipline_B' 'sex_Female' 'sex_Male']
```

The three features have 3, 2, and 2 levels, which gives 7 dummy variables. We join them to the numerical features with `np.hstack()` and fit a model.

```python
X = np.hstack([salaries[num_features].values, X_enc])
model = LinearRegression().fit(X, y)
print('CV r2:', cross_val_score(model, X, y, cv=10).mean())
```

To apply the model to new professors, we transform their categories with the same fitted encoder. Discipline `'C'` below was never seen in training, so `handle_unknown='ignore'` encodes it as all zeros.

```python
new = pd.DataFrame({'rank': ['Prof', 'AsstProf'], 'discipline': ['B', 'C'],
                    'yrs_since_phd': [14, 6], 'yrs_service': [14, 4], 'sex': ['Male', 'Female']})
X_new = np.hstack([new[num_features].values, encoder.transform(new[cat_features])])
print(model.predict(X_new).round(0))
```

The `drop` argument removes dummy variables. Setting `drop='first'` drops the first level of every feature, and `drop='if_binary'` drops one level only from features with two levels.

```python
enc_drop = OneHotEncoder(sparse_output=False, drop='first').fit(salaries[cat_features])
print(enc_drop.get_feature_names_out())
```

```text
['rank_AsstProf' 'rank_Prof' 'discipline_B' 'sex_Male']
```

## Scaling

A small example shows the two scalers side by side. The two columns have very different ranges.

```python
X_train = np.array([[1.2, 12.0], [9.0, 87.3], [4.4, 50.1], [7.0, 3.5], [2.6, 64.2], [5.5, 30.0]])
X_new = np.array([[0.4, 28.0], [8.6, 95.0]])

mm = MinMaxScaler().fit(X_train)
print(mm.transform(X_train).round(2))
print(mm.transform(X_new).round(2))
```

The first new observation has a first feature below the training minimum, and the second has a second feature above the training maximum, so some of their normalized values fall outside $[0, 1]$. That is expected.

```python
std = StandardScaler().fit(X_train)
print(std.transform(X_train).round(2))
print(std.mean_, std.scale_)
```

The fitted scaler stores the training means in `mean_` and the standard deviations in `scale_`. These are the numbers that it reuses for every later `transform()`.

## Imputation

The small DataFrame below has missing values in both numerical and categorical columns.

```python
df = pd.DataFrame({
    'x1': [2, np.nan, 3, 9, np.nan, 6],
    'x2': [10, 20, 30, np.nan, 10, 20],
    'x3': ['B', 'A', np.nan, 'B', 'B', 'C'],
    'x4': ['red', 'red', 'blue', np.nan, np.nan, 'blue'],
})
df.isnull().sum().to_frame().T
```

A `SimpleImputer` handles one kind of column at a time. We use the mean for numerical columns and a constant `'Missing'` level for categorical ones.

```python
num_imp = SimpleImputer(strategy='mean')
print(num_imp.fit_transform(df[['x1', 'x2']]))

cat_imp = SimpleImputer(strategy='constant', fill_value='Missing')
print(cat_imp.fit_transform(df[['x3', 'x4']]))
```

Other strategies are `'median'` and `'most_frequent'`. Setting `add_indicator=True` also appends a binary column for each feature that had missing values.

## Putting the steps together

To prepare a dataset with both kinds of feature, we now impute, scale, and encode the numerical and categorical columns separately and stitch the results together, remembering to fit only on training data. That is a lot of bookkeeping. Next week's lessons replace it with a pipeline that does all of it in one object.

## Key terms

- **Transformer**: In scikit-learn, any object that learns from data with `fit()` and changes data with `transform()`, such as a scaler, encoder, or imputer.
- **fit_transform()**: A transformer method that fits to a dataset and transforms that same dataset in one step. It should be used only on training data.
- **OneHotEncoder**: The scikit-learn transformer that performs one-hot encoding. Its `handle_unknown` and `drop` arguments control how it treats unseen levels and redundant columns.
