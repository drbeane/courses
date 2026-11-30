---
marp: true
title: "Week 12: In code: KNN and SVMs"
paginate: true
---

# In code: KNN and SVMs
### Week 12 · Lesson 4
DSCI 408/508 Machine Learning

---

## Tuning K

```python
search = GridSearchCV(KNeighborsClassifier(),
                      {'n_neighbors': range(1, 80, 2)}, cv=10, n_jobs=-1)
search.fit(X, y)
```

---

## Scaling fixes KNN

```python
raw = KNeighborsClassifier(3).fit(X_s, y_s)
scaled = Pipeline([('sc', MinMaxScaler()),
                   ('knn', KNeighborsClassifier(3))]).fit(X_s, y_s)
```

Unscaled neighbors are mostly the wrong class; scaled, the model separates the classes.

---

## RBF SVM in a pipeline

```python
svm = Pipeline([('sc', StandardScaler()), ('svc', SVC(kernel='rbf'))])
grid = {'svc__C': [0.1, 1, 10, 100], 'svc__gamma': [0.1, 1, 10, 100]}
GridSearchCV(svm, grid, cv=5, n_jobs=-1).fit(Xm, ym)
```
