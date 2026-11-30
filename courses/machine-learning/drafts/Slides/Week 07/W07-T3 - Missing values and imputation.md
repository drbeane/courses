---
marp: true
title: "Week 7: Missing values and imputation"
paginate: true
---

# Missing values and imputation
### Week 7 · Lesson 3
DSCI 408/508 Machine Learning

---

## Why values go missing

- **By chance**: a data entry error.
- **For a reason**: cabin unknown for lower-class Titanic passengers; income left blank.
- When missingness carries information, keep that information.

---

## Options

1. Drop the column, if it is mostly missing.
2. Drop rows. Simple, but it fails at prediction time.
3. **Impute**: fill in estimates. The usual choice.

---

## Simple imputation

| Feature type | Fill with |
|---|---|
| Numerical | Mean, or median for skewed data |
| Categorical | Most frequent level, or a new `'Missing'` level |

`add_indicator=True` adds a "was missing" column.

---

## Order of steps

1. Numerical: impute → scale.
2. Categorical: impute → one-hot encode.
3. Combine, then train.

Fit every step on training data only. Next week, pipelines automate this.
