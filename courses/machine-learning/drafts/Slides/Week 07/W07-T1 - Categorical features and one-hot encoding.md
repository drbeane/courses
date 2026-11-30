---
marp: true
title: "Week 7: Categorical features and one-hot encoding"
paginate: true
---

# Categorical features and one-hot encoding
### Week 7 · Lesson 1
DSCI 408/508 Machine Learning

---

## Categories aren't numbers

- Levels: assistant, associate, full professor; USA, Europe, Asia.
- Codes 1, 2, 3 invent an order and equal spacing.
- **Ordinal** features (low, medium, high) can sometimes be coded in order. **Nominal** ones cannot.

---

## One-hot encoding

| Z |   | Z_a | Z_b | Z_c | Z_d |
|---|---|---|---|---|---|
| a | → | 1 | 0 | 0 | 0 |
| b | → | 0 | 1 | 0 | 0 |
| c | → | 0 | 0 | 1 | 0 |
| d | → | 0 | 0 | 0 | 1 |

One **dummy variable** per level, each with its own coefficient.

---

## Fitting an encoder

- Fit on training data: it records the levels.
- Transform any data: always the same columns, in the same order.
- `handle_unknown='ignore'`: unseen levels become all zeros.

---

## Dropping a dummy

- The dummies are redundant: they always sum to 1.
- Drop one → it becomes the **reference level**.
- Matters for unregularized linear models; trees don't need it.
- `drop='if_binary'` is a middle ground.

---

## Sparse matrices

- Many levels → many columns, mostly zeros.
- A **sparse matrix** stores only the nonzero entries.
