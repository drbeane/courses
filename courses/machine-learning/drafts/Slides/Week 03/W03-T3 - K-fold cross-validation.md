---
marp: true
title: "Week 3: K-fold cross-validation"
paginate: true
---

# K-fold cross-validation
### Week 3 · Lesson 3
DSCI 408/508 Machine Learning

---

## How it works

<img src="/images/ml-kfold.png" alt="Five models, each validated on a different fold" style="max-width:100%;max-height:380px;object-fit:contain;align-self:center">

Train $K$ models, each validated on a different fold. The **CV score** is the average.

---

## Why it helps

- Every observation is used for validation.
- Less dependence on one lucky or unlucky split.
- No separate validation set is needed, so more data is used for training.
- The spread of the $K$ scores shows how uncertain the estimate is.
- Cost: $K$ models instead of one.
- Common choices: $K = 5$ or $10$. $K = n$ is **leave-one-out**.

---

## Stratified folds

- Each fold keeps the class proportions of the full dataset.
- scikit-learn does this by default for classifiers.
- Matters most when a class is rare.

---

## Where it fits

CV takes over the job of the validation set, not the test set.

1. Set aside a test set, if the data allows.
2. Compare models and settings by CV score.
3. Choose the best.
4. Score it once on the test set.
5. Retrain on all labeled data.

---

## Out-of-sample predictions

- Each observation is predicted by the model that did not see it.
- Used for confusion matrices and ROC curves in Week 6.
