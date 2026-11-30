---
marp: true
title: "Week 2: Training and test sets"
paginate: true
---

# Training and test sets
### Week 2 · Lesson 2
DSCI 408/508 Machine Learning

---

## Training scores mislead

- A deep tree can reach 95% accuracy on the customers it was trained on.
- But we already know their outcomes. We care about the **next** customer.
- **Overfitting**: learning noise and coincidences in the training data.
- **Generalization**: doing well on new data.

---

## Hold back a test set

<img src="/images/ml-train-test.png" alt="An 80 percent training set and a 20 percent test set" style="max-width:100%;max-height:420px;object-fit:contain;align-self:center">

- **Shuffle** first, **stratify** for classification, and **fix the random seed**.

---

## Compare the two scores

| Model | Training accuracy | Test accuracy |
|---|---|---|
| Logistic regression | 0.811 | 0.806 |
| Decision tree, depth 20 | 0.949 | 0.768 |

A big gap between training and test scores signals overfitting. Baseline: 0.779.

---

## Choosing settings with the test set

- **Hyperparameters**, such as a tree's maximum depth, are chosen before training.
- Picking the depth with the best test score works, but...
- ...once the test set has helped choose, its score is slightly **optimistic**.
- Next week: cross-validation.

---

## The final model

- Retrain the chosen model on **all** labeled data.
- Report the performance estimated earlier on held-back data.
- Its score on data it has now seen tells us little.
