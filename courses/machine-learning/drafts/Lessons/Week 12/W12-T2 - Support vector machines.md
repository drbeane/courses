# Week 12: Support vector machines

**DSCI 408/508 Machine Learning** · More models and regularization

Support vector machines are classifiers built on a geometric idea: when two classes can be separated, choose the boundary that leaves the widest possible gap between them. This lesson explains maximum margin classifiers and the soft margin version used in practice.

## Many ways to separate two classes

When two classes can be separated by a straight line, there are usually infinitely many lines that do it. Logistic regression picks one by maximizing likelihood, which takes every observation into account. A support vector machine uses a different principle.

Think of the boundary as a road between the two classes. A line that passes very close to some observations is risky, because a new observation only slightly different from those would land on the wrong side. A line with plenty of room on both sides seems safer.

## The maximum margin classifier

The **margin** of a linear boundary is the distance from the boundary to the closest training observation. A **maximum margin classifier** chooses the boundary with the largest possible margin. Picture the widest road that can be driven between the two classes, with the boundary as its center line.

![Two separable classes with a solid boundary line and two dashed lines marking the edges of the margin. The few points that touch the dashed lines are circled as support vectors.](/images/ml-svm-margin.png)

The observations that lie on the edges of the road are called **support vectors**. They are the only observations that determine the boundary. Moving any other observation, as long as it stays off the road, would not change the boundary at all. This is very different from logistic regression, where every observation has some influence.

## The soft margin classifier

The maximum margin classifier has two serious problems.

- If the classes overlap, which is common in real data, no line separates them, and the maximum margin classifier does not exist.
- Even when a separating line exists, a single unusual observation near the other class can force the road to become very narrow, which tends to generalize poorly.

The **soft margin classifier** fixes both problems by allowing some observations to fall inside the road, or even on the wrong side of the boundary, at a cost. Training balances two goals: a wide margin, and a small total penalty for violations. This kind of model is usually called a **support vector classifier**, and with the kernels in the next lesson, a **support vector machine (SVM)**.

## The C hyperparameter

The balance between a wide margin and few violations is set by a hyperparameter called $C$.

- **Large $C$** makes violations expensive. The model tries hard to classify every training observation correctly, so the margin is narrow. This gives a flexible model that can overfit.
- **Small $C$** makes violations cheap. The model accepts more of them in exchange for a wide margin. This gives a more rigid model that can underfit.

With small $C$, more observations lie on or inside the road, so there are more support vectors. The boundary then depends on more of the data, which tends to make it more stable. As always, $C$ should be chosen by cross-validation, usually over a log scale such as $0.01, 0.1, 1, 10, 100$.

## Practical notes

A few practical points apply to every support vector machine.

- **Scale the features.** The margin is a distance, so, as with KNN, features on larger scales would dominate it.
- **Probabilities need extra work.** An SVM naturally produces a class and a score for how far an observation is from the boundary, not a probability. Scikit-learn can estimate probabilities if `probability=True` is set, using an extra internal cross-validation step, which makes training slower.
- **Multiclass problems** are handled by training several binary classifiers behind the scenes. Scikit-learn does this automatically.
- **Training time grows quickly with the number of observations.** SVMs are well suited to small and medium datasets, up to tens of thousands of observations, but they become slow beyond that.

So far, the boundary is still a straight line. The next lesson shows how kernels let an SVM draw curved boundaries.

## Key terms

- **Margin**: The distance from a classifier's decision boundary to the nearest training observation.
- **Maximum margin classifier**: A linear classifier that separates two classes with the largest possible margin.
- **Support vector**: A training observation that lies on the edge of the margin or inside it. Support vectors are the only observations that determine an SVM's boundary.
- **Soft margin**: A margin that allows some observations to fall inside it or on the wrong side of the boundary, at a cost set by the hyperparameter $C$.
- **Support vector machine (SVM)**: A classifier that finds a maximum soft margin boundary, often after applying a kernel so that the boundary can be curved.
