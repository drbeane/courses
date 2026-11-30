---
marp: true
title: "Week 6: ROC curves and thresholds"
paginate: true
---

# ROC curves and thresholds
### Week 6 · Lesson 3
DSCI 408/508 Machine Learning

---

## Moving the threshold

- Predict positive when $\hat{p} \geq t$.
- $t = 1$: TPR = FPR = 0. $t = 0$: TPR = FPR = 1.
- Lowering $t$ raises both.

---

## The ROC curve

<img src="/images/ml-roc.png" alt="An ROC curve above the diagonal" style="max-width:100%;max-height:440px;object-fit:contain;align-self:center">

---

## AUC

- Area under the ROC curve, from 0.5 (guessing) to 1 (perfect).
- Probability that a random positive outranks a random negative.
- Independent of the threshold and the class balance.
- Our model: AUC ≈ 0.79, despite recall 0.18 at $t = 0.5$.

---

## Choosing a threshold

| Method | Choose the threshold that... |
|---|---|
| Youden's J | maximizes TPR − FPR |
| Closest to corner | is nearest (0, 1) |
| Expected cost | minimizes $C_{FP} \cdot \text{FPR}(1-P) + C_{FN}(1-\text{TPR})P$ |
| Required rate | is highest while meeting a TPR target |

Use out-of-sample probabilities.
