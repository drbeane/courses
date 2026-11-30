# Week 5: In code: logistic regression

**DSCI 408/508 Machine Learning** · Linear models and evaluation

This lesson trains logistic regression models in scikit-learn on three datasets: the six-student exam example, a synthetic "moons" dataset, and the iris dataset.

## Setup

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.datasets import make_moons
from dsci_408.scripts.snippets import plot_regions
```

The `plot_regions()` helper from the course package colors the plane by a model's predicted class, which lets us see its decision boundary.

## Example 1: the exam data

```python
exam = pd.DataFrame({
    'x1': [50, 55, 70, 95, 100, 120],
    'x2': [0, 8, 18, 6, 0, 12],
    'y':  [0, 0, 1, 0, 1, 1]
})
X1 = exam[['x1', 'x2']].values
y1 = exam.y.values
```

By default, scikit-learn's `LogisticRegression` adds a small penalty that keeps coefficients from growing too large. We will study this penalty, called regularization, in Week 13. To fit the plain model from the lessons, we set `penalty=None`.

```python
exam_model = LogisticRegression(penalty=None)
exam_model.fit(X1, y1)
print('Intercept:   ', exam_model.intercept_)
print('Coefficients:', exam_model.coef_)
```

```text
Intercept:    [-9.25862641]
Coefficients: [[0.09226032 0.21477874]]
```

We can confirm the model's probability for the student with 120 and 12 hours by calculating it directly, and compare it with `predict_proba()`.

```python
z = exam_model.intercept_[0] + exam_model.coef_[0] @ [120, 12]
print(1 / (1 + np.exp(-z)))
print(exam_model.predict_proba([[120, 12]]))
```

Predictions for new students work as with any classifier.

```python
X_new = [[80, 15], [110, 0], [60, 15]]
print(exam_model.predict(X_new))
print(exam_model.predict_proba(X_new).round(3))
```

```text
[1 1 0]
[[0.207 0.793]
 [0.291 0.709]
 [0.623 0.377]]
```

## Example 2: a curved boundary

The `make_moons()` function creates two interlocking crescents, which no straight line can separate perfectly.

```python
X2, y2 = make_moons(n_samples=1000, noise=0.15, random_state=1)
moon_model = LogisticRegression(penalty=None)
moon_model.fit(X2, y2)

print('Training accuracy:', moon_model.score(X2, y2))
print('CV accuracy:      ', cross_val_score(moon_model, X2, y2, cv=10).mean())
plot_regions(moon_model, X2, y2, colors=['salmon', 'cornflowerblue'])
```

```text
Training accuracy: 0.874
CV accuracy:       0.874
```

The training and CV scores match, so the model is not overfitting. It is underfitting: the straight boundary is too rigid for this data. Models in later weeks will do much better here.

## Example 3: iris

```python
iris = pd.read_csv('dsci_408/data/iris.csv').sample(frac=1, random_state=1)
X3 = iris.iloc[:, :4].values
y3 = iris.species.values
```

The labels are strings, such as `'setosa'`. Scikit-learn classifiers accept string labels directly, and the classes are stored in the `classes_` attribute in alphabetical order.

```python
iris_model = LogisticRegression(penalty=None, max_iter=1000)
iris_model.fit(X3, y3)
print(iris_model.classes_)
print(iris_model.coef_.shape)
print('CV accuracy:', cross_val_score(iris_model, X3, y3, cv=10).mean())
```

```text
['setosa' 'versicolor' 'virginica']
(3, 4)
CV accuracy: 0.9733333333333334
```

The coefficient array has one row per class and one column per feature, matching the multinomial model. Setting `max_iter=1000` gives the solver enough steps to converge.

Each row of `predict_proba()` now holds three probabilities, which add up to 1.

```python
print(iris_model.predict_proba(X3[:3]).round(3))
```

## Key terms

- **LogisticRegression**: The scikit-learn class for logistic regression. It handles both binary and multiclass labels, and its `penalty` argument controls regularization.
- **classes_**: An attribute of a fitted scikit-learn classifier that lists the classes in the order used by the columns of `predict_proba()`.
