# Week 7: Feature scaling

**DSCI 408/508 Machine Learning** · Preparing data

Features are often measured on very different scales. A house's area might be in the thousands of square feet, while its number of bathrooms is between 1 and 4. This lesson explains why that matters for some models and describes the two most common ways to rescale features.

## Why scale features?

Some algorithms are unaffected by the scale of the features. A decision tree splits on one feature at a time, so it makes the same splits whether area is in square feet or square meters. Ordinary linear regression is also unaffected, because its coefficients simply absorb the units.

Other algorithms are strongly affected, as the list below describes.

- **Distance-based models**, such as K-nearest neighbors in Week 12, compare observations by distance. If one feature ranges over thousands and another over single digits, the large feature dominates the distance, and the small one is effectively ignored.
- **Regularized models**, in Week 13, penalize large coefficients. A feature's coefficient depends on its units, so without scaling, the penalty falls unevenly across features.
- **Models trained by iterative solvers**, such as logistic regression and neural networks, tend to converge faster and more reliably when features are on similar scales.

Scaling also makes linear model coefficients comparable, as Week 4 showed.

## Normalization

**Normalization**, also called **min-max scaling**, rescales a feature to fall between 0 and 1. Let $x_{min}$ and $x_{max}$ be the smallest and largest values of the feature in the training set. A value $x$ is transformed to

$$z = \frac{x - x_{min}}{x_{max} - x_{min}}$$

The smallest training value becomes 0, the largest becomes 1, and everything else falls proportionally in between. New observations can fall outside $[0, 1]$ if they are smaller or larger than anything in the training set.

## Standardization

**Standardization** rescales a feature to have a mean of 0 and a standard deviation of 1. Let $\bar{x}$ and $s$ be the mean and standard deviation of the feature in the training set. A value $x$ is transformed to

$$z = \frac{x - \bar{x}}{s}$$

The result, sometimes called a **z-score**, says how many standard deviations a value is above or below the training mean. A standardized value of 1.5 is one and a half standard deviations above average.

## Which to use

There is no single right choice, but the guidelines below cover most cases.

- **Standardization is the more common default.** It is used by most of the examples in this course.
- **Normalization is sensitive to outliers.** A single extreme value sets $x_{min}$ or $x_{max}$ and squeezes every other value into a narrow range. Standardization is affected by outliers too, but less severely.
- **Normalization is useful when a bounded range is needed**, as with pixel intensities in images, which are often divided by 255 to fall between 0 and 1.

In practice, the difference between the two is usually small compared with the difference between scaling and not scaling.

## Fit on the training data only

A scaler learns numbers from data: the minimum and maximum, or the mean and standard deviation. Those numbers must be learned from the training data only, and then applied unchanged to validation, test, and new data.

If we instead calculated the mean and standard deviation from all of the data, including the test set, then information about the test set would leak into the training process. The model's test score would then be slightly optimistic, because the test data was not truly unseen. This problem, called **data leakage**, is the main subject of Week 8. The same rule applies to every preprocessing step that learns from data, including encoders and imputers.

## Key terms

- **Feature scaling**: Rescaling features so that they fall on similar numerical ranges.
- **Normalization**: Rescaling a feature so that its training values range from 0 to 1, using $(x - x_{min})/(x_{max} - x_{min})$. It is also called min-max scaling.
- **Z-score**: A standardized value, $(x - \bar{x})/s$, which gives the number of standard deviations a value lies above or below the mean.
- **Data leakage**: When information that would not be available at prediction time, such as details of the test set, influences how a model is trained, making its estimated performance too optimistic.
