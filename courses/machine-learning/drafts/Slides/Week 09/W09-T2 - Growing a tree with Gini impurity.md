---
marp: true
title: "Week 9: Growing a tree with Gini impurity"
paginate: true
---

# Growing a tree with Gini impurity
### Week 9 · Lesson 2
DSCI 408/508 Machine Learning

---

## Greedy splitting

1. Try every feature and every threshold.
2. Score the two groups each split creates.
3. Keep the best split; repeat in each child.
4. Stop at a limit, such as maximum depth.

---

## Gini impurity

$$\text{Gini} = 1 - \sum_{k} p_k^2$$

| Node | Gini |
|---|---|
| Pure | 0 |
| 80/20 | 0.32 |
| 50/50 | 0.5 |

---

## Scoring a split

$$\text{Gini}_{\text{split}} = \frac{n_L}{n} G_L + \frac{n_R}{n} G_R$$

- Split A: 4 pure left, 6 mixed (1/5) right → 0.167
- Split B: 3/2 and 2/3 → 0.48

Choose split A.

---

## Beyond Gini

- **Entropy**: similar trees.
- Regression trees: minimize MSE.
- `feature_importances_`: total impurity reduction per feature.
