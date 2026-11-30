---
marp: true
title: "Week 1: In code: tools for machine learning"
paginate: true
---

# In code: tools for machine learning
### Week 1 · Lesson 4
DSCI 408/508 Machine Learning

---

## Google Colab

- Jupyter notebooks in the browser, free with a Google account.
- Most libraries are already installed. GPUs are available for Weeks 14–15.
- To work on a shared notebook: **File > Save a copy in Drive**.

---

## The course package

```python
%%capture
!rm dsci_408 -r
!git clone https://github.com/drbeane/dsci_408.git
```

- Datasets in `dsci_408/data/`
- Helper functions in `dsci_408.scripts`

---

## The main libraries

| Library | Used for |
|---|---|
| NumPy | Arrays of numbers |
| pandas | DataFrames: loading and cleaning data |
| Matplotlib | Plots |
| scikit-learn | Models, preprocessing, evaluation |
| XGBoost, LightGBM, Optuna | Boosting and tuning (Weeks 11, 13) |
| PyTorch | Neural networks (Weeks 14–15) |

---

## A first look at a dataset

```python
credit = pd.read_csv('dsci_408/data/credit_card_default.csv')
credit = credit.sample(frac=1, random_state=1)
print(credit.shape)
credit.isnull().sum().to_frame().T
```

- Each row is an **observation**.
- `random_state` makes the shuffle reproducible.
- 30,000 rows, 24 columns, no missing values.
