# Week 12: Kernels

**DSCI 408/508 Machine Learning** · More models and regularization

A support vector classifier draws a straight boundary. Kernels let it draw curved ones, by implicitly working with many new features built from the original ones. This lesson explains the idea and introduces the two most common kernels.

## Curved boundaries from new features

Some classes cannot be separated by any straight line. A clear example is two concentric rings of points, one class inside the other. No line can split them.

But suppose we add a new feature, the squared distance from the center, $x_1^2 + x_2^2$. Points in the inner ring have small values of this feature, and points in the outer ring have large ones. In the new three-dimensional space, a flat plane separates the classes easily. Mapped back to the original two features, that flat plane becomes a circle.

This is a general strategy. A linear model on transformed features, such as squares and products of the originals, can produce a curved boundary in the original space. Week 13 uses the same idea with polynomial features for regression.

## The kernel trick

Creating new features explicitly has a cost. With many original features and high powers, the number of new features can be enormous. Support vector machines avoid this through what is known as the **kernel trick**.

The mathematics of an SVM turns out to use the features only through similarities between pairs of observations. A **kernel** is a function that calculates those similarities directly, as if the observations had been transformed into a larger feature space, without ever building that space. This lets an SVM work in feature spaces with huge numbers of dimensions, or even infinitely many, at a manageable cost.

You do not need the details of the mathematics to use kernels well. The practical point is that choosing a kernel chooses the kind of curved boundary the SVM can draw.

![Three SVM boundaries. A linear kernel cannot separate two concentric rings; a degree-2 polynomial kernel draws a circle around the inner ring; an RBF kernel draws a smooth curve between two interlocking crescents.](/images/ml-svm-kernels.png)

## The polynomial kernel

The **polynomial kernel** behaves like an SVM trained on all polynomial combinations of the features up to a chosen **degree**. With degree 2, it can draw circles, ellipses, and other curves of that kind, which is exactly what the rings in the figure need. Higher degrees allow more complicated shapes, but they also overfit more easily and can be numerically unstable.

Its hyperparameters are the degree and $C$.

## The RBF kernel

The **radial basis function kernel**, or **RBF kernel**, is the most widely used kernel, and it is scikit-learn's default. It measures the similarity of two observations by how close they are:

$$k(x, z) = e^{-\gamma \|x - z\|^2}$$

Nearby observations have a similarity close to 1, and distant ones have a similarity close to 0. An SVM with an RBF kernel can draw almost any smooth boundary. In a sense, it combines the margin idea of SVMs with the "nearby points matter" idea of KNN.

Its hyperparameters are $C$ and $\gamma$ (gamma).

- **$\gamma$ controls how far the influence of each training observation reaches.** A large $\gamma$ makes the similarity fall off quickly with distance, so each support vector affects only a small neighborhood. The boundary can then wiggle around individual points, which overfits. A small $\gamma$ spreads each observation's influence widely, which gives a smoother boundary and can underfit.
- **$C$ works as before**, trading margin width against violations.

The two interact, so they are usually tuned together with a grid search over log scales, such as $\{0.1, 1, 10, 100\}$ for each.

## When to use an SVM

The list below summarizes when SVMs are a good fit.

- **They do well** on small and medium datasets, especially those with many features relative to observations, and on problems where a smooth, flexible boundary is needed.
- **They do less well** on very large datasets, where training becomes slow, and on problems where calibrated probabilities or easy interpretation matters.
- **On large tabular datasets**, gradient boosted trees are often more accurate and faster.

Scaling the features remains essential for every kernel.

## Key terms

- **Kernel**: A function that measures the similarity of two observations as if they had been transformed into a larger feature space, letting an SVM draw curved boundaries.
- **Kernel trick**: Using a kernel to fit a linear model in a transformed feature space without ever calculating the transformed features.
- **Polynomial kernel**: A kernel that lets an SVM draw boundaries equivalent to those of a linear model on polynomial features up to a chosen degree.
- **RBF kernel**: The radial basis function kernel, $e^{-\gamma\|x-z\|^2}$, which measures similarity by closeness and lets an SVM draw flexible, smooth boundaries.
- **Gamma**: The RBF kernel hyperparameter that controls how quickly similarity falls off with distance. Larger values give more flexible boundaries.
