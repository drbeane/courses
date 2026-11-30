---
marp: true
title: "Week 6: Precision, recall, and F1"
paginate: true
---

# Precision, recall, and F1
### Week 6 · Lesson 2
DSCI 408/508 Machine Learning

---

## Two questions

$$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}} \qquad \text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}$$

- **Precision**: when it says positive, how often is it right?
- **Recall**: of the real positives, how many does it find?

---

## Which matters more?

- **Recall**: disease screening, fraud detection, defective parts.
- **Precision**: hiding emails, blocking transactions, flagging people.
- They pull against each other: flag more → higher recall, lower precision.

---

## The F1 score

$$F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$

Precision 0.9 and recall 0.1: average 0.5, but $F_1 = 0.18$.

---

## Classification report

```text
              precision    recall  f1-score   support
           0       0.91      0.99      0.95       899
           1       0.69      0.18      0.28       101
```

The fix may be the **threshold**, not the model.
