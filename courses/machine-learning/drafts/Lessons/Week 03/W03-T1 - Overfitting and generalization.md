# Week 3: Overfitting and generalization

**DSCI 408/508 Machine Learning** · Foundations

Last week, we saw that a model can score well on its training data and poorly on new data. This lesson looks more closely at why that happens and how a model's flexibility affects it.

## Model flexibility

Each learning algorithm searches among a certain family of possible models. Some families are **rigid**, meaning they can represent only simple shapes, such as straight lines. Others are **flexible**, meaning they can bend to fit almost any pattern. Hyperparameters often control this flexibility. A decision tree with a maximum depth of 2 is rigid, while a tree with a depth of 20 is very flexible.

The figure below fits three models of different flexibility to the same 50 points. Each model is a polynomial curve, and the degree of the polynomial controls how much the curve can bend.

![Three polynomial fits to the same noisy points. A straight line misses the curve in the data, a degree-5 curve follows the overall shape, and a degree-15 curve wiggles through individual points and swings wildly near the edges.](/images/ml-under-over-fit.png)

- The straight line on the left is too rigid. It misses the clear bend in the data. This is called **underfitting**.
- The middle curve follows the general shape of the data without chasing individual points.
- The curve on the right is too flexible. It passes close to many individual points, but it wiggles between them and swings wildly near the edges. This is **overfitting**. If we collected new points from the same source, this curve would predict them badly.

## Signal and noise

A useful way to think about this is that every dataset contains both **signal** and **noise**. The signal is the real, repeatable relationship between the features and the label. The noise is random variation that comes from measurement error, missing information, or chance, and that will not be repeated in new data.

A good model captures the signal and ignores the noise. An underfit model fails to capture all of the signal. An overfit model captures the signal but also learns the noise, treating coincidences in the training data as if they were real patterns.

## Training and validation scores

We cannot see the signal directly, so we detect over- and underfitting by comparing scores. As a model is made more flexible, its training score almost always improves, because a more flexible model can match the training data more closely. Its score on data held back from training, which we will call its **validation score**, usually behaves differently. It improves at first, then levels off, and then gets worse once the model starts fitting noise.

The pattern looks roughly like the table below, which is typical of how the scores move.

| Flexibility | Training score | Validation score | Diagnosis |
|---|---|---|---|
| Low | Low | Low | Underfitting |
| Moderate | Fairly high | Highest | A good balance |
| High | Very high | Lower | Overfitting |

The best model is the one with the highest validation score, not the highest training score. A large gap between the two scores is a warning sign of overfitting.

## What affects overfitting

Several factors make overfitting more or less likely. They are listed below in no particular order.

- **Model flexibility.** More flexible models can overfit more easily.
- **The amount of data.** With more observations, noise tends to average out, so a flexible model has a harder time memorizing it. A model that overfits 500 observations might do well with 50,000.
- **The number of features.** Many features, especially ones unrelated to the label, give a model more chances to find coincidental patterns.
- **The amount of noise.** When the label depends heavily on information that is not in the features, there is more noise to overfit.

Much of this course is about tools for controlling overfitting: choosing hyperparameters with validation scores (Weeks 3 and 10), averaging many models (Week 11), and penalizing complexity (Week 13).

## Two problems with a single test set

Last week, we used one test set for everything. That leaves two problems, and the rest of this week takes them one at a time.

- **The test set was doing two jobs.** We used it to choose a tree depth, and then we reported the winning test score as our estimate of performance. As we noted, choosing with the test set makes that estimate optimistic. The next lesson explains why, and separates the two jobs by adding a validation set.
- **One split depends on luck.** A score from a single split depends on which observations happened to land in the held-back set. With a different random split, the score might be noticeably higher or lower, especially for small datasets. The lesson after next introduces cross-validation, which averages over several splits.

## Key terms

- **Underfitting**: When a model is too rigid to capture the real pattern in the data, so it scores poorly on both training data and new data.
- **Model flexibility**: How wide a range of shapes a family of models can represent. More flexible models can fit more complex patterns, but they can also fit noise.
- **Signal**: The real, repeatable relationship between the features and the label.
- **Noise**: Random variation in the data that will not be repeated in new observations.
- **Validation score**: A model's score on labeled data that was not used to train it, used to estimate performance on new data and to compare models.
