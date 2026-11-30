---
marp: true
title: "Week 6: Beyond accuracy: the confusion matrix"
paginate: true
---

# Beyond accuracy: the confusion matrix
### Week 6 · Lesson 1
DSCI 408/508 Machine Learning

---

## When accuracy misleads

- A condition affects 0.1% of people.
- "Always healthy" is 99.9% accurate and finds no one.
- Accuracy also treats every mistake as equally costly.

---

## The confusion matrix

|  | Predicted negative | Predicted positive |
|---|---|---|
| **Actually negative** | TN | FP (false alarm) |
| **Actually positive** | FN (miss) | TP |

---

## An example

|  | Predicted 0 | Predicted 1 |
|---|---|---|
| **Actually 0** | 891 | 8 |
| **Actually 1** | 83 | 18 |

Accuracy 0.909, but only 18 of 101 positives found.

---

## Rates

| Rate | Formula | Example |
|---|---|---|
| Recall (TPR) | TP / (TP + FN) | 0.18 |
| Specificity (TNR) | TN / (TN + FP) | 0.99 |
| False positive rate | FP / (TN + FP) | 0.01 |
| Precision (PPV) | TP / (TP + FP) | 0.69 |

Build confusion matrices from **out-of-sample** predictions.
