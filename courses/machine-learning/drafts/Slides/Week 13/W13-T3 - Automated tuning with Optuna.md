---
marp: true
title: "Week 13: Automated tuning with Optuna"
paginate: true
---

# Automated tuning with Optuna
### Week 13 · Lesson 3
DSCI 408/508 Machine Learning

---

## Learning from earlier trials

- Grid and random search ignore what they've already seen.
- **Optuna** chooses each new trial using earlier results.
- Default method, **TPE**: favor values that look like the good ones.

---

## Vocabulary

| Term | Meaning |
|---|---|
| Objective function | Scores one set of values |
| Trial | One call to the objective |
| Study | The whole search |
| Direction | Maximize or minimize |

---

## An objective function

```python
def objective(trial):
    depth = trial.suggest_int('max_depth', 2, 10)
    lr = trial.suggest_float('learning_rate', 0.01, 1, log=True)
    model = ...  # build with these values
    return cross_val_score(model, X, y, cv=10).mean()
```

---

## Cautions

- The best score is still slightly optimistic. Keep a test set.
- Runs can differ. Several very different settings scoring alike means the model isn't sensitive there.
