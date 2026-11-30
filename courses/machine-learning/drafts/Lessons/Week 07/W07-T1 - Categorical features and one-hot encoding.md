# Week 7: Categorical features and one-hot encoding

**DSCI 408/508 Machine Learning** · Preparing data

Real datasets often include categories, such as a job title, a state, or a product type. Most learning algorithms need numbers as inputs, so these features must be encoded first. This lesson explains one-hot encoding, the most common way to do that.

## Categorical features

A feature is **categorical** if it takes values from a fixed set of categories, such as a professor's rank (assistant, associate, or full professor) or a car's region of origin (USA, Europe, or Asia). The possible values are called the feature's **levels**. Categorical features are sometimes stored as numbers, like a region coded 1, 2, or 3, but those numbers are only labels and have no quantitative meaning.

That last point is why we cannot simply feed category codes into a model. If regions were coded 1, 2, and 3, a linear model would treat Asia (3) as "more" than Europe (2) by the same amount that Europe is "more" than the USA (1). That ordering is invented, and it would distort the model.

Some categorical features do have a natural order, such as "low," "medium," and "high." These are called **ordinal** features, and it is sometimes reasonable to encode them as 1, 2, 3. Features with no order are called **nominal**.

## One-hot encoding

**One-hot encoding** replaces a categorical feature with $K$ levels by $K$ new binary features, called **dummy variables**. Each dummy variable corresponds to one level. For each observation, the dummy variable for its level is set to 1, and all the others are set to 0. Exactly one of them is "hot."

For example, a feature `Z` with four levels, `a`, `b`, `c`, and `d`, becomes four dummy variables.

| Z |   | Z_a | Z_b | Z_c | Z_d |
|---|---|---|---|---|---|
| a | → | 1 | 0 | 0 | 0 |
| b | → | 0 | 1 | 0 | 0 |
| c | → | 0 | 0 | 1 | 0 |
| d | → | 0 | 0 | 0 | 1 |

In a linear model, each dummy variable gets its own coefficient, so the model can learn a separate adjustment for each level without imposing any order.

## Fitting an encoder

An encoder has to learn which levels exist. In scikit-learn, we **fit** a `OneHotEncoder` on the training data, which records the levels of each feature, and then **transform** any dataset with it. This matters because new data might be missing some levels or contain levels never seen in training.

- If a new observation has a level the encoder never saw, such as a new region, the encoder needs instructions. Setting `handle_unknown='ignore'` makes it set all of that feature's dummy variables to 0 rather than raising an error.
- The encoder always produces the same columns, in the same order, no matter which levels appear in the data being transformed. That keeps the features lined up with what the model expects.

## Dropping a dummy variable

The dummy variables for one feature contain redundant information. If you know the values of all but one of them, you can work out the last one, because exactly one must equal 1. This redundancy causes problems for some models. In an unregularized linear regression, it means there is no single best set of coefficients, which makes the coefficients hard to interpret.

A common fix is to drop one dummy variable per feature. The dropped level becomes the **reference level**, and each remaining coefficient describes the difference between its level and the reference. For example, if assistant professor is the reference, then the coefficient for full professor is the predicted salary difference between a full and an assistant professor, other features held fixed.

Dropping a column does not change the predictions of an ordinary linear regression. Many other models, such as decision trees and regularized models, do not need it at all. A middle ground is to drop a column only for features with exactly two levels, where the second dummy variable is just the opposite of the first.

## Sparse arrays

A feature with many levels, such as a postal code, can produce hundreds of dummy variables, almost all of which are 0. An array in which most entries are 0 is called **sparse**. Storing it as an ordinary array wastes memory, so encoders often return a **sparse matrix** instead, which stores only the positions and values of the nonzero entries. Most scikit-learn models accept sparse matrices directly.

## Key terms

- **Categorical feature**: A feature whose values come from a fixed set of categories, called levels, rather than being meaningful numbers.
- **Level**: One of the possible values of a categorical feature.
- **One-hot encoding**: Replacing a categorical feature with one binary dummy variable per level, set to 1 for the observation's level and 0 otherwise.
- **Dummy variable**: A binary feature created by one-hot encoding to indicate whether an observation has a particular level.
- **Reference level**: The level whose dummy variable is dropped in one-hot encoding. The remaining coefficients are interpreted relative to it.
- **Sparse matrix**: A way of storing an array that is mostly zeros by recording only the positions and values of its nonzero entries.
