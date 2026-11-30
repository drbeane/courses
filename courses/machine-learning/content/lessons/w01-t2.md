# Week 1: Types of machine learning

**DSCI 408/508 Machine Learning** · Foundations

Machine learning problems are usually sorted into three broad categories: supervised learning, unsupervised learning, and reinforcement learning. This lesson describes each one and gives examples.

![Three kinds of task. A regression line through points, two classes separated by a boundary, and unlabeled points grouped into three clusters.](/images/ml-task-types.png)

## Supervised learning

In **supervised learning**, the goal is to build a model that predicts one value, called the **label**, from other values, called the **features**. To train the model, we supply a dataset in which every example includes both its features and its correct label. The learning algorithm searches for the model that does best at reproducing those known labels.

The word "supervised" refers to these correct answers. They play the role of a teacher who marks each practice answer right or wrong. Examples of supervised learning tasks include the following.

- Estimating the sale price of a house from its size, age, and location.
- Predicting whether a loan applicant will default, based on their credit history.
- Recognizing which digit appears in an image of handwriting.

Supervised learning is the focus of this course. The next lesson divides it further into regression and classification.

## Unsupervised learning

In **unsupervised learning**, the data includes features but no labels. Not only are the answers missing, but we often do not know in advance what the answers might look like. The goal is to find structure in the data that would be hard to see by inspecting it directly.

The most common unsupervised task is **clustering**, which groups observations into sets of similar items. A retailer might cluster customers by their purchasing habits to design targeted promotions, and a security team might cluster users of an app by how they use it, so that unusual behavior stands out. Other unsupervised tasks include detecting outliers and reducing a large number of features to a smaller number that keeps most of the information.

The right panel of the figure above shows a clustering algorithm called **K-means** grouping unlabeled points into three clusters. Nobody told the algorithm which group each point belonged to.

## Reinforcement learning

In **reinforcement learning**, a software **agent** learns to act in an environment in order to reach a goal. The agent is given rules for how it can interact with the environment and a way of scoring how well it is doing. It then improves through trial and error. After each attempt, it receives feedback in the form of numerical rewards and penalties, and it adjusts its behavior to earn more reward.

Reinforcement learning has been used to train agents that play chess and video games, control robots, and help steer vehicles. Unlike supervised learning, nobody provides the correct action for each situation. The agent has to discover good actions from the consequences of its own choices.

## How the three categories compare

The table below summarizes the three categories.

| Category | What the data contains | Typical goal | Example |
|---|---|---|---|
| Supervised learning | Features and correct labels | Predict the label for new cases | Estimate a house's sale price |
| Unsupervised learning | Features only | Find structure, such as groups | Segment customers by behavior |
| Reinforcement learning | Rewards earned by an agent's actions | Learn a strategy that earns high reward | Train an agent to play a game |

These categories are a useful map rather than strict boundaries. Many real systems combine them. For example, a model might first use unsupervised learning to summarize its inputs and then use supervised learning to make predictions from that summary.

## Key terms

- **Supervised learning**: Machine learning in which a model is trained on examples that include the correct output, called the label, so that it can predict the label for new examples.
- **Unsupervised learning**: Machine learning on data that has no labels, with the goal of finding structure such as groups of similar observations.
- **Reinforcement learning**: Machine learning in which an agent learns to act in an environment by trial and error, guided by rewards and penalties.
- **Clustering**: An unsupervised task that groups observations so that observations in the same group are similar to one another.
- **Label**: The value a supervised model is trained to predict, such as a price or a class. It is also called the target or response.
- **Feature**: An input value used to make a prediction, such as the size of a house. Features are also called predictors.
