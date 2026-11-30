# Week 9: How decision trees make predictions

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

Decision trees predict by asking a sequence of yes-or-no questions about the features. They are easy to read, need little preprocessing, and are the building blocks of some of the strongest models in this course. This lesson explains how a trained tree makes predictions.

## A tree of questions

A **decision tree** is a set of rules arranged like an upside-down tree. To make a prediction for an observation, we start at the top and answer one question at each step, following the branch that matches our answer until we reach the bottom.

- The top question is the **root node**.
- Each question further down is an **internal node**. A question compares one feature with a threshold, such as "Is `PAY_0` at most 1.5?"
- The nodes at the bottom, which ask no question, are **leaf nodes**. Each leaf holds a prediction.

The figure below shows a small tree trained to separate two classes using two features, `x1` and `x2`. Each box lists its question, its Gini impurity (explained in the next lesson), the number of training observations that reached it, and how those observations are split between the classes.

![A decision tree with a root question about x2, two second-level questions, and four colored leaves, each labeled with its sample count and majority class.](/images/ml-tree-diagram.png)

The **depth** of a tree is the number of questions on its longest path from the root to a leaf. The tree above has a depth of 2.

## What a leaf predicts

Each leaf's prediction is based on the training observations that ended up in it.

- For classification, a leaf predicts its most common class. It can also estimate class probabilities as the proportion of each class among its training observations. A leaf containing 40 observations of class 1 and 10 of class 0 predicts class 1 with an estimated probability of 0.8.
- For regression, a leaf predicts the mean label of its training observations.

## Dividing the feature space

Each question splits the observations into two groups by comparing a single feature with a threshold. Geometrically, that is a straight cut perpendicular to one axis. A tree therefore divides the feature space into rectangular regions (boxes, in higher dimensions), one per leaf, and assigns each region a single prediction.

This gives trees a characteristic "staircase" look. The figure below shows trees of depth 1, 3, and 12 trained on the same data.

![Classification regions for three trees on the same two-class data. Depth 1 splits the plane in two with one straight line, depth 3 makes a few rectangles, and depth 12 creates many small rectangles around individual points.](/images/ml-tree-depths.png)

A depth-1 tree, sometimes called a **stump**, can make only one cut. Deeper trees can carve out more detailed shapes, approximating curved boundaries with many small steps. At depth 12, the tree has drawn tiny boxes around individual training points, which is a clear sign of overfitting.

## Strengths and weaknesses

Decision trees have several advantages, listed below.

- **They are easy to interpret.** A shallow tree can be read as plain rules, which is valuable when decisions must be explained.
- **They need little preprocessing.** Because each split looks at one feature at a time, scaling makes no difference, and features with very different ranges are fine.
- **They capture interactions and nonlinear patterns.** A tree can learn that a feature matters only when another feature is in a certain range.
- **They handle regression and classification** in the same way.

They also have weaknesses, listed below.

- **They overfit easily.** A deep tree can memorize its training data, so its depth and other settings must be controlled.
- **They are unstable.** A small change in the training data can produce a very different tree, because an early split affects everything below it.
- **Their boundaries are boxy.** A smooth or diagonal boundary needs many splits to approximate.

The instability and tendency to overfit are exactly what the ensemble methods in Week 11 fix, by combining many trees.

## Key terms

- **Decision tree**: A model that predicts by asking a sequence of yes-or-no questions about the features, each comparing one feature with a threshold, until it reaches a leaf.
- **Root node**: The first question at the top of a decision tree.
- **Leaf node**: A node at the bottom of a decision tree, which asks no question and holds a prediction.
- **Depth**: The number of questions on the longest path from the root of a tree to a leaf.
