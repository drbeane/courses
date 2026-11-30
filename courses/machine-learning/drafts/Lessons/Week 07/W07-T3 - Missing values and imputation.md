# Week 7: Missing values and imputation

**DSCI 408/508 Machine Learning** · Preparing data

Many real datasets have gaps: a survey question left blank, a sensor that failed, a field nobody recorded. Most scikit-learn models cannot train on data with missing values. This lesson describes the options for handling them, focusing on imputation.

## Why values go missing

Values go missing for many reasons, and the reason affects how we should handle them. Two broad cases are worth distinguishing.

- **Missing by chance.** Sometimes values are lost for reasons unrelated to anything else in the data, such as a data entry error. Filling them in with a typical value does little harm.
- **Missing for a reason.** Often, whether a value is missing is itself informative. In the Titanic passenger data, the cabin number is missing mostly for passengers in lower classes, who were less likely to survive. In a loan application, an applicant might leave income blank because it is low. Here, the fact that a value is missing can be a useful feature.

Before deciding what to do, it is worth counting the missing values in each column and thinking about why they might be missing.

## Options for missing values

There are three broad strategies, listed below from the most drastic to the most common.

- **Drop columns.** If a feature is missing for most observations, it may be best to drop it, or to replace it with a simple indicator of whether it is present.
- **Drop rows.** Removing observations with missing values is simple, but it throws away the rest of their information. It also fails at prediction time: a model still has to make a prediction for a new observation with a missing value.
- **Impute.** Fill in each missing value with an estimate. This keeps every observation and works the same way for new data.

## Imputation

**Imputation** means filling in missing values. The simplest strategies replace every missing value in a column with a single number or category calculated from the training data.

- For numerical features, use the **mean** or **median** of the training values. The median is less affected by outliers and skewed distributions, such as income.
- For categorical features, use the **most frequent** level, or a new constant level such as `'Missing'`.

Filling a categorical feature with a `'Missing'` level is often a good choice, because after one-hot encoding, it gives the model a dummy variable that records whether the value was missing. If missingness carries information, the model can use it.

For numerical features, a similar effect comes from adding a separate binary **missing indicator** feature, alongside the imputed column. In scikit-learn, setting `add_indicator=True` on a `SimpleImputer` does this.

There are more sophisticated imputation methods that predict each missing value from the other features, such as using the values of similar observations. They can help when many values are missing, but simple imputation is a strong, common starting point.

## Fit on the training data only

Like a scaler, an imputer learns from data: the mean, the median, or the most frequent level. It must learn those values from the training data and apply them unchanged to any new data. Otherwise, information from the validation or test data leaks into training.

## Order of steps

Imputation usually comes first among the preprocessing steps, since scaling and encoding cannot handle missing values. A typical sequence is described below.

1. For numerical features, impute, then scale.
2. For categorical features, impute, then one-hot encode.
3. Combine the processed numerical and categorical features, and train the model.

Carrying out these steps by hand for every training fold, test set, and new observation is tedious and easy to get wrong. Next week, we will see how pipelines and column transformers combine them into a single object.

## Key terms

- **Missing value**: An entry in a dataset with no recorded value, often shown as `NaN` in pandas.
- **Imputation**: Filling in missing values with estimates, such as the mean of a column, so that every observation can be used.
- **Missing indicator**: A binary feature recording whether a value was missing, which lets a model use the fact of missingness as information.
- **SimpleImputer**: The scikit-learn class that fills in missing values with a column's mean, median, most frequent value, or a constant.
