# Week 5: Multiclass logistic regression

**DSCI 408/508 Machine Learning** · Linear models and evaluation

The logistic regression model from the previous lessons handles two classes. This lesson extends it to three or more classes using the softmax function, which also appears in neural networks.

## The softmax function

The sigmoid turns one score into one probability. For several classes, we need to turn several scores into a set of probabilities that are all positive and add up to 1. The **softmax function** does this. Given scores $z_0, z_1, \ldots, z_{M-1}$, one per class, it returns

$$\text{softmax}_m(z_0, \ldots, z_{M-1}) = \frac{e^{z_m}}{\sum_{j=0}^{M-1} e^{z_j}}$$

for each class $m$. Exponentiating makes every value positive, and dividing by the total makes them add up to 1. Larger scores get larger probabilities, and because of the exponential, the largest score tends to get a disproportionately large share.

For example, scores of 2.0, 1.0, and 0.1 become probabilities of about 0.66, 0.24, and 0.10.

With exactly two classes, softmax reduces to the sigmoid, so it is a true generalization of the binary model.

## Multinomial logistic regression

Suppose there are $M$ classes and $k$ features. **Multinomial logistic regression** gives each class its own linear score, with its own intercept and coefficients:

$$z_m = b_{m,0} + b_{m,1} x^{(1)} + b_{m,2} x^{(2)} + \cdots + b_{m,k} x^{(k)}, \qquad m = 0, 1, \ldots, M-1$$

It then passes the $M$ scores through softmax to get a probability for each class:

$$\hat{p}_m = \frac{e^{z_m}}{\sum_{j} e^{z_j}}$$

The predicted class is the one with the highest probability, which is also the one with the highest score.

Training works the same way as in the binary case. For each observation, $\hat{\pi}_i$ is the probability the model gives to the observation's actual class, and the solver chooses the parameters that minimize the negative log-likelihood, $-\sum \ln \hat{\pi}_i$.

The decision boundary between any two classes is still where their scores are equal, which is a straight line (or plane). With three classes in two dimensions, the plane is divided into three regions by straight-edged boundaries.

## An example: the iris dataset

The iris dataset is a classic small dataset in statistics. It records four measurements for 150 flowers from three species of iris: setosa, versicolor, and virginica. The measurements are the length and width of the petals and of the sepals, which are the leaf-like parts beneath the petals.

A multinomial logistic regression model trained on all four features learns three sets of coefficients, one per species, so it has 3 intercepts and 12 coefficients in total. It classifies about 97% of flowers correctly under 10-fold cross-validation. Setosa is easy to separate from the other two species by petal size alone. Most of the remaining errors come from versicolor and virginica flowers whose measurements overlap.

## One-vs-rest

There is a second common way to extend a binary classifier to several classes, called **one-vs-rest**. It trains $M$ separate binary models, each one distinguishing a single class from all the others, and predicts the class whose model is most confident. One-vs-rest can be used with any binary classifier. In scikit-learn, `LogisticRegression` uses the multinomial approach by default, and other tools, such as some evaluation metrics, use one-vs-rest. The two usually give similar results.

## Key terms

- **Softmax function**: A function that turns a list of scores into probabilities that are positive and sum to 1, by exponentiating each score and dividing by the total.
- **Multinomial logistic regression**: An extension of logistic regression to three or more classes, which computes one linear score per class and converts the scores to probabilities with softmax.
- **One-vs-rest**: A way to handle several classes with binary classifiers, by training one model per class to separate that class from all the others.
