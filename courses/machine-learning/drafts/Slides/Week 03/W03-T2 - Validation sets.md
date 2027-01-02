---
marp: true
title: "Week 3: Validation sets"
paginate: true
---

# Validation sets
### Week 3 · Lesson 2
DSCI 408/508 Machine Learning

---

## A thought experiment

- We have 15 models, and each one has a true accuracy of exactly 80%.
- We score each model on 100 held-back observations.
- We report the highest of the 15 scores.
- On average, the reported score is about **87%**.

---

## Why the best score is too high

- Every held-back score is the true accuracy plus or minus some luck.
- For one model chosen in advance, the luck is as likely to hurt as to help.
- When we keep the best of many, we tend to keep a model that was good **and lucky**.
- The luck does not carry over to new data. This is **selection bias**.

---

## Three sets with three jobs

<img src="/images/ml-train-val-test.png" alt="A 60 percent training set, a 20 percent validation set, and a 20 percent test set" style="max-width:100%;max-height:300px;object-fit:contain;align-self:center">

- The **training set** fits each candidate model.
- The **validation set** chooses among the candidates.
- The **test set** scores the chosen model, once.

---

## The workflow

1. Split the data into training, validation, and test sets.
2. Fit each candidate to the training set.
3. Choose the candidate with the best validation score.
4. Score the chosen model on the test set, and report that score.
5. Retrain the chosen model on all labeled data.

---

## Example: tree depth on the credit card data

| Maximum depth | Training accuracy | Validation accuracy |
|---|---|---|
| 2 | 0.821 | 0.819 |
| 3 | 0.824 | 0.819 |
| 5 | 0.827 | 0.817 |
| 8 | 0.841 | 0.812 |
| 12 | 0.879 | 0.793 |
| 16 | 0.923 | 0.773 |

Depth 3 has the best validation accuracy (0.8193). Its test accuracy is 0.8178.

---

## Protecting the test set

- Set the test set aside before exploring models.
- Score only the one model that you have chosen.
- If you change the model after seeing the test score and test again, the test set has become a second validation set.

---

## What the validation set costs

- The model has less data to learn from.
- With a small validation set, the choice itself depends on the luck of the split.
- Next: K-fold cross-validation, which lets every observation take a turn in the validation set.
