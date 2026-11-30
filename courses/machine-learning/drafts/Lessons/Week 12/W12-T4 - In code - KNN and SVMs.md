# Week 12: In code: KNN and SVMs

**DSCI 408/508 Machine Learning** · More models and regularization

This lesson trains and tunes K-nearest neighbors and support vector machine classifiers in scikit-learn. It also demonstrates why scaling matters for both, and illustrates the curse of dimensionality.

## Setup

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons, make_circles, make_blobs
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_val_score, GridSearchCV
from dsci_408.scripts.snippets import plot_regions
```

## KNN

```python
X, y = make_moons(n_samples=500, noise=0.3, random_state=1)

knn = KNeighborsClassifier(n_neighbors=3).fit(X, y)
print('Training accuracy:', knn.score(X, y))
print('CV accuracy:      ', cross_val_score(knn, X, y, cv=10).mean())
```

```text
Training accuracy: 0.938
CV accuracy:       0.896
```

With only 3 neighbors, the model fits its training data more closely than new data. A grid search over $K$ finds a better balance.

```python
search = GridSearchCV(KNeighborsClassifier(), {'n_neighbors': range(1, 80, 2)}, cv=10, n_jobs=-1)
search.fit(X, y)
print(search.best_params_, round(search.best_score_, 4))

ks = search.cv_results_['param_n_neighbors'].data
plt.plot(ks, search.cv_results_['mean_test_score'], marker='o')
plt.xlabel('K'); plt.ylabel('CV accuracy'); plt.grid(); plt.show()
```

The plot typically rises steeply from $K = 1$, levels off, and slowly declines for large $K$.

## Why KNN needs scaling

In the tiny dataset below, the classes alternate along the first feature, which ranges from 1 to 7. But the class is perfectly determined by the second feature, which is either 0.1 or 0.2.

```python
X_s = np.array([[1, .1], [2, .2], [3, .1], [4, .2], [5, .1], [6, .2], [7, .1]])
y_s = np.array([0, 1, 0, 1, 0, 1, 0])

raw = KNeighborsClassifier(3).fit(X_s, y_s)
print('Unscaled training accuracy:', raw.score(X_s, y_s))

scaled = Pipeline([('sc', MinMaxScaler()), ('knn', KNeighborsClassifier(3))]).fit(X_s, y_s)
print('Scaled training accuracy:  ', scaled.score(X_s, y_s))
```

Without scaling, distances are dominated by the first feature, and the model's neighbors are mostly of the wrong class. After scaling, the second feature counts equally, and the model separates the classes.

## The curse of dimensionality

The code below measures the distances between 10,000 random pairs of points in the unit cube, and divides by $\sqrt{D}$ so that different dimensions can be compared. Try several values of `D`.

```python
rng = np.random.default_rng(1)
for D in [2, 10, 100, 1000]:
    a, b = rng.uniform(size=(2, 10_000, D))
    d = np.linalg.norm(a - b, axis=1) / np.sqrt(D)
    print(f'D={D:5d}  mean={d.mean():.3f}  std={d.std():.3f}')
```

As `D` grows, the standard deviation shrinks relative to the mean. Almost every pair of points is about the same distance apart.

## Linear SVMs

The `SVC` class fits support vector classifiers. With `kernel='linear'` and a huge `C`, it approximates the maximum margin classifier. The fitted model stores its support vectors in `support_vectors_`.

```python
Xb, yb = make_blobs(n_samples=100, centers=2, cluster_std=2, random_state=1)
svc = SVC(kernel='linear', C=1e6).fit(Xb, yb)
print('Number of support vectors:', len(svc.support_vectors_))
```

Lowering `C` softens the margin and increases the number of support vectors.

```python
for C in [0.001, 0.01, 0.1, 1, 100]:
    print(C, len(SVC(kernel='linear', C=C).fit(Xb, yb).support_vectors_))
```

## Kernels

A degree-2 polynomial kernel separates concentric rings.

```python
Xc, yc = make_circles(n_samples=200, noise=0.1, factor=0.4, random_state=1)
poly = SVC(kernel='poly', degree=2, C=10).fit(Xc, yc)
plot_regions(poly, Xc, yc, colors=['salmon', 'cornflowerblue'])
```

For the RBF kernel, we tune `C` and `gamma` together. Because SVMs need scaled features, the scaler goes in a pipeline.

```python
Xm, ym = make_moons(n_samples=500, noise=0.3, random_state=1)
svm = Pipeline([('sc', StandardScaler()), ('svc', SVC(kernel='rbf'))])
grid = {'svc__C': [0.1, 1, 10, 100], 'svc__gamma': [0.1, 1, 10, 100]}

search = GridSearchCV(svm, grid, cv=5, n_jobs=-1).fit(Xm, ym)
print(search.best_params_, round(search.best_score_, 4))
plot_regions(search.best_estimator_, Xm, ym, colors=['salmon', 'cornflowerblue'])
```

To see overfitting directly, try a very large `gamma`, such as 100, with a large `C`. The boundary breaks into small islands around individual points.

## Key terms

- **KNeighborsClassifier**: The scikit-learn class for KNN classification. Its `n_neighbors` argument sets $K$.
- **SVC**: The scikit-learn class for support vector classification. Its `kernel`, `C`, `degree`, and `gamma` arguments set the kernel and its hyperparameters.
