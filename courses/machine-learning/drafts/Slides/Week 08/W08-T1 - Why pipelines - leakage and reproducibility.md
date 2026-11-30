---
marp: true
title: "Week 8: Why pipelines? Leakage and reproducibility"
paginate: true
---

# Why pipelines? Leakage and reproducibility
### Week 8 · Lesson 1
DSCI 408/508 Machine Learning

---

## The bookkeeping problem

- Four fitted transformers to track by hand.
- Refit on every CV fold, for every hyperparameter setting.
- Some mistakes are invisible: they just make scores look better.

---

## Data leakage

Information unavailable at prediction time shapes training.

- Scaling with the whole dataset's mean before CV (small leak).
- Choosing features by correlation with the label, using all data (big leak).
- Features recorded after the outcome.
- The same person in training and validation data.

---

## Pipelines

- Chain transformers and a model into one object.
- Inside `cross_val_score()`, every step is refit on training folds only.
- Reproducible, easy to deploy, and tunable.

---

## Column transformers

- Numerical columns: impute, then scale.
- Categorical columns: impute, then one-hot encode.
- Both run side by side, and their outputs are joined.
- An outer pipeline passes the result to the model.
