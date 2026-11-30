---
marp: true
title: "Week 13: Ridge, lasso, and elastic net"
paginate: true
---

# Ridge, lasso, and elastic net
### Week 13 · Lesson 2
DSCI 408/508 Machine Learning

---

## Two penalties

$$\text{Ridge (L2)} = \text{MSE} + \alpha \sum \beta_j^2$$

$$\text{Lasso (L1)} = \text{MSE} + \alpha \sum |\beta_j|$$

- $\alpha = 0$: ordinary regression. Large $\alpha$: coefficients shrink toward 0.
- The intercept is not penalized.

---

## Shrinking vs selecting

<img src="/images/ml-regularization-paths.png" alt="Ridge and lasso coefficient paths" style="max-width:100%;max-height:360px;object-fit:contain;align-self:center">

Lasso sets coefficients to exactly zero: automatic feature selection.

---

## Which to use

| Model | Good when |
|---|---|
| Ridge | Many features each contribute a little |
| Lasso | Only a few features matter |
| Elastic net | Lasso-like, but stable with correlated features |

Always scale features first.

---

## Logistic regression

- `penalty`: `'l2'` (default), `'l1'`, `'elasticnet'`, `None`
- `C` $= 1/\alpha$: **small C = strong regularization**.
- `LogisticRegression` is regularized by default.
