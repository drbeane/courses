# Week 9: In code: decision trees

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

This lesson trains, visualizes, and tunes decision trees in scikit-learn, first on synthetic data and then on the Titanic passenger dataset.

## Setup

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text
from sklearn.linear_model import LogisticRegression
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import cross_val_score
from dsci_408.scripts.snippets import plot_regions
```

## A tree on synthetic data

```python
X1, y1 = make_moons(n_samples=500, noise=0.25, random_state=1)

tree = DecisionTreeClassifier(max_depth=3, random_state=1)
tree.fit(X1, y1)
print('Training accuracy:', tree.score(X1, y1))
print('CV accuracy:      ', cross_val_score(tree, X1, y1, cv=10).mean())
```

There are two built-in ways to look at the rules. The `plot_tree()` function draws the tree, and `export_text()` prints it.

```python
plt.figure(figsize=[12, 6])
plot_tree(tree, feature_names=['x1', 'x2'], filled=True, rounded=True)
plt.show()

print(export_text(tree, feature_names=['x1', 'x2']))
```

The `plot_regions()` helper shows the rectangular regions the tree creates.

```python
plot_regions(tree, X1, y1, colors=['salmon', 'cornflowerblue'])
```

## Tuning the depth

The loop below scores trees of increasing depth with cross-validation, holding `min_samples_leaf` at 10.

```python
depths = range(2, 20)
scores = [cross_val_score(DecisionTreeClassifier(max_depth=d, min_samples_leaf=10, random_state=1),
                          X1, y1, cv=10).mean() for d in depths]

plt.plot(depths, scores, marker='o')
plt.xlabel('max_depth'); plt.ylabel('CV accuracy'); plt.grid(); plt.show()
print('Best depth:', depths[int(np.argmax(scores))])
```

Compare this plot with the table in the previous lesson. The shape should be similar: a rise, a peak at a moderate depth, and then a decline or a plateau.

## The Titanic data

The Titanic dataset describes 1,309 passengers, with their class, sex, age, number of family members aboard, fare, and whether they survived.

```python
titanic = pd.read_csv('dsci_408/data/titanic.csv').sample(frac=1, random_state=1)
titanic.isnull().sum().to_frame().T
```

Age is missing for 263 passengers and fare for one. We use four numerical features and two categorical ones. Passenger class is stored as 1, 2, or 3, but we treat it as categorical.

```python
num_features = ['age', 'sibsp', 'parch', 'fare']
cat_features = ['pclass', 'sex']
X2 = titanic[num_features + cat_features]
y2 = titanic.survived
```

A tree needs imputation and one-hot encoding, but not scaling.

```python
tree_pre = ColumnTransformer(transformers=[
    ('num', SimpleImputer(strategy='mean'), num_features),
    ('cat', OneHotEncoder(handle_unknown='ignore'), cat_features)
])
```

For comparison, a logistic regression with its own preprocessing:

```python
lr_pre = ColumnTransformer(transformers=[
    ('num', Pipeline([('imp', SimpleImputer(strategy='mean')), ('sc', StandardScaler())]), num_features),
    ('cat', OneHotEncoder(handle_unknown='ignore'), cat_features)
])
lr_model = Pipeline([('pre', lr_pre), ('clf', LogisticRegression())])
print('Logistic regression CV accuracy:', cross_val_score(lr_model, X2, y2, cv=10).mean())
```

Now the tree, tuned over depth:

```python
scores = []
for d in range(2, 21):
    model = Pipeline([('pre', tree_pre),
                      ('clf', DecisionTreeClassifier(max_depth=d, min_samples_leaf=10, random_state=1))])
    scores.append(cross_val_score(model, X2, y2, cv=10).mean())
best_depth = 2 + int(np.argmax(scores))
print('Best depth:', best_depth, ' CV accuracy:', max(scores))
```

## The final tree

```python
final_model = Pipeline([('pre', tree_pre),
                        ('clf', DecisionTreeClassifier(max_depth=best_depth, min_samples_leaf=10, random_state=1))])
final_model.fit(X2, y2)

names = final_model[0].get_feature_names_out()
plt.figure(figsize=[16, 8])
plot_tree(final_model[-1], feature_names=names, class_names=['died', 'survived'], filled=True, rounded=True)
plt.show()
```

The root split is on sex, and the next splits involve passenger class and age, which matches the history of the evacuation.

## Feature importance

```python
imp = pd.Series(final_model[-1].feature_importances_, index=names).sort_values()
plt.barh(imp.index, imp.values, color='plum', edgecolor='k')
plt.title('Impurity-based feature importance'); plt.show()
```

## Key terms

- **DecisionTreeClassifier**: The scikit-learn class for classification trees. Its `max_depth` and `min_samples_leaf` arguments are the most commonly tuned.
- **plot_tree()**: A scikit-learn function that draws a fitted decision tree as a diagram.
- **export_text()**: A scikit-learn function that prints the rules of a fitted decision tree as indented text.
