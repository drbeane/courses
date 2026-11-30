---
marp: true
title: "Week 12: K-nearest neighbors"
paginate: true
---

# K-nearest neighbors
### Week 12 · Lesson 1
DSCI 408/508 Machine Learning

---

## Predict from neighbors

1. Measure the distance to every training observation.
2. Find the $K$ nearest.
3. Vote (classification) or average (regression).

$$d = \sqrt{\sum_{i=1}^{m} (x_i - z_i)^2}$$

Training just stores the data; prediction does the work.

---

## Choosing K

<img src="/images/ml-knn-k.png" alt="KNN regions for K equal to 1, 25, and 200" style="max-width:100%;max-height:380px;object-fit:contain;align-self:center">

Small $K$ overfits; large $K$ underfits. Tune by CV.

---

## Scaling matters

- Income in tens of thousands, age in decades: income dominates every distance.
- Scale first. Scaling decides what "close" means.

---

## The curse of dimensionality

<img src="/images/ml-curse-dimensionality.png" alt="Distances concentrate as dimension grows" style="max-width:100%;max-height:330px;object-fit:contain;align-self:center">

With many features, every point is about equally far away.
