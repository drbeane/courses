# Week 11: Random forests

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

A random forest is an ensemble of many decision trees, each trained on a slightly different version of the data. It is one of the most reliable general-purpose methods in machine learning. This lesson explains how a random forest makes its trees different from one another and why that works.

## Many trees, made different

A **random forest** trains many decision trees, often hundreds, all with the same hyperparameters, and combines their predictions by soft voting for classification or by averaging for regression. As the previous lesson explained, an ensemble of identical trees would be pointless, so a random forest uses two sources of randomness to make its trees diverse.

**Bootstrap samples.** Each tree is trained on its own **bootstrap sample** of the training data. If the training set has $n$ observations, a bootstrap sample is made by drawing $n$ observations at random, with replacement. Some observations are drawn more than once and others not at all. On average, a bootstrap sample contains about 63% of the distinct original observations. Training models on bootstrap samples and averaging them is called **bagging**, short for "bootstrap aggregating."

**Random feature subsets.** At each split, a tree in a random forest considers only a random subset of the features, rather than all of them. This keeps one strong feature from dominating the top of every tree. Without it, the trees would tend to look alike, because they would all make the same first few splits.

## Why it works

Each tree in a forest is usually grown deep, so each one has low bias but high variance. It overfits its own bootstrap sample in its own idiosyncratic way. When the trees vote, those idiosyncrasies tend to be outvoted, while the patterns they share, which are more likely to be real, come through. The result is a model that is nearly as flexible as a deep tree but far less prone to overfitting.

The figure below compares a single deep tree with a forest of 200 trees on the same data. The single tree draws jagged boxes around individual points. The forest's boundary is smoother and closer to the true shape of the classes.

![Two classification maps of the same two-class data. A single deep tree draws many small, jagged rectangles, while a random forest of 200 trees draws a smoother boundary.](/images/ml-tree-vs-forest.png)

The average of the trees' class probabilities also tends to be better calibrated than a single tree's, whose leaves often give probabilities of exactly 0 or 1.

## Hyperparameters

A random forest has the usual tree hyperparameters, which apply to every tree, plus a few of its own. The most important are listed below.

- **`n_estimators`** sets the number of trees. More trees almost never hurt accuracy. They reduce the randomness in the forest's predictions, but with diminishing returns and at the cost of time. A few hundred is often plenty.
- **`max_features`** sets how many features are considered at each split. Smaller values make the trees more diverse. For classification, scikit-learn's default is the square root of the number of features.
- **`max_depth`** and **`min_samples_leaf`** control the size of each tree. Forests are less sensitive to these than single trees, and deep trees often work well.

Random forests are known for working well with little tuning, which makes them a strong first model to try on a new tabular dataset.

## Out-of-bag estimates

Because each tree's bootstrap sample leaves out about a third of the observations, each observation is unseen by about a third of the trees. Scoring each observation using only those trees gives an **out-of-bag estimate** of performance, which works much like cross-validation but comes almost free. In scikit-learn, it is turned on with `oob_score=True`.

## Strengths and weaknesses

Random forests are accurate, robust to noisy features, need no scaling, and rarely overfit badly. Their trees can be trained in parallel. Their main weaknesses are that they are slower and larger than a single tree, they cannot be read as simple rules, and, like all tree models, they cannot predict values outside the range of labels seen in training.

## Key terms

- **Random forest**: An ensemble of decision trees, each trained on a bootstrap sample and considering a random subset of features at each split, whose predictions are combined by voting or averaging.
- **Bootstrap sample**: A sample of $n$ observations drawn at random, with replacement, from a dataset of $n$ observations.
- **Bagging**: Training models on separate bootstrap samples and combining their predictions. The name is short for bootstrap aggregating.
- **Out-of-bag estimate**: An estimate of a forest's performance made by scoring each observation using only the trees whose bootstrap samples left it out.
