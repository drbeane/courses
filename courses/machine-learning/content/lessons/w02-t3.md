# Week 2: In code: a first model with scikit-learn

**DSCI 408/508 Machine Learning** · Foundations

This lesson works through the supervised learning workflow in Python, using the credit card default data. We will simplify some steps here and return to each of them in later weeks.

## Setup

The cell below downloads the course package and imports the tools used in this lesson.

```python
%%capture
!rm dsci_408 -r
!git clone https://github.com/drbeane/dsci_408.git
```

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier, export_text
```

## Load and explore the data

The label is the `default` column, and every other column is a feature. All of the features are stored as numbers. A few, such as `EDUCATION`, really represent categories, but we will treat them as numbers for now.

```python
credit = pd.read_csv('dsci_408/data/credit_card_default.csv')
credit = credit.sample(frac=1, random_state=1)
credit.default.value_counts(normalize=True).to_frame()
```

```text
         proportion
default
0            0.7788
1            0.2212
```

About 22% of customers defaulted. Any model we build should beat the 77.9% accuracy of always predicting that a customer pays.

Next, we separate the features and the label. The `values` attribute extracts the underlying NumPy array.

```python
X = credit.iloc[:, :-1].values
y = credit.default.values
print(X.shape, y.shape)
```

```text
(30000, 23) (30000,)
```

## Train, predict, and score

Every scikit-learn model follows the same pattern. We create an instance of the model's class, setting any hyperparameters, and then call its `fit()` method with the features and labels.

```python
first_model = DecisionTreeClassifier(max_depth=3, random_state=1)
first_model.fit(X, y)
```

A shallow decision tree is easy to inspect. The `export_text()` function prints the rules it learned.

```python
names = credit.columns[:-1].values
print(export_text(first_model, feature_names=names, class_names=['Paid', 'Default']))
```

```text
|--- PAY_0 <= 1.50
|   |--- PAY_2 <= 1.50
|   |   |--- PAY_AMT3 <= 678.50
...
```

The first split is on `PAY_0`, which records how late the most recent payment was. That matches intuition: recent late payments are a warning sign.

The `predict()` method returns class predictions, and `predict_proba()` returns estimated probabilities, with one column per class.

```python
print(first_model.predict(X[:5]))
print(first_model.predict_proba(X[:5]).round(3))
```

The `score()` method returns accuracy for a classifier.

```python
print(first_model.score(X, y))
```

```text
0.8217
```

This is a training score, so as the previous lesson explained, it is likely optimistic.

## Split the data

The `train_test_split()` function shuffles and splits the arrays. Setting `stratify=y` keeps the class proportions the same in both sets.

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=1
)
print(X_train.shape, X_test.shape)
```

```text
(24000, 23) (6000, 23)
```

## Compare two models

Logistic regression works best when features are on similar scales, so we first standardize them. Notice that the scaler is fit on the training set only and then applied to both sets. Week 7 explains why.

```python
scaler = StandardScaler()
scaler.fit(X_train)
X_train_sc = scaler.transform(X_train)
X_test_sc = scaler.transform(X_test)

lr_model = LogisticRegression()
lr_model.fit(X_train_sc, y_train)

dt_model = DecisionTreeClassifier(max_depth=20, random_state=1)
dt_model.fit(X_train, y_train)

print(f'LR train: {lr_model.score(X_train_sc, y_train):.4f}  test: {lr_model.score(X_test_sc, y_test):.4f}')
print(f'DT train: {dt_model.score(X_train, y_train):.4f}  test: {dt_model.score(X_test, y_test):.4f}')
```

```text
LR train: 0.8111  test: 0.8058
DT train: 0.9494  test: 0.7675
```

The deep tree overfits badly. Its test accuracy is below the 77.9% baseline.

## Choose a tree depth

We can loop over candidate depths, train one tree for each, and record its test accuracy.

```python
depths = range(2, 17)
scores = []
for d in depths:
    tree = DecisionTreeClassifier(max_depth=d, random_state=1)
    tree.fit(X_train, y_train)
    scores.append(tree.score(X_test, y_test))

plt.plot(depths, scores, marker='o')
plt.xlabel('max_depth'); plt.ylabel('Test accuracy'); plt.grid(); plt.show()

best = int(np.argmax(scores))
print(f'Best depth: {depths[best]}, accuracy: {scores[best]:.4f}')
```

```text
Best depth: 5, accuracy: 0.8198
```

Accuracy rises at first and then falls as deeper trees begin to overfit. Remember the caution from the previous lesson: because we chose the depth using the test set, the 0.8198 is a slightly optimistic estimate.

## Train the final model and apply it

Finally, we retrain the chosen model on all labeled data and apply it to new observations. In a real project, the new observations would come from new customers. Here, `X_new` stands in for them.

```python
final_model = DecisionTreeClassifier(max_depth=5, random_state=1)
final_model.fit(X, y)

X_new = X[:10]          # stand-in for new customers
print(final_model.predict(X_new))
print(final_model.predict_proba(X_new).round(3))
```

## Key terms

- **fit()**: The scikit-learn method that trains a model on a feature array and a label array.
- **predict()**: The scikit-learn method that returns a model's predicted labels for a feature array.
- **predict_proba()**: The scikit-learn method that returns a classifier's estimated probability of each class, with one column per class.
- **score()**: The scikit-learn method that returns a model's default performance measure, which is accuracy for classifiers and $r^2$ for regression models.
