# Week 4: Lab 2

**DSCI 408/508 Machine Learning** · Linear models and evaluation

In this lab, you will build linear regression models for two pricing problems, interpret their coefficients, and see how transforming a feature and a label can turn a curved relationship into a straight one.

## The data

The lab has two parts, each with its own dataset.

- **California housing.** Each observation is a block group from the 1990 U.S. Census of California, with features such as median income, house age, average number of rooms, and location. The label is the median house value. The data is loaded with scikit-learn's `fetch_california_housing()` function.
- **Diamonds.** Each observation is one diamond, with its weight in carats, its dimensions, and its depth and table percentages. The label is its price. The file is `dsci_408/data/diamonds.csv`, and five more diamonds for prediction are in `dsci_408/data/diamonds_new.csv`.

## What you will do

**Part 1: California housing.** These steps are listed in the order you will carry them out.

1. Load the data, shuffle it, and plot a histogram of the label.
2. Build a pipeline with `StandardScaler` and `LinearRegression`, and fit it.
3. Report the training $r^2$ and the 10-fold CV $r^2$.
4. Display the standardized coefficients, and make a bar chart of their absolute values.
5. In a text cell, name the two most important features and say whether the sign of each coefficient makes sense.

**Part 2: Diamonds.** These steps are also listed in order.

1. Load the data, shuffle it, and plot a histogram of `price`.
2. Make side-by-side scatter plots of price against carat, and of the natural logarithm of price against the natural logarithm of carat. Describe the difference.
3. Using `log_carat` in place of `carat`, along with the other numerical features, fit a scaled linear regression that predicts `log_price`. Report its training and CV $r^2$.
4. Display the coefficients and a feature importance chart.
5. Predict log prices for the five new diamonds, and convert them back to prices with `np.exp()`.

## Instructions

1. Open the lab notebook from the link your instructor provides, and choose **File > Save a copy in Drive**.
2. Rename your copy to replace "Username" with your username, and add your name to the first cell.
3. Complete each part. Use only the imports provided in the notebook.

> **Instructor note**: Proposed revision of the old Lab 2. Part 1 replaces the Boston Housing data with California Housing (`sklearn.datasets.fetch_california_housing`), because the Boston data includes a race-based feature (`b`) and scikit-learn removed it for that reason. Part 2 (Diamonds) is unchanged apart from the interpretation question. The Colab link and Notebook Renderer step are still to be added.

## Submission

1. Choose **Runtime > Restart session and run all**, and check that every cell runs without errors.
2. Share your notebook so that anyone with the link can view it, and copy the link.
3. Render the notebook with the Notebook Renderer and submit the resulting HTML file to Canvas.
