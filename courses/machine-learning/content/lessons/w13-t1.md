# Week 13: Polynomial features and model flexibility

**DSCI 408/508 Machine Learning** · More models and regularization

A linear model can fit curves if we give it the right features. This lesson shows how polynomial features make linear regression more flexible, and why that flexibility leads to the overfitting problem that regularization, in the next lesson, is designed to solve.

## Polynomial features

A linear regression model is linear in its coefficients, but nothing requires its features to be the raw measurements. If we add the square and the cube of a feature $x$, the model

$$\hat{y} = \beta_0 + \beta_1 x + \beta_2 x^2 + \beta_3 x^3$$

is still fit by ordinary least squares, yet as a function of $x$ it is a cubic curve. These added columns are called **polynomial features**, and the highest power used is the **degree**.

With several features, polynomial features also include products of features, such as $x_1 x_2$. These **interaction terms** let the effect of one feature depend on the value of another. For example, an interaction between square footage and neighborhood lets the price of an extra square foot differ by neighborhood.

The number of polynomial features grows quickly. With 10 original features and degree 2, there are 65 features, counting the originals, their squares, and every pairwise product. With degree 3, there are 285.

## Degree as a flexibility setting

The degree acts like a hyperparameter that controls flexibility. The figure below fits polynomials of degree 1, 5, and 15 to the same 50 points, which were generated from a seventh-degree curve plus random noise.

![Three polynomial fits to the same noisy points. The degree-1 line misses the curve, the degree-5 curve follows it, and the degree-15 curve wiggles through individual points and swings wildly at the edges.](/images/ml-under-over-fit.png)

The pattern is the one from Week 3.

- At degree 1, the model underfits.
- At a moderate degree, it captures the shape of the data.
- At degree 15, it overfits. It passes close to many training points, but it swings to extreme values between and beyond them, especially near the edges of the data.

As the degree rises, the training $r^2$ keeps rising, while the CV $r^2$ rises and then falls.

## Large coefficients are a symptom

When an unregularized polynomial model overfits, its coefficients tend to become very large, with alternating signs. For example, a degree-11 model fit to the data above, with scaled features, has coefficients in the hundreds, such as $+388$ for one power and $-389$ for the next. The huge positive and negative terms almost cancel each other out at the training points, which lets the curve pass near them. But between the training points, the cancellation breaks down, and the curve swings wildly.

This suggests a fix. If large coefficients are a symptom of overfitting, we can discourage them directly. Instead of choosing the coefficients that only minimize training error, we can choose coefficients that balance low training error against small size. This idea is called **regularization**, and it is the subject of the next lesson.

## Choosing the degree or regularizing

There are two broad ways to control the flexibility of a polynomial model.

- **Choose the degree** by cross-validation. This is simple, but it offers only coarse control, since the degree is a whole number and each step can change the model a lot.
- **Use a high degree and regularize.** This keeps the flexibility available but makes the model pay for using it. The strength of the penalty can be tuned continuously, which gives finer control.

Regularization applies far beyond polynomial features. Any linear model with many features can overfit in the same way, and the same penalties help.

## Key terms

- **Polynomial features**: New features made from powers of the original features, and from products of them, so that a linear model can fit curves.
- **Interaction term**: A feature equal to the product of two features, which lets the effect of one depend on the value of the other.
- **Regularization**: Constraining a model during training, usually by adding a penalty for complexity to its loss function, in order to reduce overfitting.
