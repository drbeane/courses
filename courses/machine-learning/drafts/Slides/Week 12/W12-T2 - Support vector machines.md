---
marp: true
title: "Week 12: Support vector machines"
paginate: true
---

# Support vector machines
### Week 12 · Lesson 2
DSCI 408/508 Machine Learning

---

## The widest road

<img src="/images/ml-svm-margin.png" alt="Maximum margin boundary with support vectors circled" style="max-width:100%;max-height:430px;object-fit:contain;align-self:center">

---

## Support vectors

- Observations on the edge of the margin.
- Only they determine the boundary.
- Unlike logistic regression, other points have no influence.

---

## Soft margins

- Real classes overlap; one odd point can squeeze the road.
- Allow violations, at a cost.
- **Large $C$**: few violations, narrow margin, flexible.
- **Small $C$**: wide margin, more support vectors, rigid.

---

## Practical notes

- Scale the features.
- Probabilities need `probability=True` (slower).
- Multiclass is handled automatically.
- Slow beyond tens of thousands of observations.
