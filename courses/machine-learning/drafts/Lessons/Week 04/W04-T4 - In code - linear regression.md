# Week 4: In code: linear regression

**DSCI 408/508 Machine Learning** · Linear models and evaluation

This lesson fits simple and multiple linear regression models with scikit-learn, using Galton's data on the heights of parents and their adult children.

## Setup and data

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_val_score
```

```python
galton = pd.read_csv('dsci_408/data/galton.csv')
galton = galton.sample(frac=1, random_state=1)
galton.head()
```

The dataset records each child's adult `Height`, their `Father` and `Mother` heights, their `Sex`, and the number of `Kids` in the family. All heights are in inches.

## Simple linear regression

For a single feature, we create a column holding the average of the parents' heights. Note the double brackets in `galton[['ParentAvg']]`. They select a DataFrame with one column rather than a single column, because scikit-learn expects a two-dimensional feature array even when there is only one feature.

```python
galton['ParentAvg'] = (galton.Father + galton.Mother) / 2
X1 = galton[['ParentAvg']].values
y = galton.Height.values

slr = LinearRegression()
slr.fit(X1, y)
print(f'Intercept: {slr.intercept_:.3f}')
print(f'Slope:     {slr.coef_[0]:.3f}')
```

The learned parameters are stored in the attributes `intercept_` and `coef_`. In scikit-learn, attributes that end in an underscore are set by training.

We can draw the fitted line by predicting at two points and connecting them.

```python
x_line = np.array([[60], [74]])
plt.scatter(X1, y, alpha=0.5, color='salmon')
plt.plot(x_line, slr.predict(x_line), color='k', linewidth=2)
plt.xlabel('Average parent height'); plt.ylabel('Child height'); plt.show()
```

## Calculating the scores

The code below calculates SSE, MSE, and $r^2$ directly from the residuals, and then confirms that `score()` returns the same $r^2$.

```python
pred = slr.predict(X1)
residuals = y - pred
SSE = np.sum(residuals ** 2)
MSE = np.mean(residuals ** 2)
SST = np.sum((y - y.mean()) ** 2)

print('SSE:', SSE)
print('MSE:', MSE)
print('r2: ', 1 - SSE / SST)
print('score():', slr.score(X1, y))
```

These are training scores. The CV score gives a more honest estimate.

```python
print(cross_val_score(slr, X1, y, cv=10).mean())
```

## Multiple linear regression

Next, we use the father's height, the mother's height, the number of kids, and sex. Sex is coded as 0 for `'F'` and 1 for `'M'`.

```python
galton['SexCode'] = (galton.Sex == 'M').astype(int)
features = ['Father', 'Mother', 'Kids', 'SexCode']
X2 = galton[features].values

mlr = LinearRegression()
mlr.fit(X2, y)
print(dict(zip(features, mlr.coef_.round(3))))
print('Training r2:', mlr.score(X2, y))
print('CV r2:      ', cross_val_score(mlr, X2, y, cv=10).mean())
```

Adding sex in particular raises $r^2$ a great deal, since sons are on average several inches taller than daughters.

## Scaling inside a pipeline

To compare the coefficients fairly, we standardize the features first. A `Pipeline` joins the scaler and the model into a single object that we can fit, score, and cross-validate like any other model. Week 8 covers pipelines in depth. For now, the point is that the scaler is refit inside every training fold automatically.

```python
model = Pipeline(steps=[
    ('scaler', StandardScaler()),
    ('model', LinearRegression())
])
model.fit(X2, y)

coefs = pd.Series(model.named_steps['model'].coef_, index=features)
print(coefs.round(3))
print('CV r2:', cross_val_score(model, X2, y, cv=10).mean())
```

The CV score is the same as before, since scaling does not change a linear regression's predictions. But the coefficients are now on a common scale. A bar chart of their absolute values gives a quick view of feature importance.

```python
imp = coefs.abs().sort_values()
plt.barh(imp.index, imp.values, color='plum', edgecolor='k')
plt.title('Absolute standardized coefficients'); plt.show()
```

## Predicting new observations

A fitted pipeline applies the same scaling to new data before predicting, so we can pass it raw feature values.

```python
new_people = pd.DataFrame({
    'Father': [70, 66], 'Mother': [64, 62], 'Kids': [3, 5], 'SexCode': [1, 0]
})
print(model.predict(new_people.values).round(1))
```

## Key terms

- **LinearRegression**: The scikit-learn class for ordinary least squares linear regression. After fitting, its parameters are stored in `intercept_` and `coef_`.
- **Pipeline**: A scikit-learn object that chains preprocessing steps and a model into one object, so that they are fit and applied together.
