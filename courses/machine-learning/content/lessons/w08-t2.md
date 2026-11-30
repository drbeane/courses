# Week 8: Pipelines and column transformers

**DSCI 408/508 Machine Learning** · Preparing data

This lesson describes how scikit-learn's `Pipeline` and `ColumnTransformer` classes are put together, how their steps are named, and how to reach inside a fitted pipeline. The next lesson applies them to a full example.

## Building a pipeline

A `Pipeline` is created from a list of steps. Each step is a pair: a name we choose, and the object that carries out the step.

```python
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

num_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='mean')),
    ('scaler', StandardScaler())
])
```

The names matter later, when we want to look inside the pipeline or tune one of its steps. Short, descriptive names, such as `'imputer'` and `'scaler'`, work best.

Every step except the last must be a transformer. The last step can be a transformer, as here, or a model.

## Building a column transformer

A `ColumnTransformer` is created from a list of triples: a name, a transformer, and the list of columns it applies to.

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

cat_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='constant', fill_value='Missing')),
    ('onehot', OneHotEncoder(handle_unknown='ignore'))
])

preprocessor = ColumnTransformer(transformers=[
    ('num', num_transformer, num_features),
    ('cat', cat_transformer, cat_features)
])
```

When the column transformer is fit, it hands the numerical columns to `num_transformer` and the categorical columns to `cat_transformer`, fits each one, and stacks their outputs side by side. The input should be a pandas DataFrame, so that columns can be selected by name.

Two special values can stand in for a transformer.

- `'passthrough'` passes columns through unchanged. It is useful for numerical features fed to a tree, which does not need scaling.
- `'drop'` removes columns.

By default, any columns not listed are dropped. That is convenient, because the label and ID columns can stay in the DataFrame without reaching the model.

## Adding the model

The final pipeline joins the preprocessor to a model.

```python
from sklearn.linear_model import LogisticRegression

model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('clf', LogisticRegression(max_iter=1000))
])
```

The result is nested three levels deep. The outer pipeline contains a column transformer, which contains two pipelines, which contain the individual transformers. Despite that, `model` behaves like any other scikit-learn model. It has `fit()`, `predict()`, `predict_proba()`, and `score()` methods, and it can be passed to `cross_val_score()` and `cross_val_predict()`.

## Looking inside a fitted pipeline

After fitting, we can reach any step, in two ways.

- **By position:** `model[0]` is the preprocessor and `model[-1]` is the classifier.
- **By name:** `model.named_steps['clf']` is the classifier.

This lets us read a trained model's attributes, such as `model[-1].coef_`. The fitted preprocessor can also report the names of the columns it produces with `get_feature_names_out()`. Names produced by a column transformer start with the transformer's name and two underscores, as in `num__age` and `cat__sex_female`. Pairing these names with the model's coefficients or feature importances shows which input each one belongs to.

## Naming steps for tuning

In Week 10, we will tune hyperparameters of steps inside a pipeline. A hyperparameter is referred to by the step's name, two underscores, and the hyperparameter's name. For example, `clf__C` is the `C` hyperparameter of the step named `clf`, and `preprocessor__num__imputer__strategy` reaches all the way into the numerical imputer. This is one reason to keep step names short.

## Different preprocessing for different models

Different models need different preprocessing. A logistic regression benefits from scaling and from dropping a redundant dummy variable, while a decision tree needs neither. It is common to build one preprocessor per family of models, such as `lr_preprocessor` and `tree_preprocessor`, and to place each in its own pipeline.

## Key terms

- **Step**: One named stage of a pipeline, given as a pair of a name and a transformer or model.
- **passthrough**: A value used in place of a transformer in a column transformer to pass the selected columns through unchanged.
- **get_feature_names_out()**: A method of fitted transformers that returns the names of the columns they produce, useful for matching coefficients or importances to features.
