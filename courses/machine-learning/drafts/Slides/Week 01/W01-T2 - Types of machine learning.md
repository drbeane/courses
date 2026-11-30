---
marp: true
title: "Week 1: Types of machine learning"
paginate: true
---

# Types of machine learning
### Week 1 · Lesson 2
DSCI 408/508 Machine Learning

---

## Three broad categories

<img src="/images/ml-task-types.png" alt="Regression line, classification boundary, and three clusters" style="max-width:100%;max-height:420px;object-fit:contain;align-self:center">

---

## Supervised learning

- Predict a **label** from **features**.
- Train on examples that include the correct label.
- Examples:
  - House price from size, age, and location
  - Loan default from credit history
  - The digit in an image of handwriting

The focus of this course.

---

## Unsupervised learning

- Features but **no labels**.
- Goal: find structure that is hard to see directly.
- **Clustering** groups similar observations, such as customer segments.
- Also: outlier detection, reducing many features to a few.

---

## Reinforcement learning

- An **agent** acts in an environment to reach a goal.
- It learns by trial and error from **rewards and penalties**.
- Nobody gives the correct action. The agent discovers it.
- Examples: games, robots, vehicle control.

---

## Comparing the three

| Category | Data | Goal |
|---|---|---|
| Supervised | Features and labels | Predict labels for new cases |
| Unsupervised | Features only | Find structure, such as groups |
| Reinforcement | Rewards from actions | Learn a good strategy |

A map, not strict boundaries. Real systems often combine them.
