# Week 12: K-nearest neighbors

**DSCI 408/508 Machine Learning** · More models and regularization

K-nearest neighbors predicts a label for a new observation by looking at the training observations closest to it. It is one of the simplest learning algorithms, and it shows clearly why distance, scaling, and the number of features matter.

## Predicting from neighbors

A **K-nearest neighbors** model, or **KNN** model, makes a prediction for a new observation in three steps.

1. Calculate the distance from the new observation to every training observation.
2. Find the $K$ training observations with the smallest distances. These are its **nearest neighbors**.
3. For classification, predict the class that is most common among the neighbors. For regression, predict the average of their labels.

KNN can also estimate class probabilities, as the proportion of neighbors in each class. With $K = 10$, if 7 neighbors are in class 1, the estimated probability of class 1 is 0.7.

The usual measure of distance is the ordinary straight-line distance, called **Euclidean distance**. For two observations with feature values $(x_1, \ldots, x_m)$ and $(z_1, \ldots, z_m)$, it is

$$d = \sqrt{\sum_{i=1}^{m} (x_i - z_i)^2}$$

## Training is just storing

KNN is unusual in that it has no parameters to learn. "Training" a KNN model simply stores the training set. All of the work happens at prediction time, when distances must be calculated. This makes training instant, but prediction slow for large datasets. With a million training observations, classifying one new observation requires a million distance calculations. Specialized data structures can speed this up, but KNN remains slower to predict than most models.

## Choosing K

The number of neighbors $K$ is KNN's main hyperparameter, and it controls the model's flexibility.

![Classification regions for KNN models on the same data. With K equal to 1, the regions are jagged islands around individual points; with K equal to 25, the boundary is smooth; with K equal to 200, it is nearly straight.](/images/ml-knn-k.png)

- **Small $K$** gives a flexible model. With $K = 1$, every training point is classified correctly, and the boundary bends around every noisy point. This overfits.
- **Large $K$** gives a smooth, rigid model. With very large $K$, predictions are averaged over so many neighbors that local structure is lost. This underfits.

As usual, $K$ is chosen by cross-validation. For binary classification, odd values of $K$ avoid tied votes.

## Scaling matters

Because KNN compares observations by distance, it is very sensitive to the scales of the features. Suppose one feature is annual income, ranging over tens of thousands of dollars, and another is age, ranging over a few decades. Differences in income will dominate every distance, and age will be effectively ignored. Scaling the features, by standardization or normalization, puts them on an equal footing. It is almost always necessary before using KNN.

Scaling is a choice about what "close" means, so it is worth thinking about. Standardizing gives every feature equal weight, which may or may not suit the problem.

## The curse of dimensionality

KNN works well with a small number of informative features, but it struggles when there are many. This is due to a phenomenon called the **curse of dimensionality**.

In high-dimensional spaces, distances behave in an unexpected way. If we pick many pairs of random points and measure the distances between them, then in two dimensions the distances vary widely: some pairs are close and some are far apart. But as the number of dimensions grows, the distances bunch together around a typical value, as the figure below shows.

![Histograms of distances between random pairs of points in 2, 10, and 500 dimensions. The distances are spread widely in 2 dimensions and concentrated in a narrow band in 500 dimensions.](/images/ml-curse-dimensionality.png)

When every training observation is about the same distance away, the "nearest" neighbors are barely nearer than anything else, so they carry little information. Irrelevant features make this worse, since each one adds noise to every distance. Choosing a smaller set of informative features, or using a model that weighs features by their usefulness, can help.

## Strengths and weaknesses

KNN is easy to understand, needs no training time, handles any number of classes naturally, and can draw flexible boundaries. Its weaknesses are slow predictions on large datasets, the need for scaled features and a meaningful notion of distance, and poor performance with many features.

## Key terms

- **K-nearest neighbors (KNN)**: A model that predicts the label of a new observation from the labels of the $K$ training observations closest to it.
- **Euclidean distance**: The straight-line distance between two points, the square root of the sum of squared differences of their coordinates.
- **Nearest neighbors**: The training observations closest to a given observation, as measured by a chosen distance.
- **Curse of dimensionality**: The tendency, in spaces with many features, for distances between points to become similar, which makes nearness less informative and harms distance-based methods.
