# Week 9: Growing a tree with Gini impurity

**DSCI 408/508 Machine Learning** · Trees, tuning, and ensembles

A decision tree is built one split at a time, and each split is chosen to make the resulting groups as pure as possible. This lesson defines Gini impurity, the most common measure of purity, and walks through how a split is chosen.

## Greedy splitting

Finding the very best tree of a given depth would require comparing an enormous number of possible trees. Instead, training builds the tree from the top down, using a **greedy** strategy.

1. Start with all training observations in the root node.
2. Consider every feature and every possible threshold for it. For each candidate, split the node's observations into a left group (feature ≤ threshold) and a right group (feature > threshold), and score how pure the two groups are.
3. Choose the split with the best score, and create two child nodes.
4. Repeat the process on each child node, until a stopping rule is reached, such as a maximum depth or a minimum number of observations.

The strategy is called greedy because it makes the best choice at each step without looking ahead. A split that looks mediocre now might enable excellent splits later, and a greedy algorithm will miss it. In practice, greedy trees work well, and they can be trained quickly.

## Gini impurity

A node is **pure** if all of its observations belong to the same class. The **Gini impurity** measures how far a node is from pure. If a node contains observations from $K$ classes, in proportions $p_1, p_2, \ldots, p_K$, then

$$\text{Gini} = 1 - \sum_{k=1}^{K} p_k^2 = 1 - p_1^2 - p_2^2 - \cdots - p_K^2$$

A few values make the scale clear.

- A pure node, with all observations in one class, has a Gini impurity of $1 - 1^2 = 0$.
- A two-class node split 50/50 has $1 - 0.5^2 - 0.5^2 = 0.5$, which is the largest possible value for two classes.
- A two-class node split 80/20 has $1 - 0.8^2 - 0.2^2 = 0.32$.

Gini impurity has a simple interpretation. It is the probability that two observations drawn at random from the node, with replacement, belong to different classes.

## Scoring a split

Suppose a node holds $n$ observations, and a candidate split sends $n_L$ of them left and $n_R$ right. Let $G_L$ and $G_R$ be the Gini impurities of the two groups. The score of the split is the weighted average of the two impurities:

$$\text{Gini}_{\text{split}} = \frac{n_L}{n} G_L + \frac{n_R}{n} G_R$$

Weighting by size means a split cannot score well just by peeling off a handful of observations into a pure but tiny group. The algorithm chooses the split with the lowest score.

## A worked example

Suppose a node has 10 observations, 5 of each class, so its Gini impurity is 0.5. Two candidate splits are considered.

- **Split A** sends 4 observations left, all of class 1, and 6 right, with 1 of class 1 and 5 of class 0. The left group is pure, with $G_L = 0$. The right group has $G_R = 1 - (1/6)^2 - (5/6)^2 \approx 0.278$. The score is $0.4(0) + 0.6(0.278) \approx 0.167$.
- **Split B** sends 5 observations each way, each group with 3 of one class and 2 of the other. Each group has $G = 1 - 0.6^2 - 0.4^2 = 0.48$, so the score is 0.48.

Split A reduces the impurity from 0.5 to about 0.17, while split B barely helps. The algorithm chooses split A.

## Other criteria

Gini impurity is the default in scikit-learn, but there are alternatives. **Entropy**, from information theory, is another measure of impurity, and it usually leads to very similar trees. For regression trees, there are no classes, so splits are instead chosen to minimize the mean squared error of the two groups, with each group predicting its own mean label.

## Feature importance

Each split reduces impurity by some amount. Adding up those reductions for every split that uses a given feature, weighted by the number of observations involved, gives a measure of that feature's **impurity-based importance**. Scikit-learn reports these values, scaled to add up to 1, in a tree's `feature_importances_` attribute. They are a quick way to see which features a tree relies on, although they can overstate the importance of features with many distinct values.

## Key terms

- **Greedy algorithm**: An algorithm that makes the choice that looks best at each step without considering how it affects later steps.
- **Pure node**: A node in a decision tree whose training observations all belong to the same class.
- **Gini impurity**: A measure of how mixed the classes are in a node, $1 - \sum p_k^2$. It is 0 for a pure node and largest when the classes are evenly mixed.
- **Entropy**: An alternative measure of impurity from information theory, which usually produces trees very similar to those grown with Gini impurity.
- **Impurity-based importance**: A feature importance measure for trees, equal to the total reduction in impurity from all splits that use a feature.
