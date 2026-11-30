# Week 1: In code: tools for machine learning

**DSCI 408/508 Machine Learning** · Foundations

This lesson introduces the software used throughout the course: Google Colab, the course package, and the Python libraries for data and machine learning. The lessons marked "In code" each week build on what is set up here.

## Google Colab

The code in this course runs in **Google Colab**, a free service that runs Jupyter notebooks in the browser. A notebook mixes text cells with code cells, and each code cell shows its output directly beneath it. Colab needs only a Google account. It comes with most of the libraries used in this course already installed, and it can provide a GPU for the neural network weeks at the end of the term.

To work on a notebook that has been shared with you, open it and choose **File > Save a copy in Drive**. You can then edit and run your copy.

## The course package

The datasets and a few helper functions for this course are kept in a public GitHub repository named `dsci_408`. Most notebooks begin with a cell that downloads a fresh copy of it into the Colab session.

```python
%%capture
!rm dsci_408 -r
!git clone https://github.com/drbeane/dsci_408.git
```

The first line hides the cell's output. The second removes any old copy, and the third downloads the current one. After this cell runs, the datasets are available in the folder `dsci_408/data/`, and helper functions can be imported from `dsci_408.scripts`.

## The main libraries

The libraries listed below appear in nearly every notebook. They are listed roughly in the order in which you will meet them.

- **NumPy** provides arrays of numbers and fast operations on them. Models in this course take their inputs as NumPy arrays.
- **pandas** provides the DataFrame, a table with named columns. We use it to load, inspect, and clean data.
- **Matplotlib** draws plots. We use it to look at data and to show how models behave.
- **scikit-learn** provides learning algorithms, tools for preparing data, and tools for evaluating models. It is the main library for Weeks 2 through 13.
- **XGBoost**, **LightGBM**, and **Optuna** are used in Weeks 11 and 13 for boosted trees and automated tuning.
- **PyTorch** is used in Weeks 14 and 15 to build neural networks.

These libraries are usually imported under short names.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

From scikit-learn, we import only the tools a notebook needs, by name. For example, the line below imports the class used for linear regression.

```python
from sklearn.linear_model import LinearRegression
```

## A first look at a dataset

The code below loads a dataset of past credit card customers into a DataFrame, shuffles its rows, and displays the first five.

```python
credit = pd.read_csv('dsci_408/data/credit_card_default.csv')
credit = credit.sample(frac=1, random_state=1)
credit.head()
```

Each row is one customer, called an **observation**, and each column is one variable. The `sample(frac=1, random_state=1)` step shuffles the rows. Setting `random_state` makes the shuffle the same every time the notebook runs, so results can be reproduced. Many functions in this course accept a `random_state` argument for the same reason.

A few more commands give a quick summary of any dataset. The `shape` attribute reports the number of rows and columns, and the chained call below counts the missing values in each column.

```python
print(credit.shape)
credit.isnull().sum().to_frame().T
```

```text
(30000, 24)
```

This dataset has 30,000 observations, 24 columns, and no missing values. Next week, we will use it to train a first model.

## Displaying results

When a notebook shows a DataFrame, it looks best when it is the last line of a cell, or when it is passed to `display()`, rather than printed with `print()`. Arrays and short values can be printed as usual.

## Key terms

- **Google Colab**: A free Google service that runs Jupyter notebooks in a web browser, with common data science libraries already installed.
- **DataFrame**: A pandas table with named columns, in which each row is usually one observation.
- **Observation**: One row of a dataset, such as one customer, one house, or one image. Observations are also called instances, samples, or records.
- **scikit-learn**: A Python library that provides learning algorithms and tools for preparing data and evaluating models. It is imported as `sklearn`.
