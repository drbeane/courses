# Week 6: ROC curves and thresholds

**DSCI 408/508 Machine Learning** · Linear models and evaluation

Every choice of classification threshold gives a different confusion matrix. The ROC curve shows all of them at once, and the area under it gives a threshold-free score for a classifier. This lesson explains both and describes several ways to choose a threshold.

## How the threshold moves the rates

Suppose a model estimates $\hat{p}$, the probability of the positive class, for each observation, and we predict positive when $\hat{p} \geq t$ for some threshold $t$.

- At $t = 1$, essentially nothing is predicted positive, so the true positive rate (TPR) and false positive rate (FPR) are both 0.
- At $t = 0$, everything is predicted positive, so TPR and FPR are both 1.
- In between, lowering $t$ raises both rates. We catch more real positives, but we also raise more false alarms.

A good model raises TPR much faster than FPR as the threshold falls, because it gives most positives higher probabilities than most negatives.

## The ROC curve

The **receiver operating characteristic curve**, or **ROC curve**, plots the pair (FPR, TPR) for every possible threshold. Its odd name comes from its origin in analyzing radar signals during World War II.

![An ROC curve that bows up toward the top-left corner, above a dashed diagonal line for random guessing. One point on the curve is marked as the threshold with the best Youden's J.](/images/ml-roc.png)

Some landmarks help in reading it.

- The **top-left corner**, (0, 1), is a perfect classifier: it catches every positive with no false alarms.
- The **diagonal line** from (0, 0) to (1, 1) is what we would expect from random guessing.
- A curve that **bows toward the top-left corner** belongs to a model that separates the classes well. The closer it gets to the corner, the better.

## Area under the curve

The **area under the ROC curve**, or **AUC**, summarizes the whole curve in one number between 0 and 1.

- An AUC near 1 means the model separates the classes almost perfectly.
- An AUC near 0.5 means the model does no better than random guessing.

AUC has a useful interpretation. It is the probability that, if we pick one positive and one negative observation at random, the model gives the positive one a higher probability. Because it does not depend on any particular threshold or on the proportion of each class, AUC is often more informative than accuracy for imbalanced problems. The model from the previous two lessons, which had poor recall at the default threshold, has an AUC of about 0.79, so its probabilities rank observations reasonably well. Its problem was the threshold, not the model.

AUC can be extended to multiclass problems by averaging one-vs-rest AUCs over the classes. In scikit-learn, this is `scoring='roc_auc_ovr'`.

## Choosing a threshold

The ROC curve shows the options, but it does not choose among them. The right threshold depends on the costs of each kind of mistake. Four common approaches are described below, from the most general to the most specific.

- **Youden's J statistic.** Choose the threshold that maximizes $J = \text{TPR} - \text{FPR}$. Geometrically, this is the point on the curve farthest above the diagonal. It treats a false positive and a false negative as equally costly.
- **Closest to the corner.** Choose the point on the curve nearest the top-left corner, which minimizes $\sqrt{(1 - \text{TPR})^2 + \text{FPR}^2}$. It usually gives a threshold similar to Youden's.
- **Minimum expected cost.** Assign a cost $C_{FP}$ to each false positive and $C_{FN}$ to each false negative, let $P$ be the proportion of positives, and choose the threshold that minimizes
$$\text{Expected cost} = C_{FP} \cdot \text{FPR} \cdot (1 - P) + C_{FN} \cdot (1 - \text{TPR}) \cdot P$$
If missing a positive is ten times as costly as a false alarm, setting $C_{FN} = 10$ and $C_{FP} = 1$ pushes the threshold down to catch more positives.
- **A required rate.** Sometimes the requirement is fixed in advance, such as "catch at least 80% of fraud." In that case, choose the highest threshold that reaches the required TPR, which keeps false alarms as low as possible.

Whichever method you use, choose the threshold with out-of-sample probabilities, from cross-validation or a validation set, so that it reflects how the model will behave on new data.

## Key terms

- **ROC curve**: A plot of the true positive rate against the false positive rate for every possible classification threshold.
- **AUC**: The area under the ROC curve, between 0 and 1. It equals the probability that a randomly chosen positive observation receives a higher predicted probability than a randomly chosen negative one.
- **Youden's J statistic**: $J = \text{TPR} - \text{FPR}$. The threshold that maximizes it gives the point on the ROC curve farthest above the diagonal.
- **Expected cost**: The average cost of a classifier's mistakes, given a cost for each false positive and each false negative, used to choose a threshold when the two mistakes differ in cost.
