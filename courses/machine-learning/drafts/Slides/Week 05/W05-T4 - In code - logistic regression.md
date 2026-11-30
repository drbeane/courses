---
marp: true
title: "Week 5: In code: logistic regression"
paginate: true
---

# In code: logistic regression
### Week 5 · Lesson 4
DSCI 408/508 Machine Learning

---

## The exam model

```python
exam_model = LogisticRegression(penalty=None)
exam_model.fit(X1, y1)
exam_model.intercept_, exam_model.coef_
```

`penalty=None` turns off the default regularization (Week 13).

---

## Moons: underfitting

```text
Training accuracy: 0.874
CV accuracy:       0.874
```

Equal scores, but a straight boundary is too rigid for curved classes.

---

## Iris

```python
iris_model = LogisticRegression(penalty=None, max_iter=1000)
iris_model.fit(X3, y3)
iris_model.classes_      # ['setosa' 'versicolor' 'virginica']
iris_model.coef_.shape   # (3, 4)
```

CV accuracy: about 0.97.
